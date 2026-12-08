# Caso inicial para revisão estática

Um login didático recebe o nome de usuário a partir de um formulário. A função que busca a conta concatena o nome fornecido diretamente ao texto da consulta. A consulta montada é enviada ao método de execução do SQLite sem uma coleção separada de parâmetros. O resultado é usado para buscar o verificador de senha da conta.

O cenário contém dados sintéticos. A versão inicial está descrita acima como fluxo de dados. O código incluído no projeto é a versão corrigida. Considere separadamente o caso local sem servidor de rede e o cenário hipotético de publicação do mesmo componente por uma aplicação web exposta.
