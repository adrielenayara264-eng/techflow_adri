
# TECHFLOW CORE
### Sistema de Gerenciamento de Demandas

## 1. Sobre o projeto

O TechFlow Core é um sistema desenvolvido em Python para organizar e gerenciar demandas. Permite cadastrar, consultar, atualizar, excluir e filtrar registros por prioridade.

O projeto foi desenvolvido utilizando programação modular, validação de dados e integração com APIs externas.

## 2. Funcionalidades

- Cadastro de demandas.
- Listagem de demandas.
- Busca por identificador.
- Atualização de status.
- Exclusão de demandas.
- Filtro por prioridade.
- Validação de campos obrigatórios.
- Bloqueio de identificadores duplicados.
- Validação de valores financeiros.
- Consulta de CEP pela API ViaCEP.
- Consulta da cotação do dólar pela AwesomeAPI.
- Conversão de valores de reais para dólares.
- Cotação manual como alternativa quando a API está indisponível.

## 3. Tecnologias utilizadas

- Python 3.
- Visual Studio Code.
- JSON.
- urllib.request.
- urllib.error.
- API ViaCEP.
- API AwesomeAPI.

Foram utilizadas bibliotecas nativas do Python, sem necessidade de instalar pacotes externos.

## 4. Organização dos arquivos

- main.py: menu principal e execução do sistema.
- gerenciador_demandas.py: operações de gerenciamento.
- integracoes_api.py: comunicação com APIs externas.
- utils.py: funções auxiliares.
- REQUISITOS.md: requisitos do projeto.
- KANBAN.md: organização das tarefas.
- PARECER_TECNICO.md: justificativa técnica.
- TESTES.md: registro dos testes realizados.
- ATA_REPRIORIZACAO.md: registro das mudanças de prioridade.

## 5. Como executar

1. Instale o Python 3.
2. Abra a pasta do projeto no Visual Studio Code.
3. Abra o terminal integrado.
4. Execute o comando:

```bash
python main.py
```

## 6. Integrações externas

O sistema possui integração com a ViaCEP para consulta de endereços e com a AwesomeAPI para consulta da cotação do dólar.

Quando ocorre uma falha de conexão, o sistema apresenta mensagens informativas e permite utilizar uma cotação manual para realizar a conversão.

## 7. Testes

Foram realizados testes das principais funcionalidades, incluindo:

- Cadastro, listagem e busca.
- Atualização e exclusão.
- Filtro por prioridade.
- Bloqueio de campos vazios.
- Bloqueio de IDs duplicados.
- Validação de prioridades.
- Validação de valores financeiros.
- Tratamento de entradas inválidas.
- Tratamento de falhas de conexão.
- Conversão de BRL para USD com cotação manual.

As consultas externas foram implementadas, mas não foi possível confirmar uma resposta bem-sucedida das APIs durante os testes devido a falhas de conexão.

## 8. Considerações finais

O TechFlow Core foi desenvolvido com o objetivo de aplicar conceitos de programação Python, organização modular, validação de dados, tratamento de erros, integração com APIs e gerenciamento de demandas.

O projeto demonstra a aplicação prática dos conhecimentos adquiridos durante o desenvolvimento de sistemas.
