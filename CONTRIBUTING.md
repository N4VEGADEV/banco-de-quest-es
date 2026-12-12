# Contribuir com o Banco de Questões

Obrigado por ajudar a tornar o estudo de concursos mais acessível.

## Antes de abrir uma contribuição

- Verifique se já existe uma issue sobre o problema ou melhoria.
- Descreva o comportamento esperado e como reproduzi-lo, indicando sistema operacional, Python e versão do aplicativo.
- Para importação de PDF, crie uma amostra sintética ou use um documento com autorização explícita para redistribuição. Não anexe provas protegidas, documentos pessoais, chaves de API, banco de dados de estudo ou backups.
- Para problemas de segurança, siga [SECURITY.md](SECURITY.md).

## Desenvolvimento

1. Faça um fork e crie uma branch para uma melhoria real e bem delimitada.
2. Prepare Python 3.12 e as dependências conforme o [README](README.md).
3. Trabalhe com dados temporários. Preserve o formato SQLite e as edições dos usuários.
4. Escreva ou atualize testes junto com a mudança. Rode os testes de regras, persistência, API simulada, demonstração e, quando disponível, hospedagem.
5. Abra um pull request explicando a alteração, os testes executados e os limites conhecidos.

### Boas primeiras contribuições

- Acessibilidade e navegação por teclado.
- Mensagens mais claras para erros de importação e configuração.
- Testes sintéticos de diferentes layouts de PDF.
- Melhoria de regras e taxonomia de assuntos sem transformar palpites em gabaritos verificados.
- Revisão da documentação de instalação em Windows, Linux e macOS.
- Internacionalização da interface.

## Conteúdo, autoria e qualidade

A ferramenta não deve criar respostas oficiais a partir de inferência nem apagar o progresso do estudante. Gabaritos de bancas precisam de fonte conferida. Gabaritos de material autoral devem ser identificados como tais. Contribua apenas com código e conteúdo que tem direito de disponibilizar sob a licença MIT; preserve os avisos de terceiros. Alterações assistidas por IA são bem-vindas quando revisadas e testadas pelo autor do pull request.

English contributions and issues are also welcome. Please use synthetic fixtures, keep private data out of the repository, and describe actual changes and test results.
