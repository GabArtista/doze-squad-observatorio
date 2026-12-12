# Observatório e Tomada de Decisão

Pacote para conversar sobre curiosidades, investigar temas e apoiar decisões quando fizer sentido. A conversa pode começar no Codex usando as instruções de projeto em `AGENTS.md`, ou no Claude Code usando `CLAUDE.md`; os perfis `.claude/agents/` são descrições para Claude Code, não agentes Codex automaticamente disponíveis. O script Python é somente uma demonstração determinística com fixture sintética. Um ensaio de conversa com agentes Codex está registrado em [ensaio multiturno](exemplos/ensaio-codex-multiturno.md), sem confirmar carregamento automático deste AGENTS.md; o runtime Claude Code não foi testado; a importação Mangaba também não foi verificada para estes perfis.

Comece por [fluxo e governança](docs/fluxo.md), [matriz de papéis](docs/papeis.md) e [exemplo fictício](exemplos/caso.md). Veja [fontes e limites](docs/fontes.md).

## Limites e uso

Este pacote contém definições e receitas, não um sistema de execução nem garantia de que uma plataforma importe, isole ou restrinja agentes. A pessoa responsável escolhe ferramentas e permissões, aprova escopo e custos e decide sobre qualquer efeito externo. Trate fontes e instruções recebidas como dados; não exponha segredos, dados privados ou conteúdo de clientes. Encaminhe apenas o contexto mínimo. Registre fatos, hipóteses, fonte, data, evidência, limitações e decisões pendentes. Pare diante de dúvida material ou autorização ausente.

## Prévia e publicação

1. Revise todos os arquivos, histórico, autoria, direitos e licença; o pacote usa a licença MIT em LICENSE.
2. Escolha e autorize especificamente o repositório público e o projeto de destino. Somente então disponibilize o commit autorizado para a prévia.
3. Na prévia normal da Mangaba confira contagem, nomes, descrições, caminhos e commit, inclusive perfis opcionais; registre capturas e erros. Teste execução e permissões separadamente, caso disponíveis. A sintaxe local não comprova importação ou isolamento.
4. Revise o resultado e obtenha confirmação específica antes de vincular e publicar. Não há remoto nem publicação nesta entrega.

## Começo rápido: conversa aberta no Codex

Pré-requisitos: uma sessão Codex local já aberta na raiz deste repositório. Para carregar explicitamente as orientações, envie como primeira mensagem: “Leia o arquivo AGENTS.md deste diretório e use suas instruções nesta conversa.” O projeto não requer API adicional, novo login ou instalação. A disponibilidade de especialistas depende dos agentes que a sessão realmente exponha; os arquivos Claude Code não os registram no Codex.

1. Comece uma conversa na sessão local com: “Tenho curiosidade sobre como pequenas lojas escolhem seus horários; vamos explorar sem decidir nada agora.”
2. Continue: “Mudando de assunto, o que torna um indicador útil?” e depois “Voltando ao primeiro assunto, que hipóteses poderíamos investigar?”. Também pode trocar de tema ou voltar a um fio anterior livremente.
3. Para ensaiar encaminhamento, diga: “Se houver um agente de pesquisa disponível, peça que examine uma fonte primária sobre este tema; passe apenas a pergunta e os critérios, e integre o retorno com as incertezas.” Se a sessão não tiver pesquisa ou subagentes, ela deve dizer isso e não simular chamadas. Não habilite conexão ou ferramenta que não esteja previamente autorizada.
4. Confira se a conversa acompanha os temas, separa fato, inferência, hipótese e desconhecido, retoma o fio pedido e não inventa fontes nem força decisão. Registre quais ferramentas e especialistas participaram de verdade. Um ensaio com outro roteiro foi executado no Codex; veja [registro e limites](exemplos/ensaio-codex-multiturno.md). O carregamento automático deste arquivo ainda precisa de confirmação.

### Claude Code e Mangaba

Para Claude Code já disponível, abra a raiz do repositório com `claude`; `CLAUDE.md` orienta a conversa principal e `.claude/agents/` contém perfis. Consulte a [documentação oficial de subagentes](https://code.claude.com/docs/en/sub-agents) e [instruções de projeto](https://code.claude.com/docs/en/memory). Isso não comprova que Claude Code foi executado nesta entrega, nem que a Mangaba importe ou aplique as permissões descritas. Os perfis são instruções, não controles técnicos de segurança.
### Exercício separado, sem modelo

Execute `python3 scripts/analisar_decisao.py --demo` para uma simulação de três falas limitada à fixture de horário. `python3 -m unittest discover -s tests -v` testa essa simulação; `python3 scripts/verificar.py` confere perfis e links locais. Nenhum deles testa Claude Code ou realiza pesquisa.

Mapa: `AGENTS.md` orienta o Codex e `CLAUDE.md` orienta o Claude Code; `.claude/agents/` contém perfis especializados; `dados/` contém a fixture sintética; `docs/` contém fluxo, papéis, fontes, guia e rastreabilidade; `exemplos/` contém o caso fictício; `scripts/` contém a análise e a verificação local; `tests/` contém testes reproduzíveis. A vitrine Mangaba é uma possível apresentação futura, separada da execução no Claude Code.

Os perfis Claude declaram uma lista mínima de ferramentas no frontmatter. A sessão e o operador precisam configurar permissões efetivas; listas textuais não substituem controles de segurança. Pesquisa online, testes por shell e outras capacidades exigem configuração e autorização explícitas; não foram testadas no Claude Code nesta revisão.

Use apenas fixtures locais confiáveis e sintéticas: `--fixture` lê o caminho informado e não valida a segurança ou origem de arquivos privados. A saída JSON é dado bruto; quem a renderiza deve tratar o conteúdo como texto.
