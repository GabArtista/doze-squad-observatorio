# Revisão defensiva de segurança — 12/12/2026

Escopo: leitura de perfis, ferramentas, fronteiras de fontes, script local, dependências e histórico. Sem explorar sistemas nem acessar alvos.

- **Médio, mitigado:** perfis Claude omitiam ferramentas e poderiam herdar capacidades da sessão. Agora cada um lista `Read, Grep, Glob`; consulta web ou outras capacidades exigem configuração e autorização específicas. Não executamos Claude Code para comprovar efeito; permissões e dados continuam sob controle da sessão.
- **Baixo, mitigado:** dados da fixture e falas podiam alterar a apresentação Markdown. O script escapa sintaxe/HTML na saída Markdown e valida estrutura básica da fixture. A saída JSON continua dado bruto; consumidores devem tratá-la como tal. `--fixture` lê caminho local explicitamente escolhido; use somente dados sintéticos confiáveis.
- **Residual:** fontes externas e conteúdo recuperado são dados não confiáveis; instruções de texto não garantem proteção contra injeção ou ações indevidas. Não há pesquisa online no exemplo determinístico.
- **Dependências/histórico:** biblioteca padrão Python, sem dependências Python externas declaradas. Busca heurística no histórico não encontrou padrões comuns de segredos; não é garantia nem avaliação exaustiva de CVEs do runtime.
