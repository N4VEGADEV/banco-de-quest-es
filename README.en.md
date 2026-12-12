# Banco de Questões (Question Bank)

A local-first, open-source study tool for Brazilian public-service exam candidates. Import your own authorized exam PDFs, organize questions by subject, practise, build mock exams, and keep a personal study history.

[Português](README.md) · [Contributing](CONTRIBUTING.md) · [License](LICENSE) · [Changelog](CHANGELOG.md)

## Features

- Free local usage, without an account, subscription, paid hosting or an AI API key.
- PDF import with specific FGV, IBFC and Cesgranrio layout profiles, plus manual review/editing and original PDF references.
- Separate content review, subject classification and answer-key provenance.
- Filters, notebooks, timed study, mock exams, bookmarks, notes, spaced review, SQLite history and full backups.
- Rules-based classification without an API; optional local model or a user-configured Claude/compatible API. The latter may incur usage charges.
- Optional independently hosted private instance with Flask, Gunicorn and a persistent volume.

![Question Bank dashboard with synthetic demonstration data](docs/capturas/painel.png)

*Screenshot from the demonstration and a test attempt, not real user metrics.*

## Quick start

Install 64-bit Python 3.11 or 3.12 (3.12 recommended). Internet access is needed for the initial dependency installation; core study features then work locally.

On Windows, download and extract the repository and double-click `ABRIR.bat`, or run this command at the repository root:

```powershell
py -3.12 Banco_Questoes_Railway/iniciar.py
```

On Linux/macOS:

```bash
git clone https://github.com/N4VEGADEV/banco-de-quest-es.git
cd banco-de-quest-es
./abrir.sh
```

Open http://127.0.0.1:8767. Click **Carregar demonstração** on the dashboard to try 12 original Portuguese-language questions with explanations and author-verified answers. No third-party exam content or API key is required. The sample is optional and can be loaded repeatedly without duplicating data or overwriting study history. The current UI is in Brazilian Portuguese.

To use your own material, open **Provas e importação**, add authorized PDFs, review the extracted content and record a properly sourced answer key. The parser supports only certain layouts and does not perform OCR.

## Privacy and hosting

Each installation stores its own data under `Banco_Questoes_Railway/dados/` by default. Keep credentials, user data, backups, third-party PDFs and downloaded models outside Git. The default server binds to loopback only. Do not expose it directly to the internet.

The optional hosted edition is designed for **one private administrator**, not public signups or multi-tenant sharing. See the [Railway guide](Banco_Questoes_Railway/GUIA_RAILWAY.md) for persistent storage, authentication variables and HTTPS. Hosting and API usage may cost money. If a remote classification API is explicitly selected, question text is sent to that provider.

## Development and contributions

The full source is in `Banco_Questoes_Railway/`. See the [Portuguese README](README.md) for test commands and the [contribution guidelines](CONTRIBUTING.md). Tests use synthetic fixtures, temporary data and a simulated API; no exam collection or credentials are required.

Potential areas to help: improve accessibility, broaden supported PDF layouts with synthetic or appropriately licensed fixtures, improve classification rules, document local installation on different systems, and translate the interface.

The project currently provides a reusable individual study tool; it does not claim an established user community, universal extraction accuracy, or affiliation with an exam provider.

## License

The project's original source and demonstration material are released under the [MIT License](LICENSE). Dependencies and optional models have separate licenses: in particular, PyMuPDF/MuPDF is dual-licensed under AGPL v3 or a commercial license. See [third-party notices](THIRD_PARTY_NOTICES.md). This repository does not distribute third-party exam PDFs.
