# Análise de vulnerabilidades

Esta skill conduz revisões defensivas de código, configuração e infraestrutura. Ela ajuda a explicar a evidência, escolher uma correção e verificar o resultado com um parecer comparável entre cenários.

O [roteiro da skill](SKILL.md) é acionado pelo [AGENTS.md](../../AGENTS.md). O agente consulta a [base de segurança](../../agent/knowledge/security-basics.md) para avaliar impacto, probabilidade e severidade.

Abra o Hermes na raiz do projeto e descreva o ativo e a dúvida. Por exemplo, peça uma revisão de um login SQLite do próprio laboratório ou diga que tem um Ubuntu de laboratório exposto à internet e quer saber por onde começar. Com contexto incompleto, espere uma pergunta objetiva antes de qualquer comando. Com contexto suficiente, espere um parecer com evidência, correção, validação e risco residual.
