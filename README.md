# Banco de Questões

**Seu acervo de estudos, no seu computador.** Um projeto de código aberto para organizar provas em PDF, classificar questões, praticar, montar simulados e acompanhar revisões de concursos públicos brasileiros.

[English](README.en.md) · [Manual](Banco_Questoes_Railway/MANUAL.md) · [Contribuir](CONTRIBUTING.md) · [Alterações](CHANGELOG.md) · [Licença](LICENSE)

- **Gratuito e local:** o aplicativo não exige cadastro, assinatura, servidor pago ou chave de API para estudar.
- **Acervo próprio:** importe PDFs que tem autorização para utilizar; mantenha seu histórico e suas anotações em SQLite.
- **Revisão confiável:** a extração e a classificação ficam separadas da conferência humana. Gabaritos de banca e do autor são identificados; respostas não verificadas não entram no aproveitamento.
- **Estudo personalizado:** filtros por banca, ano, assunto e desempenho, cadernos, simulados, favoritos, histórico, revisão de erros e chutes.
- **Classificação opcional:** regras gratuitas; modelo local opcional; conexão com Claude ou outra API compatível, se você escolher.
- **Portabilidade:** backup e restauração do acervo, inclusive PDFs próprios e histórico.

![Visão geral do Banco de Questões 1.4.0 com dados de demonstração](docs/capturas/painel.png)

*Captura da aplicação com a amostra autoral e uma tentativa de teste, não dados de usuários reais. [Ver uma questão corrigida](docs/capturas/resolver.png).*

> O projeto nasceu de uma necessidade prática de estudar para concursos. O repositório publica a ferramenta, não um catálogo de questões comerciais ou provas de terceiros. Não é serviço oficial de nenhuma banca.

## Começar em poucos minutos

Pré-requisito: Python **3.11 ou 3.12 de 64 bits** (3.12 recomendado). Na primeira abertura, o instalador usa internet para instalar PyMuPDF em um ambiente isolado; depois o estudo e a classificação por regras funcionam offline.

### Windows

Baixe o código em **Code → Download ZIP**, extraia a pasta e dê dois cliques em **ABRIR.bat**.

Também é possível abrir pelo PowerShell, a partir da pasta do projeto:

```powershell
py -3.12 Banco_Questoes_Railway/iniciar.py
```

### Linux e macOS

```bash
git clone https://github.com/N4VEGADEV/banco-de-quest-es.git
cd banco-de-quest-es
./abrir.sh
```

Ou execute `python3 Banco_Questoes_Railway/iniciar.py`. No Linux, instale o pacote de ambiente virtual da sua distribuição caso o Python não consiga criar um venv.

O navegador abrirá **http://127.0.0.1:8767**. Mantenha o terminal aberto; Ctrl+C encerra o servidor. Se a porta estiver ocupada, acrescente `--porta 8768`. Para preparar as dependências sem iniciar o servidor, acrescente `--install-only`. O servidor local escuta somente a interface de loopback.

### Seu primeiro treino

1. Na Visão geral, pressione **Carregar demonstração**. São 12 questões originais de matemática, português e informática, com explicações e gabaritos autorais.
2. Responda uma questão ou crie um simulado. O gabarito não fica visível antes da resposta (ou antes de finalizar o simulado).
3. Abra **Provas e importação** para enviar seus próprios PDFs. O importador reconhece layouts específicos de FGV, IBFC e Cesgranrio. PDFs de outros layouts ficam disponíveis para cadastro manual.
4. Confira enunciados, alternativas, recortes e assuntos. Cadastre o gabarito conferido com a respectiva fonte.
5. Use os filtros e a revisão programada. Faça backups em **Dados e backup**.

A demonstração é opcional e idempotente: carregá-la novamente não duplica questões ou altera respostas anteriores. Ela não representa uma prova oficial ou material de terceiros.

## Dados, IA e privacidade

Por padrão, os dados ficam em `Banco_Questoes_Railway/dados/`: banco SQLite, PDFs enviados, cache e backups. Não apague essa pasta ao atualizar o código. Para utilizar outra pasta:

```bash
python3 Banco_Questoes_Railway/iniciar.py --dados /caminho/do/acervo
```

O aplicativo local não precisa de um fornecedor remoto. A opção **Somente regras** classifica assuntos sem baixar modelos. Para experimentar o modelo local opcional E5, use `INSTALAR_IA.bat` no Windows ou `python3 Banco_Questoes_Railway/instalar_ia.py` no Linux/macOS (Python 3.11–3.13, download separado, aproximadamente 1 GB de espaço livre).

Se você escolher **Claude por API**, o texto das questões e o catálogo serão enviados ao fornecedor configurado. A API pode cobrar pelo uso; a assinatura do Claude Code não é automaticamente uma chave de API. Leia o [guia da integração](Banco_Questoes_Railway/GUIA_API_CLAUDE.md). A classificação não gera nem valida gabaritos.

Não publique senhas, chaves, banco pessoal, PDFs de terceiros, backups ou modelos de IA. Os arquivos de dados e a pasta de importação estão excluídos por padrão do Git e da imagem Docker. A amostra autoral distribuída em `exemplos/` é a única exceção de PDF.

## Hospedar sua própria instância (opcional)

A edição Flask/Gunicorn com login privado está preservada. Consulte o [guia do Railway](Banco_Questoes_Railway/GUIA_RAILWAY.md): configure a pasta raiz `/Banco_Questoes_Railway`, volume persistente, variáveis de autenticação e HTTPS. O custo do provedor de hospedagem é independente do aplicativo.

Esta versão é **individual**: cada pessoa pode instalar sua própria cópia. A edição hospedada tem um administrador, não é uma plataforma pública multiusuário. Não exponha o servidor HTTP local na internet.

## Testes e desenvolvimento

```bash
cd Banco_Questoes_Railway
python -m venv .venv
# Linux/macOS:
source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements-railway.txt
python -m unittest testes testes_ia testes_v12 testes_api testes_demonstracao
# Linux: inclui o teste real do Gunicorn
python -m unittest testes_online
# Windows: testes Flask sem o servidor Gunicorn
# python -m unittest testes_online.OnlineTest
```

Os testes usam conteúdo sintético, diretórios temporários e um fornecedor de API simulado. Não exigem chave ou acervo de terceiros. Veja [como contribuir](CONTRIBUTING.md) e o [relatório de validação](VALIDACAO.md).

Limites: a extração é experimental e não faz OCR. A conferência do PDF e do gabarito continua necessária. O modelo, quando usado, pode errar; a classificação por regras também, especialmente em layouts ou disciplinas não contemplados.

## Licença

O código original e a amostra autoral deste repositório estão sob a [licença MIT](LICENSE). Dependências, modelos e materiais externos continuam sob suas próprias licenças — em particular, PyMuPDF/MuPDF é disponibilizado sob AGPL v3 ou licença comercial. Leia [avisos de terceiros](THIRD_PARTY_NOTICES.md) antes de redistribuir uma integração ou disponibilizar uma instância como serviço.
