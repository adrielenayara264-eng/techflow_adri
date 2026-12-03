
# PARECER TÉCNICO — TECHFLOW CORE

## 1. Comparação entre arquiteturas

As aplicações Console ou CLI funcionam por meio de comandos digitados no terminal. São leves, rápidas e utilizam poucos recursos do computador, sendo indicadas para sistemas internos.

As aplicações Web funcionam por meio de navegadores e permitem acesso por diferentes dispositivos. Entretanto, podem exigir servidores, hospedagem e infraestrutura adicional.

As aplicações Desktop possuem interface gráfica e são instaladas diretamente no computador. Facilitam a interação visual, mas podem exigir mais recursos de desenvolvimento.

## 2. Justificativa da escolha

A escolha do Python em modo CLI para o TechFlow Core foi feita pela simplicidade, rapidez de desenvolvimento e facilidade de manutenção.

O sistema precisa cadastrar, consultar, atualizar e excluir demandas, além de acessar APIs externas. O Python permite realizar essas operações com bibliotecas nativas, oferecendo uma solução leve e adequada às necessidades do projeto.

## 3. Arquitetura do sistema

O projeto utiliza uma estrutura modular, dividindo suas responsabilidades em diferentes arquivos:

- main.py: responsável pelo menu principal e pela execução do sistema.
- gerenciador_demandas.py: responsável pelas operações de cadastro, consulta, atualização, exclusão e filtragem.
- integracoes_api.py: responsável pela comunicação com as APIs externas.
- utils.py: responsável por funções auxiliares e organização de informações.

Essa divisão facilita a manutenção, a organização e a compreensão do código.

## 4. Tecnologias utilizadas

- Python 3.
- urllib.request para realizar requisições HTTP.
- urllib.error para tratamento de falhas de conexão.
- json para interpretar os dados recebidos das APIs.
- Visual Studio Code para desenvolvimento.

Foram utilizadas bibliotecas nativas do Python, sem necessidade de instalar pacotes externos.

## 5. Integrações externas

O sistema possui integração com a API ViaCEP para consulta de endereços por CEP e com a AwesomeAPI para consulta da cotação do dólar.

Também foi implementado tratamento para falhas de conexão, permitindo utilizar uma cotação informada manualmente quando a API não está disponível.

## 6. Validação e confiabilidade

O sistema possui validações para impedir campos obrigatórios vazios, IDs duplicados, prioridades inválidas, valores negativos e entradas financeiras não numéricas.

Também possui tratamento de erros para evitar o encerramento inesperado durante as operações.

## 7. Conclusão

O TechFlow Core apresenta uma solução leve e modular para o gerenciamento de demandas. Sua arquitetura facilita a manutenção e permite a integração com serviços externos.

Os testes realizados demonstraram o funcionamento das principais operações e dos mecanismos de validação. As consultas externas ainda dependem da disponibilidade de conexão com os serviços utilizados.
