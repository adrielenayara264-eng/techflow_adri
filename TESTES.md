
# TESTES — TECHFLOW CORE

## 1. Objetivo

Registrar os testes realizados para verificar o funcionamento, a segurança e a confiabilidade do sistema.

## 2. Testes funcionais

| Nº | Funcionalidade | Resultado |
|---|---|---|
| 1 | Cadastro de demanda | Aprovado |
| 2 | Listagem de demandas | Aprovado |
| 3 | Busca por ID | Aprovado |
| 4 | Atualização de status | Aprovado |
| 5 | Exclusão de demanda | Aprovado |
| 6 | Filtro por prioridade | Aprovado |
| 7 | Conversão de BRL para USD com cotação manual | Aprovado |

## 3. Testes de validação

| Nº | Teste | Resultado |
|---|---|---|
| 1 | Bloqueio de campos vazios | Aprovado |
| 2 | Bloqueio de IDs duplicados | Aprovado |
| 3 | Rejeição de prioridade inválida | Aprovado |
| 4 | Rejeição de valores negativos | Aprovado |
| 5 | Rejeição de valores não numéricos | Aprovado |
| 6 | Tratamento de opção inválida no menu | Aprovado |

## 4. Integrações externas

- ViaCEP: integração implementada. Falha de conexão tratada durante o teste.
- AwesomeAPI: integração implementada. Falha de conexão tratada durante o teste.
- Cotação manual: alternativa testada quando a API está indisponível.
- Conversão de reais para dólares: testada com cotação manual de R$ 5,50.

## 5. Tratamento de erros

O sistema possui tratamento para falhas de conexão, dados inválidos e entradas incorretas, evitando o encerramento inesperado durante os testes realizados.

## 6. Conclusão

Os testes realizados demonstraram o funcionamento das principais funcionalidades do TechFlow Core, incluindo operações CRUD, filtros, validações e conversão de moedas.

As integrações externas estão implementadas, mas ainda precisam de uma consulta bem-sucedida para confirmar o funcionamento completo da comunicação com os serviços.
