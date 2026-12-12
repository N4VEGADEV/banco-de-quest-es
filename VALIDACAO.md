# Validação da edição 1.4.0

Data da validação: 12/12/2026. Testes executados em Linux x86-64, Python 3.12.16, PyMuPDF 1.26.6, Flask 3.1.3, Werkzeug 3.1.9 e Gunicorn 26.2.0.

## Testes automatizados

O código original passou em 91 testes antes das alterações. A versão 1.4.0 passou em **99 testes** também a partir de uma cópia limpa do código, após preparar um novo ambiente virtual com o lançador, inclusive os novos testes de demonstração, fonte de gabarito autoral, persistência e importação de PDF sintético:

```text
python -m unittest testes testes_ia testes_v12 testes_api testes_demonstracao testes_online
Ran 99 tests
OK
```

- Regras e persistência de questões, filtros, cadernos, tentativas, revisões e simulados.
- Classificação conservadora, preservação de edições e respostas de API inválidas.
- Integração HTTP com fornecedor simulado, sem chave real.
- Login, autorização, CSRF, revogação de sessão, limites de tentativa, restauração/backup e um servidor Gunicorn real.
- Amostra de 12 questões originais, sem respostas reveladas antes do estudo, reinserção idempotente e recuperação do PDF divergente.
- Extração real de uma prova FGV fictícia criada durante o teste, sem depender de arquivos de bancas.
- Verificação de sintaxe de JavaScript com `node --check web/app.js`.

## Interface e abertura

O lançador local foi aberto com um banco temporário e porta dinâmica. Em Chromium headless, com Playwright, foram exercitados:

1. Primeira abertura sem cadastro e botão Carregar demonstração.
2. Carregamento das 12 questões, filtro, resposta e feedback.
3. Simulado de três questões com gabarito oculto até a finalização.
4. Histórico, tela de classificação gratuita, recarga da amostra sem duplicar e download de backup.
5. Navegação em tela desktop e viewport de 390 × 844.

Não ocorreram erros JavaScript ou requisições externas feitas pela página durante esse teste. Também foi exercitada a interface hospedada em um processo Gunicorn local com credenciais sintéticas: redirecionamento ao login, autenticação, indicação de modo privado, demonstração e logout. As [capturas](docs/capturas/) mostram exclusivamente dados de demonstração; não são estatísticas de uso ou resultados de estudantes reais.

O teste da interface é reproduzível opcionalmente, com Playwright instalado no Python que contém as dependências do aplicativo:

```bash
python -m pip install playwright
python -m playwright install chromium
python scripts/testar_interface.py
# Opcional: capturas geradas com acervo temporário
python scripts/testar_interface.py --capturas /caminho/temporario
```

## Limites da validação

- A execução manual dos atalhos no Windows e no macOS ainda precisa ser confirmada nesses sistemas. O fluxo de CI inclui Linux e Windows, mas seus resultados só estarão disponíveis depois que o GitHub executar a configuração.
- O teste de hospedagem usa Gunicorn real em Linux, não um novo serviço Railway publicado. Não foi feita uma compilação de imagem Docker nem uma implantação nesse provedor.
- O modelo local opcional não foi baixado nem exercitado com seus pesos reais nesta validação; a opção por regras não necessita do modelo. A API externa usa simulação nos testes, sem consumo pago.
- Os perfis de extração cobrem layouts específicos; não há OCR. A amostra e os testes sintéticos não provam precisão em todo PDF de concurso.
- A suíte cobre cenários funcionais, não equivale a uma auditoria de segurança independente ou teste de carga para serviço multiusuário.
