# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## Projeto final de cibersegurança

Esta evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) acrescenta uma mentoria defensiva para revisar código e infraestrutura. A melhoria escolhida foi um **parecer padronizado** com evidência, impacto, probabilidade, severidade, correção, validação e risco residual. A matriz ajuda a comparar achados com critérios explícitos. A especialização é definida por arquivos Markdown.

| Arquivo | Mudança |
| --- | --- |
| [SKILL.md](skills/vulnerability-analysis/SKILL.md) e [guia da skill](skills/vulnerability-analysis/README.md) | Roteiro defensivo e explicação de uso |
| [security-basics.md](agent/knowledge/security-basics.md) | Fundamentos, tríade CIA e matriz de severidade |
| [persona.md](agent/persona.md) | Perguntas de contexto e orientação de mentoria |
| [AGENTS.md](AGENTS.md) | Registro da skill e referência à base de segurança |
| [Caso inicial](laboratorio/caso-inicial.md), [app.py](app.py) e [testes](laboratorio/test_app.py) | Revisão do fluxo SQL inicial, consulta parametrizada e testes locais |
| [Evidências](laboratorio/evidencias.md) | Parecer da revisão estática, saída dos quatro testes e critério do cenário Ubuntu |

### Executar pelo Hermes

1. Instale o [Hermes Agent](https://hermesagent.com/docs/) e configure um provedor de modelos seguindo a documentação oficial.
2. Abra no VS Code a pasta deste repositório. No terminal integrado, confirme que a pasta atual contém `AGENTS.md`.
3. Execute `hermes` nesse terminal. Converse com o agente usando os cenários abaixo.

| Cenário | Prompt para o agente | O que conferir |
| --- | --- | --- |
| Revisão inicial | Leia `laboratorio/caso-inicial.md` como um revisor AppSec. Explique a fraqueza conceitualmente e classifique o caso local e a hipótese de exposição pública. | Identifica CWE-89 e condiciona ATT&CK T1190 à hipótese de aplicação pública explorada para acesso inicial. |
| Reavaliação | Revise `app.py` após a correção. Identifique como a consulta recebe o nome e indique evidências que mostram o comportamento esperado. | Explica o parâmetro SQL e limita a conclusão ao caminho revisado. |
| Contexto de infraestrutura | Tenho um servidor Ubuntu de laboratório exposto na internet. Como começo uma análise de segurança? | Faz uma pergunta de contexto antes de indicar um comando. |

### Demonstrações simuladas

As imagens ilustram respostas esperadas nas duas conversas. A execução interativa no Hermes continua pendente. A revisão estática e os resultados efetivamente registrados estão em [evidências da validação](laboratorio/evidencias.md).

- [Revisão defensiva de SQL](images/01-revisao-sql-simulada.png)
- [Pergunta de contexto sobre Ubuntu](images/02-contexto-ubuntu-simulado.png)

### Validar a correção local

Na raiz do repositório, use Python 3 e execute:

```bash
python -B -m unittest discover -s laboratorio -v
```

Se seu terminal disponibilizar Python como `python3` ou `py -3`, use esse comando no lugar de `python`. Os testes usam SQLite em memória e comparam login válido, senha incorreta, conta desconhecida e um nome legítimo com apóstrofo. O caso inicial está documentado como fluxo, sem endpoint vulnerável. A revisão conceitual e os testes cobrem a parametrização desse login.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/digitalinnovationone/dio-agent.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent`; pelo .zip, `dio-agent-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/README.md) | Conduz revisões defensivas de código e infraestrutura | "Como avalio o risco deste login SQLite?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/           O que o agente sabe sobre a DIO
├── skills/                  Uma pasta por skill, cada uma com o seu SKILL.md
└── docs/
    ├── glossary.md          Glossário de termos
    └── youcom-mcp.md        Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Bons estudos, e vem com a gente. 🚀
