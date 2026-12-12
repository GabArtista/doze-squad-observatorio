# Entrada Codex com contexto explícito — ensaio sintético

Em uma cópia limpa do repositório, um agente Codex desta sessão recebeu instrução explícita para ler `AGENTS.md` e seguir o conteúdo. Confirmou a leitura e respondeu a uma curiosidade sobre horários de uma biblioteca fictícia como hipótese. Em seguida, a conversa mudou para qualidade de indicadores e retomou a biblioteca; o agente distinguiu troca de dia de visitas adicionais e indicou incerteza sobre causalidade.

Isso demonstra leitura explícita e resposta em três turnos nesse ensaio. Não comprova descoberta automática de `AGENTS.md` por uma nova sessão na raiz. A tentativa local de `codex debug prompt-input` terminou com erro de sistema de arquivos somente leitura, sem produzir saída de contexto; nenhuma nova sessão do modelo, login ou instalação foi iniciada. Claude Code e importação Mangaba não foram testados.
