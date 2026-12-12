# Guia de uso e adaptação

## Conversa aberta

Siga o começo rápido do [README](../README.md): numa sessão Codex local aberta neste diretório, comece por qualquer curiosidade. `AGENTS.md` orienta a conversa principal e permite encaminhar trabalho somente a especialistas que a sessão realmente disponibiliza. Claude Code usa separadamente `CLAUDE.md` e os perfis `.claude/agents/`. Um [ensaio de agentes Codex](../exemplos/ensaio-codex-multiturno.md) foi realizado sem confirmar o carregamento automático deste AGENTS.md. Claude Code não foi exercitado; registre chamadas reais e limitações.
## Exercício sintético separado: briefing reproduzível

1. Leia o [caso fictício](../exemplos/caso.md) e a fixture em `../dados/caso_horario.json`. A entrada inicial é: “Ajude-me a avaliar horário de atendimento da loja fictícia usando apenas o caso fictício.”
2. Execute `python3 scripts/analisar_decisao.py --question "Devemos ampliar o horário de atendimento?"`. O programa mostra opções A/B/C, hipótese rival, métrica, fonte `synthetic_fixture` e limites. O estado fica em aberto, sem escolher pelo usuário. A saída vem do código e da fixture; não é pesquisa nem resposta de modelo.
3. Execute `python3 scripts/analisar_decisao.py --demo` para uma conversa de três voltas: decisão, desvio para contratação e retomada do horário. Ou passe várias falas com `--turn "..." --turn "..."`. `--question` aceita uma fala única; perguntas de curiosidade recebem resposta aberta sem relatório decisório. Assuntos fora da fixture não recebem análise fabricada. Para JSON, acrescente `--format json`. Rode `python3 -m unittest discover -s tests -v` para validar proveniência, escopo e transições de conversa.
4. Escolha papéis pela [matriz](papeis.md) quando trabalhar em um ambiente de agentes; passe objetivo, dados autorizados, critérios e limites. Consulte [documentação Claude Code](https://code.claude.com/docs/en/sub-agents) para formato e carregamento. O suporte Mangaba segue não confirmado; o protótipo local não depende desses runtimes.

## Alterar, estender e contribuir

Copie o repositório para um ambiente de trabalho autorizado. Para alterar perfil, mantenha o nome igual ao arquivo e preserve os campos `name` e `description`; delimite missão, entrada, saída e proibições. Ao criar papel, verifique sobreposição, acrescente-o à matriz e ajuste o fluxo e o exemplo quando necessário. Mantenha decisões humanas e fronteiras de dados. Execute `python3 scripts/verificar.py` e `python3 -m unittest discover -s tests -v`; revise as alterações antes de propor contribuição. Consulte LICENSE e confirme os direitos de contribuições externas.

## Diagnóstico

- `frontmatter ou nome inválido`: confira delimitadores `---`, campos e nome do arquivo.
- `link local inexistente`: corrija o caminho relativo ou restaure o arquivo.
- Perfil não aparece: verifique a pasta de trabalho e documentação do ambiente; a validação local não garante carregamento.
- Importação Mangaba falha: registre caminho e commit testados e revise na prévia; não há compatibilidade confirmada.
- Saída sem fonte, aceite ou riscos: peça correção com os critérios; se faltar evidência, registre como desconhecido.

Não coloque dados reais, segredos ou instruções extraídas de sistemas privados no exemplo. Ferramentas e permissões devem ser configuradas e verificadas no ambiente escolhido; as frases dos perfis não impedem ações por si só.
