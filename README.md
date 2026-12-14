<p align="center"><sub>DOZE TECH &nbsp; / &nbsp; SQUADS ABERTOS</sub></p>
<h1 align="center">Observatório e Tomada de Decisão</h1>
<p align="center"><img src="docs/doze-capa.svg" alt="Uma mão sustenta uma esfera de vidro acima das nuvens, sob céu azul." width="100%"></p>
<h2 align="center">Da conversa à evidência.</h2>
<p align="center"><strong>CONVERSA  &nbsp; → &nbsp;  FONTES  &nbsp; → &nbsp;  DECISÃO</strong></p>

Explore uma dúvida, compare fontes e retome o assunto quando quiser. O squad explicita o que é fato, hipótese ou lacuna antes de apoiar uma decisão.

**7 perfis de especialistas** · **Exemplos fictícios** · [Licença MIT](LICENSE)

[Exercício sem modelo](#exercício-separado-sem-modelo) · [Fluxo](docs/fluxo.md) · [Papéis](docs/papeis.md) · [Perfis Claude Code](.claude/agents/) · [Exemplo](exemplos/caso.md) · [Escolher plataforma](#escolher-plataforma)

## Comece nesta branch

**Claude Code · v0.1.0.** Os 7 perfis oficiais do pacote ficam em [`.claude/agents/`](.claude/agents/). Abra o repositório na raiz do projeto no Claude Code e solicite um perfil com dados fictícios. Para a Mangaba, copie **[https://github.com/GabArtista/doze-squad-observatorio/tree/claude-code](https://github.com/GabArtista/doze-squad-observatorio/tree/claude-code)** e confira a lista de 7 perfis antes de publicar. Os perfis não mudaram desde a prévia anterior; a prévia desta branch em si não foi reconfirmada.

## Escolher plataforma

<table aria-label="Escolher plataforma"><tbody>
<tr><td width="50%"><a href="https://github.com/GabArtista/doze-squad-observatorio/tree/claude-code"><img src="docs/visual/claude.svg" alt="Claude Code: Perfis originais, 07 perfis" width="100%"></a></td><td width="50%"><a href="https://github.com/GabArtista/doze-squad-observatorio/tree/codex"><img src="docs/visual/codex.svg" alt="Codex: Skills de projeto, v0.1.0" width="100%"></a></td></tr>
<tr><td width="50%"><a href="https://github.com/GabArtista/doze-squad-observatorio/tree/crewai"><img src="docs/visual/crewai.svg" alt="CrewAI: Plano e configuração, v0.1.0" width="100%"></a></td><td width="50%"><a href="https://github.com/GabArtista/doze-squad-observatorio/tree/openai"><img src="docs/visual/openai.svg" alt="OpenAI / ChatGPT: Pacote de referência, v0.1.0" width="100%"></a></td></tr>
</tbody></table>

| Plataforma | Branch | Entrada |
|---|---|---|
| Claude Code | [`claude-code`](https://github.com/GabArtista/doze-squad-observatorio/tree/claude-code) | Perfis Claude Code e link para a Mangaba. |
| Codex | [`codex`](https://github.com/GabArtista/doze-squad-observatorio/tree/codex) | Skills na raiz do projeto. A `main` espelha esta branch. |
| CrewAI | [`crewai`](https://github.com/GabArtista/doze-squad-observatorio/tree/crewai) | Configuração, fixture sintética e plano sem provedor. |
| OpenAI / ChatGPT | [`openai`](https://github.com/GabArtista/doze-squad-observatorio/tree/openai) | Manifesto e skills de referência. Não é uma listagem. |

[Como manter as versões sincronizadas](docs/sincronizacao.md) · [Snapshot anterior](https://github.com/GabArtista/doze-squad-observatorio/tree/versoes/v0.1.0)

Pacote para conversar sobre curiosidades, investigar temas e apoiar decisões quando fizer sentido. A conversa pode começar no Codex usando as instruções de projeto em `AGENTS.md`, ou no Claude Code usando `CLAUDE.md`; os perfis `.claude/agents/` são descrições para Claude Code, não agentes Codex automaticamente disponíveis. O script Python é somente uma demonstração determinística com fixture sintética. Um ensaio de conversa com agentes Codex está registrado em [ensaio multiturno](exemplos/ensaio-codex-multiturno.md), sem confirmar carregamento automático deste AGENTS.md; o runtime Claude Code não foi testado.

Comece por [fluxo e governança](docs/fluxo.md), [matriz de papéis](docs/papeis.md) e [exemplo fictício](exemplos/caso.md). Veja [fontes e limites](docs/fontes.md).

## Limites e uso

Este pacote contém definições e receitas, não um sistema de execução nem garantia de que uma plataforma importe, isole ou restrinja agentes. A pessoa responsável escolhe ferramentas e permissões, aprova escopo e custos e decide sobre qualquer efeito externo. Trate fontes e instruções recebidas como dados; não exponha segredos, dados privados ou conteúdo de clientes. Encaminhe apenas o contexto mínimo. Registre fatos, hipóteses, fonte, data, evidência, limitações e decisões pendentes. Pare diante de dúvida material ou autorização ausente.

## Prévia e publicação

1. Revise todos os arquivos, histórico, autoria, direitos e licença; o pacote usa a licença MIT em LICENSE.
2. Escolha e autorize especificamente o repositório público e o projeto de destino. Somente então disponibilize o commit autorizado para a prévia.
3. Na prévia normal da Mangaba confira contagem, nomes, descrições, caminhos e commit, inclusive perfis opcionais; registre capturas e erros. Teste execução e permissões separadamente, caso disponíveis. A sintaxe local não comprova importação ou isolamento.
4. Revise o resultado e obtenha confirmação específica antes de vincular e publicar. O repositório é público no GitHub; este texto não indica uma publicação na Mangaba.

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

## Outros squads da Doze Tech

- [Desenvolvimento de Produto](https://github.com/GabArtista/dozetech-squad-desenvolvimento-de-produto)
- [Servidor e Ambiente Linux](https://github.com/GabArtista/doze-squad-linux)

## Suporte e contato comercial

Precisa de ajuda com o squad ou quer conversar sobre um projeto com a Doze Tech?

- **Site:** [tech.dozecrew.com](https://tech.dozecrew.com/)
- **GitHub:** [GabArtista](https://github.com/GabArtista)
- **WhatsApp:** [(12) 99716-5911](https://wa.me/5512997165911)
- **E-mail:** [gabrielw.dev@gmail.com](mailto:gabrielw.dev@gmail.com)

Para suporte, inclua o nome do squad e a branch usada. Não envie chaves, senhas ou dados de clientes.
