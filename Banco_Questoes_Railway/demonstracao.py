"""Carrega uma pequena prova original, sem conteúdo de bancas ou chamadas de IA."""
import json
from pathlib import Path

import pymupdf

from banco import identidade_pdf
from fontes_pdf import restaurar

ROOT = Path(__file__).resolve().parent
ARQUIVO = ROOT / 'exemplos' / 'demonstracao.json'
PDF = ROOT / 'exemplos' / 'demonstracao.pdf'
LARGURA, ALTURA = 595, 842


def dados():
    return json.loads(ARQUIVO.read_text(encoding='utf-8'))


def gerar_pdf(destino=PDF):
    """Recrie o PDF original após editar a amostra; não inclui gabaritos."""
    material = dados()
    destino = Path(destino)
    destino.parent.mkdir(parents=True, exist_ok=True)
    with pymupdf.open() as doc:
        doc.set_metadata({
            'title': 'Banco de Questoes - demonstracao autoral',
            'author': 'Banco de Questoes',
            'subject': 'Amostra original; nao e uma prova de banca',
            'creator': 'Banco de Questoes OSS',
        })
        for item in material['questoes']:
            page = doc.new_page(width=LARGURA, height=ALTURA)
            page.draw_rect(pymupdf.Rect(0, 0, LARGURA, 88), color=None, fill=(.09, .39, .31))
            page.insert_text((48, 43), 'BANCO DE QUESTÕES', fontname='hebo', fontsize=19, color=(1,1,1))
            page.insert_text((48, 65), 'Material autoral de demonstração • sem vínculo com bancas',
                             fontsize=10, color=(.9,.98,.94))
            area = pymupdf.Rect(48, 118, LARGURA-48, ALTURA-105)
            texto = f"Questão {item['numero']:02d}\n\n{item['enunciado']}\n\n"
            texto += '\n\n'.join(f"({letra}) {alternativa}" for letra, alternativa in item['alternativas'].items())
            if page.insert_textbox(area, texto, fontsize=13, fontname='helv',
                                   color=(.09,.17,.2), lineheight=1.45) < 0:
                raise ValueError(f"Texto longo demais para a página {item['numero']}.")
            page.draw_line((48, ALTURA-72), (LARGURA-48, ALTURA-72), color=(.8,.87,.84))
            page.insert_text((48, ALTURA-52), 'A correção e o comentário aparecem no aplicativo após responder.',
                             fontsize=10, color=(.34,.44,.42))
            page.insert_text((LARGURA-78, ALTURA-52), f"{item['numero']:02d}", fontsize=10, color=(.34,.44,.42))
        doc.save(destino, garbage=4, deflate=True, no_new_id=True)
    return destino


def carregar(banco, fontes):
    """Disponibiliza a amostra de forma idempotente no acervo atual."""
    material = dados()
    sha = identidade_pdf(PDF)
    items = material['questoes']
    with pymupdf.open(PDF) as doc:
        if len(doc) != len(items):
            raise ValueError('A amostra de demonstração e seu PDF não correspondem.')
        questoes = []
        for i, item in enumerate(items):
            if item['numero'] != i + 1:
                raise ValueError('Numeração da amostra inválida.')
            pagina = doc[i]
            questoes.append(dict(item, segmentos=[{
                'pagina': i + 1, 'coluna': 1,
                'bbox': [40, 108, pagina.rect.width - 40, pagina.rect.height - 95],
            }]))
    prova = {'id': sha, 'nome': material['titulo'], 'ano': material['ano'],
             'caderno': 'Demonstração v1', 'arquivo': PDF.name, 'paginas': len(questoes)}
    # Cópia imutável, verificada pelo mesmo mecanismo utilizado nos PDFs do usuário.
    restaurar(PDF, Path(fontes) / f'{sha}.pdf', sha)
    novas = banco.registrar_demonstracao(prova, questoes)
    return {'prova_id': sha, 'adicionadas': novas, 'total': len(questoes)}


if __name__ == '__main__':
    print(gerar_pdf())
