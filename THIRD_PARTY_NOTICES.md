# Avisos de licenças e conteúdo externo / Third-party notices

A licença MIT na raiz aplica-se ao código original e ao material de demonstração original deste projeto. Não concede direitos sobre dependências, modelos, provas de concursos ou conteúdo de terceiros.

## Dependências

| Componente | Licença / origem |
| --- | --- |
| [PyMuPDF e MuPDF](https://pymupdf.readthedocs.io/en/latest/about.html) | GNU AGPL v3 ou licença comercial da Artifex. |
| [Flask](https://pypi.org/project/Flask/) | BSD-3-Clause. |
| [Werkzeug](https://pypi.org/project/Werkzeug/) | BSD-3-Clause. |
| [Gunicorn](https://pypi.org/project/gunicorn/) | MIT. |
| [ONNX Runtime](https://github.com/microsoft/onnxruntime) (opcional) | MIT. |
| [Tokenizers](https://github.com/huggingface/tokenizers) (opcional) | Apache-2.0. |
| [NumPy](https://numpy.org/) (opcional) | BSD-3-Clause. |

Os pacotes e suas dependências transitivas são instalados separadamente, não são incorporados ao repositório. Consulte as licenças da distribuição instalada. O modelo opcional [Xenova/multilingual-e5-small](https://huggingface.co/Xenova/multilingual-e5-small) é obtido de seu repositório, em uma revisão identificada em `ia_comum.py`, com verificação dos hashes. Ele não acompanha o código.

A licença MIT do código original não substitui as obrigações da AGPL da biblioteca de PDF. Ao distribuir uma obra combinada ou oferecer acesso em rede, revise e respeite os termos da AGPL aplicáveis ou obtenha a licença comercial adequada. Informações oficiais: https://pymupdf.readthedocs.io/en/latest/about.html e https://artifex.com/licensing.

## Material de estudo

- `Banco_Questoes_Railway/exemplos/demonstracao.json` e seu PDF gerado contêm questões originais de demonstração, sem associação a bancas. O material autoral acompanha a licença do projeto.
- Não distribua provas, apostilas, ilustrações, comentários ou gabaritos de terceiros sem autorização. Os dois arquivos de prova que existiam na versão anterior foram removidos da versão 1.4.0; o histórico Git anterior não foi reescrito.
- PDFs importados pelo usuário e seus dados pessoais ficam em seu próprio acervo.
- O projeto não é afiliado a IBGE, Cesgranrio, FGV, IBFC ou a plataformas de questões comerciais. Os nomes identificam formatos de documentos ou assuntos.
