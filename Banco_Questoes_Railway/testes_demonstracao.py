"""Regressões da amostra autoral e da abertura local; sem serviços ou PDFs externos."""
import json
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from http.server import ThreadingHTTPServer
from pathlib import Path

import pymupdf

from demonstracao import PDF, dados, gerar_pdf
from servidor import Aplicacao, handler


class DemonstracaoTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = Aplicacao(Path(self.tmp.name) / 'dados')

    def tearDown(self):
        self.app.ia.encerrar()
        self.tmp.cleanup()

    def carregar(self):
        r = self.app.carregar_demonstracao()
        self.assertEqual(r['total'], 12)
        return r

    def test_pdf_original_e_material_correspondem(self):
        material = dados()
        with pymupdf.open(PDF) as doc:
            self.assertEqual(len(doc), len(material['questoes']))
            for pagina, questao in zip(doc, material['questoes']):
                texto = ' '.join(pagina.get_text().split())
                self.assertIn(f"Questão {questao['numero']:02d}", texto)
                self.assertIn(' '.join(questao['enunciado'].split()), texto)
                self.assertNotIn('Gabarito:', texto)
                for letra in questao['alternativas']:
                    self.assertIn(f'({letra})', texto)
        destino = Path(self.tmp.name) / 'regenerado.pdf'
        gerar_pdf(destino)
        with pymupdf.open(destino) as doc:
            self.assertEqual(len(doc), 12)

    def test_amostra_pronta_com_fonte_autoral_e_sem_spoiler(self):
        r = self.carregar()
        self.assertEqual(r['adicionadas'], 12)
        self.assertEqual(self.app.banco.painel()['questoes']['prontas'], 12)
        self.assertEqual(self.app.banco.listar({'gabarito':'oficial'})['total'], 0)
        self.assertEqual(self.app.banco.listar({'gabarito':'autoral'})['total'], 12)
        self.assertEqual(self.app.banco.listar({'gabarito':'validado'})['total'], 12)
        self.assertEqual(self.app.banco.prova(r['prova_id'])['banca'], 'Material autoral')
        self.assertTrue(self.app.pdf(r['prova_id']).is_file())
        q = self.app.banco.questao(self.app.banco.listar({'prontas': True},ids=True)[0])
        publico = self.app.banco.publicar(q)
        for campo in ('gabarito','explicacao','fonte_gabarito'):
            self.assertNotIn(campo, publico)
        self.assertEqual(q['status_gabarito'], 'autoral')
        self.assertEqual(self.app.banco.responder({'id':q['id'],'escolha':'C'})['tentativa']['correta'], 1)
        self.assertEqual(self.app.banco.responder({'id':q['id'],'escolha':'A'})['tentativa']['correta'], 0)
        self.assertTrue(self.app.imagem(q['id'],'questao',0).read_bytes().startswith(b'\x89PNG'))

    def test_repetir_preserva_campos_e_historico_e_restaura_pdf(self):
        r = self.carregar()
        q = self.app.banco.questao(self.app.banco.listar({},ids=True)[0])
        self.app.banco.pessoal({'id':q['id'],'anotacao':'Minha nota','favorito':True})
        self.app.banco.responder({'id':q['id'],'escolha':'C','tentativa_id':'demo-first'})
        self.app.pdf(r['prova_id']).write_bytes(b'PDF divergente para teste')
        outra = self.carregar()
        self.assertEqual(outra['adicionadas'], 0)
        self.assertEqual(outra['prova_id'], r['prova_id'])
        self.assertTrue(self.app.pdf(r['prova_id']).read_bytes().startswith(b'%PDF-'))
        self.assertEqual(self.app.banco.questao(q['id'])['anotacao'],'Minha nota')
        self.assertEqual(self.app.banco.questao(q['id'])['favorito'],1)
        self.assertEqual(len(self.app.banco.historico()),1)

    def test_gabarito_autoral_exige_fonte(self):
        self.carregar()
        q = self.app.banco.questao(self.app.banco.listar({},ids=True)[0])
        q['fonte_gabarito'] = ''
        with self.assertRaisesRegex(ValueError,'autoral'):
            self.app.banco.salvar_questao(q)

    def test_simulado_autoral_so_corrige_ao_finalizar(self):
        self.carregar()
        b = self.app.banco
        s = b.criar_sessao({'nome':'Treino','quantidade':3,'embaralhar':False,
                           'filtro':{'gabarito':'validado'}})
        self.assertEqual(len(s['questoes']),3)
        self.assertNotIn('gabarito',s['questoes'][0])
        b.responder_sessao({'id':s['id'],'questao_id':s['questoes'][0]['id'],'escolha':'C'})
        self.assertEqual(b.historico(),[])
        final = b.finalizar(s['id'])
        self.assertEqual(final['estado'],'concluida')
        self.assertEqual(final['resultados'][0]['correta'],1)
        self.assertEqual(final['questoes'][0]['gabarito'],'C')
        self.assertEqual(b.finalizar(s['id'])['resultados'],final['resultados'])

    def test_rota_local_exige_token_e_amostra_abre(self):
        srv = ThreadingHTTPServer(('127.0.0.1',0),handler(self.app))
        t = threading.Thread(target=srv.serve_forever,daemon=True)
        t.start()
        url = f'http://127.0.0.1:{srv.server_port}'
        try:
            with urllib.request.urlopen(url+'/api/inicio',timeout=5) as r:
                inicio = json.load(r)
            self.assertFalse(inicio['online'])
            req = urllib.request.Request(url+'/api/demo',data=b'{}',headers={'Content-Type':'application/json'})
            with self.assertRaises(urllib.error.HTTPError) as erro:
                urllib.request.urlopen(req,timeout=5)
            self.assertEqual(erro.exception.code,403)
            req.add_header('X-Local-Token',inicio['token'])
            with urllib.request.urlopen(req,timeout=10) as r:
                result = json.load(r)
            self.assertEqual(result['adicionadas'],12)
            with urllib.request.urlopen(url+'/api/painel',timeout=5) as r:
                self.assertEqual(json.load(r)['questoes']['prontas'],12)
            with urllib.request.urlopen(url+'/',timeout=5) as r:
                self.assertIn('logout-button',r.read().decode())
        finally:
            srv.shutdown();srv.server_close();t.join()

    def test_pdf_sintetico_extraido_e_mantido_pendente(self):
        # PDF FGV fictício com a geometria de duas colunas reconhecida pelo
        # extrator. É uma fixture de software, não uma prova dessa banca.
        path = Path(self.tmp.name)/'fgv-fixture-2026.pdf'
        with pymupdf.open() as doc:
            page = doc.new_page(width=595,height=842)
            x = 595*.0715
            page.insert_text((x,90),'1',fontsize=10)
            linhas = ['Qual o resultado de 2 + 3?', '(A) 4', '(B) 5', '(C) 6', '(D) 7', '(E) 8']
            for i,linha in enumerate(linhas):
                page.insert_text((x,108 + 16*i),linha,fontsize=10)
            doc.save(path)
        import shutil
        import time
        shutil.copyfile(path,self.app.entrada/path.name)
        self.app.importar([path.name])
        fim = time.monotonic() + 15
        while self.app.job['ativo'] and time.monotonic() < fim:
            time.sleep(.05)
        self.assertFalse(self.app.job['ativo'])
        self.assertEqual(self.app.job['novas'],1,self.app.job)
        self.assertEqual(self.app.banco.listar({})['total'],1)
        self.assertEqual(self.app.banco.listar({'prontas':True})['total'],0)
        q = self.app.banco.questao(self.app.banco.listar({},ids=True)[0])
        self.assertEqual(q['alternativas']['B'],'5')
        self.assertEqual(q['status_gabarito'],'sem')
        self.app.importar([path.name])
        fim = time.monotonic() + 15
        while self.app.job['ativo'] and time.monotonic() < fim:
            time.sleep(.05)
        self.assertFalse(self.app.job['ativo'])
        self.assertEqual(self.app.job['novas'],0)
        self.assertEqual(self.app.banco.listar({})['total'],1)


if __name__ == '__main__':
    unittest.main()
