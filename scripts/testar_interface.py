"""Teste opcional de interface com Playwright/Chromium, usando somente dados temporários.

Instale as dependências do aplicativo e playwright no mesmo Python do teste;
execute `python -m playwright install chromium` e então este arquivo a partir
da raiz. BANCO_TEST_CHROMIUM pode apontar para um executável Chromium existente.
Use --capturas PASTA para salvar imagens da demonstração, sem dados pessoais.
"""
import argparse
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.request
from pathlib import Path

from playwright.sync_api import expect, sync_playwright

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / 'Banco_Questoes_Railway'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--capturas', type=Path)
    args = parser.parse_args()
    if args.capturas:
        args.capturas.mkdir(parents=True, exist_ok=True)

    def captura(page, nome):
        if args.capturas:
            expect(page.locator('#toast')).to_be_hidden(timeout=12000)
            page.mouse.move(1,1)
            page.screenshot(path=str(args.capturas/nome), full_page=True)

    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        logfile = td / 'server.log'
        with logfile.open('w', encoding='utf-8') as log:
            p = subprocess.Popen([sys.executable, str(APP/'servidor.py'),
                '--dados', str(td/'acervo'), '--porta', '0', '--sem-navegador'],
                cwd=APP, stdout=log, stderr=log)
        try:
            deadline = time.monotonic()+25
            base = None
            while time.monotonic() < deadline and p.poll() is None:
                match = re.search(r'http://127\.0\.0\.1:\d+', logfile.read_text(errors='replace'))
                if match:
                    try:
                        with urllib.request.urlopen(match[0]+'/api/painel', timeout=2) as response:
                            assert json.load(response)['questoes']['total'] == 0
                        base = match[0]
                        break
                    except (OSError, AssertionError):
                        pass
                time.sleep(.1)
            if not base:
                raise RuntimeError(logfile.read_text(errors='replace'))
            with sync_playwright() as pw:
                options = {'headless':True}
                if os.environ.get('BANCO_TEST_CHROMIUM'):
                    options['executable_path'] = os.environ['BANCO_TEST_CHROMIUM']
                browser = pw.chromium.launch(**options)
                page = browser.new_page(viewport={'width':1365,'height':900}, device_scale_factor=1)
                errors, externos = [], []
                page.on('pageerror', lambda err: errors.append(str(err)))
                page.on('request', lambda req: externos.append(req.url) if not req.url.startswith(base+'/') else None)
                page.goto(base+'/', wait_until='networkidle')
                expect(page.get_by_text('Modo local · sem conta', exact=True)).to_be_visible()
                expect(page.locator('#logout-button')).to_be_hidden()
                expect(page.get_by_role('heading', name='Seu espaço de estudo', exact=True)).to_be_visible()
                captura(page, 'inicio.png')
                page.get_by_role('button', name='Carregar demonstração', exact=True).click()
                expect(page.locator('.question-card')).to_have_count(12)
                page.locator('.question-card').first.get_by_role('button', name='Responder', exact=True).click()
                expect(page.get_by_role('heading', name='Resolver questão')).to_be_visible()
                expect(page.locator('.alternative.correct')).to_have_count(0)
                expect(page.get_by_text('Gabarito utilizado:', exact=False)).to_have_count(0)
                page.locator('input[name="escolha"][value="C"]').check()
                page.locator('#answer-form').get_by_role('button', name='Responder', exact=True).click()
                expect(page.get_by_text('Resposta correta.', exact=True)).to_be_visible()
                expect(page.locator('.alternative.correct')).to_have_count(1)
                expect(page.get_by_text('3/8 de 240 = 90.', exact=False)).to_be_visible()
                captura(page, 'resolver.png')
                page.locator('nav').get_by_role('button', name='Visão geral').click()
                expect(page.get_by_text('100%', exact=True).first).to_be_visible()
                captura(page, 'painel.png')
                page.locator('nav').get_by_role('button', name='Simulados').click()
                page.get_by_role('button', name='Criar simulado', exact=True).click()
                page.locator('#session-form input[name="quantidade"]').fill('3')
                page.locator('#session-form input[name="embaralhar"]').uncheck()
                page.locator('#session-form input[name="validado"]').check()
                page.get_by_role('button', name='Começar simulado', exact=True).click()
                expect(page.get_by_text('Questão 1 de 3', exact=False)).to_be_visible()
                page.locator('input[name="escolha"][value="C"]').check()
                page.locator('#answer-form').get_by_role('button', name='Salvar e avançar').click()
                expect(page.get_by_text('Questão 2 de 3', exact=False)).to_be_visible()
                page.on('dialog', lambda dialog: dialog.accept())
                page.get_by_role('button', name='Finalizar simulado', exact=False).click()
                expect(page.get_by_text('SIMULADO CONCLUÍDO', exact=True)).to_be_visible()
                expect(page.get_by_text('100% de aproveitamento', exact=True)).to_be_visible()
                page.locator('nav').get_by_role('button', name='Provas e importação').click()
                page.get_by_role('button', name='Carregar demonstração', exact=True).click()
                expect(page.locator('.question-card')).to_have_count(12)
                expect(page.get_by_text('Demonstração já instalada.', exact=False)).to_be_visible()
                page.locator('nav').get_by_role('button', name='Histórico').click()
                expect(page.get_by_role('heading', name='Seu histórico')).to_be_visible()
                page.locator('nav').get_by_role('button', name='Classificação').click()
                expect(page.get_by_text('Somente regras funciona sem download', exact=False)).to_be_visible()
                page.locator('nav').get_by_role('button', name='Dados e backup').click()
                expect(page.get_by_text('O histórico fica salvo no computador', exact=False)).to_be_visible()
                with page.expect_download(timeout=15000) as download:
                    page.get_by_role('button', name='Criar e baixar backup').click()
                assert download.value.suggested_filename.endswith('.zip')
                page.set_viewport_size({'width':390,'height':844})
                page.locator('nav').get_by_role('button', name='Visão geral').click()
                expect(page.get_by_role('heading', name='Seu espaço de estudo')).to_be_visible()
                captura(page, 'mobile.png')
                assert not errors, errors
                assert not externos, externos
                browser.close()
            print('Interface: demonstração, estudo, simulado, histórico, backup e navegação local OK.')
        finally:
            p.terminate()
            try:
                p.wait(timeout=5)
            except subprocess.TimeoutExpired:
                p.kill()
                p.wait()


if __name__ == '__main__':
    main()
