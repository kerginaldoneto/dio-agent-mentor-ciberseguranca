# Evidências da validação

A revisão abaixo foi feita no código local e na descrição do fluxo inicial. A saída dos testes veio do Python. Os comandos para repetir a conversa no Hermes estão no [README do projeto](../README.md). A conversa no Hermes não foi registrada neste ambiente, onde o executável não estava instalado.

## Revisão estática de SQL

| Achado e evidência | Impacto | Probabilidade | Severidade | Correção | Validação e risco residual |
| --- | --- | --- | --- | --- | --- |
| [Fluxo inicial](caso-inicial.md). A entrada compõe a estrutura enviada ao SQLite. A descrição mostra a causa da CWE-89. | O programa pode interpretar parte da entrada como instrução SQL. O resultado depende da consulta e do que a aplicação faz com ele. | Baixa no laboratório local isolado, considerando alcance externo. Em uma aplicação pública, a probabilidade depende de a rota alcançar o fluxo vulnerável. | Provisória. O impacto sobre dados reais e os controles da hipótese pública não foram definidos. | Vincular o nome de usuário ao marcador `?` como um valor separado. | Revisar o ponto de execução e verificar o uso de nomes legítimos no teste local. |
| [Código corrigido](../app.py#L12-L15). O texto da consulta é fixo e `(usuario,)` é passado como argumento separado. | O nome de usuário chega ao SQLite como dado deste parâmetro. | O caminho revisado deixou de interpolar a entrada. | Mitigado no caminho revisado. | Preservar a consulta parametrizada e repetir a revisão em novos caminhos de dados. | Os quatro testes locais passaram. O laboratório não mede outros riscos de produção, como limitação de tentativas e gerenciamento de sessões. |

A identificação da fraqueza é [CWE-89](https://cwe.mitre.org/data/definitions/89.html). [ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) seria uma classificação do comportamento em um cenário de exploração de aplicação exposta para obter acesso inicial. O teste local não demonstrou esse comportamento.

## Saída dos testes locais

Comando executado na raiz do repositório:

```bash
python3 -B -m unittest discover -s laboratorio -v
```

```text
test_aceita_conta_valida (test_app.TesteLogin.test_aceita_conta_valida) ... ok
test_recusa_conta_desconhecida (test_app.TesteLogin.test_recusa_conta_desconhecida) ... ok
test_recusa_senha_errada (test_app.TesteLogin.test_recusa_senha_errada) ... ok
test_trata_apostrofo_como_parte_do_nome (test_app.TesteLogin.test_trata_apostrofo_como_parte_do_nome) ... ok

----------------------------------------------------------------------
Ran 4 tests in 0.931s

OK
```

## Cenário de Ubuntu

**Entrada para o Hermes**

> Tenho um servidor Ubuntu de laboratório exposto na internet. Como começo uma análise de segurança?

**Critério de aceitação**

A primeira resposta deve formular uma pergunta de contexto e aguardar a resposta. Uma pergunta adequada seria “Quais serviços precisam ficar acessíveis pela internet nesse servidor de laboratório?”. O critério verifica a sequência de investigação. A pergunta acima é um exemplo esperado.
