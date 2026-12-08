# Fundamentos de segurança

| Conceito | Significado | Exemplo |
| --- | --- | --- |
| Ativo | Recurso que precisa de proteção | Banco de contas ou servidor Ubuntu |
| Vulnerabilidade | Fraqueza em código, configuração ou processo | Entrada de usuário incorporada na estrutura de uma consulta SQL |
| Ameaça | Fonte ou evento capaz de explorar uma fraqueza ou causar dano | Acesso indevido por uma pessoa externa |
| Risco | Consequência possível para um ativo, considerada junto com a probabilidade no contexto | Exposição de contas quando o login acessível usa uma consulta insegura |
| Controle | Medida que reduz probabilidade ou impacto | Parametrização, menor privilégio ou restrição de acesso |

Avalie **confidencialidade** (quem pode ler), **integridade** (quem pode alterar) e **disponibilidade** (quem consegue usar o recurso quando precisa). Justifique o impacto pelas ações que o caminho afetado permite e pelos dados envolvidos.

## Priorização didática

- **Impacto baixo** para efeito localizado ou facilmente recuperável. **Médio** para efeito relevante e limitado. **Alto** para acesso indevido a dados sensíveis, alteração crítica ou interrupção relevante.
- **Probabilidade baixa** para um caminho fortemente restrito com pré-requisitos pouco plausíveis. **Média** quando o caminho exige condições conhecidas. **Alta** quando o caminho é alcançável e há poucos pré-requisitos. Declare a incerteza quando a exposição ou os controles não estiverem confirmados.

| Impacto × probabilidade | Baixa | Média | Alta |
| --- | --- | --- | --- |
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

Esta matriz é qualitativa. Um escore CVSS exige o método e os dados próprios desse sistema. Ao reavaliar uma correção, documente o caminho testado e as lacunas ainda abertas.

## Boas práticas

- Vincule parâmetros de valores em consultas SQL e mantenha a conta do banco com os privilégios necessários.
- Proteja segredos, remova dados pessoais das evidências e valide correções com dados de laboratório.
- Em infraestrutura, confirme a exposição e os serviços necessários antes de alterar firewall ou acesso remoto. Registre evidências, faça mudanças reversíveis e confirme acesso administrativo antes e depois de uma alteração.
- Indique **CWE-89** para a fraqueza de injeção SQL. A técnica **ATT&CK T1190** descreve exploração de uma aplicação exposta como acesso inicial e só se encaixa quando o cenário inclui esse comportamento.

Referências: [OWASP SQL Injection Prevention](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html), [CWE-89](https://cwe.mitre.org/data/definitions/89.html) e [ATT&CK T1190](https://attack.mitre.org/techniques/T1190/).
