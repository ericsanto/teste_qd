# Projeto ETL – Excel para MySQL

![Python](https://img.shields.io/badge/python-3.x-blue)
![MySQL](https://img.shields.io/badge/mysql-8.0-orange)
![Docker](https://img.shields.io/badge/docker-compose-blue)
![Status](https://img.shields.io/badge/status-ready%20for%20review-success)

Este projeto implementa um **processo de ETL (Extract, Transform, Load)** em Python, responsável por:

1. Ler dados de um arquivo Excel com múltiplas abas
2. Validar regras de negócio específicas para cada entidade
3. Normalizar e transformar dados (datas, status, nomes de colunas)
4. Persistir os dados em um banco MySQL utilizando **UPSERT**

O código foi organizado de forma modular para facilitar manutenção, testes e evolução.

---

## Visão Geral do Fluxo

Este projeto foi pensado para ser executado localmente de forma simples utilizando **Docker Compose** para simular o banco de dados MySQL, garantindo reprodutibilidade e facilidade de avaliação técnica.

1. O arquivo Excel é lido aba por aba
2. Cada aba é mapeada para uma tabela do banco de dados
3. Cada linha é validada de acordo com a entidade correspondente
4. Os dados são inseridos ou atualizados no MySQL
5. Ao final, um resumo do processamento é exibido

---

## Estrutura de Pastas e Arquivos

```yaml
teste_qd/
│
├── app/
│   └── app.py
│
├── db/
│   ├── database.py
│   └── sql/
│       └── setup.sql
│
├── models/
│   ├── user.py
│   ├── municipality.py
│   ├── place.py
│   └── order.py
│
├── validate/
│   └── validate.py
│
├── docker-compose.yml
├── main.py
├── Teste_engenharia.xlsx
└── README.md
```

```
teste_qd/
│
├── app/
│   └── app.py
│
├── db/
│   ├── database.py
│   └── sql/
│       └── setup.sql
│
├── models/
│   ├── user.py
│   ├── municipality.py
│   ├── place.py
│   └── order.py
│
├── validate/
│   └── validate.py
│
├── main.py
├── Teste_engenharia.xlsx
└── README.md
```

---

## Descrição dos Arquivos

### `main.py`

Arquivo principal de execução do projeto.

Responsabilidades:

* Instanciar a classe `Database`
* Criar a conexão com o MySQL
* Executar o script SQL de setup do banco
* Carregar o arquivo Excel
* Definir o mapeamento entre abas do Excel e tabelas do banco
* Instanciar e executar a aplicação ETL (`App`)

---

### `app/app.py` – Classe `App`

Responsável por **orquestrar todo o processo de ETL**.

Principais responsabilidades:

* Iterar sobre as abas do arquivo Excel
* Converter nomes de colunas de `camelCase` para `snake_case`
* Normalizar campos como datas (`CreatedAt`)
* Instanciar os modelos de domínio
* Executar validações
* Persistir dados via método `upsert`
* Gerar um resumo final do processamento

Também mantém contadores de linhas processadas por tabela.

---

### `db/database.py` – Classe `Database`

Camada de acesso ao banco de dados MySQL.

Responsabilidades:

* Gerenciar conexão com o banco
* Executar scripts SQL (`run_sql_file`)
* Executar operações de **UPSERT** (`INSERT ... ON DUPLICATE KEY UPDATE`)

O método `upsert` garante idempotência do processo ETL.

---

### `models/user.py` – Classe `User`

Representa a entidade **Usuário**.

Responsabilidades:

* Armazenar atributos do usuário
* Normalizar o status
* Executar validações de regra de negócio específicas do usuário

---

### `models/municipality.py` – Classe `Municipality`

Representa a entidade **Município**.

Responsabilidades:

* Armazenar dados do município
* Validar nome e integridade básica dos dados

---

### `models/place.py` – Classe `Place`

Representa a entidade **Place**.

Responsabilidades:

* Armazenar dados do estabelecimento
* Normalizar status
* Validar nome, status, data de criação e chaves estrangeiras

---

### `models/order.py` – Classe `Order`

Representa a entidade **Pedido**.

Responsabilidades:

* Normalizar o status do pedido (remoção de acentos e uppercase)
* Validar status, IDs e regras de integridade

---

### `validate/validate.py` – Classe `Validate`

Centraliza todas as **regras de validação** do sistema.

Inclui validações para:

* Status de usuário e place
* Status de pedido
* Nome
* IDs
* Data de criação

Essa abordagem evita duplicação de lógica e facilita manutenção.

---

### `db/sql/setup.sql`

Script SQL responsável por:

* Criar o banco de dados
* Criar as tabelas necessárias
* Definir chaves primárias e restrições

---

## Tecnologias Utilizadas

* **Python 3.x**

* **Pandas** – leitura e manipulação de arquivos Excel

* **MySQL 8** – banco de dados relacional

* **Docker & Docker Compose** – infraestrutura local

* **mysql-connector-python** – conexão com o banco

* **Unidecode** – normalização de strings

* **Python 3**

* **Pandas** – leitura e manipulação do Excel

* **MySQL** – persistência de dados

* **mysql-connector-python** – conexão com o banco

* **Unidecode** – normalização de strings

---

## Como Executar o Projeto

### 0. Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repositorio.git
cd seu-repositorio
```

Substitua a URL acima pelo endereço real do repositório.

---

### Pré-requisitos

* Docker
* Docker Compose
* Python 3.x

---

### 1. Subir o banco de dados com Docker Compose

```bash
docker-compose up -d
```

O container irá subir um banco MySQL acessível em:

* **Host:** localhost
* **Porta:** 3306

---

### 2. Instalar dependências do Python

Recomenda-se o uso de ambiente virtual:

```bash
python -m venv venv
source venv/bin/activate  # Linux / Mac
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

---

### 3. Executar o processo ETL

```bash
python main.py
```

O script irá:

* Criar as tabelas no banco
* Ler o arquivo Excel
* Validar os dados
* Inserir ou atualizar os registros
* Exibir um resumo final do processamento

---

### 4. Verificar os dados no banco de dados (opcional)

Após a execução do ETL, é possível verificar manualmente se os dados foram persistidos corretamente no MySQL via Docker.

#### 4.1 Listar containers em execução

```bash
sudo docker ps
```

Identifique o **ID do container** do MySQL.

---

#### 4.2 Acessar o container do MySQL

```bash
sudo docker exec -it <id-container> /bin/bash
```

Substitua `<id-container>` pelo ID identificado no passo anterior.

---

#### 4.3 Acessar o MySQL dentro do container

```bash
mysql -u root -p
```

Quando solicitado, informe a senha:

```text
mysqlPW
```

---

#### 4.4 Consultar o banco e as tabelas

```sql
USE teste_qd;
SELECT * FROM <nome_da_tabela>;
```

Substitua `<nome_da_tabela>` por uma das tabelas:

* `usuario`
* `municipio`
* `place`
* `pedido`

---

## Decisões Técnicas

Algumas decisões de arquitetura e implementação foram tomadas de forma intencional para equilibrar simplicidade, clareza e boas práticas:

### Uso de Docker Compose

* O MySQL é executado via Docker Compose para garantir **ambiente reprodutível**
* Evita dependência de banco instalado localmente pelo avaliador

### UPSERT (`INSERT ... ON DUPLICATE KEY UPDATE`)

* Garante **idempotência** do processo ETL
* Permite reprocessar o mesmo arquivo sem gerar duplicidades

### Validações Centralizadas

* Todas as regras de negócio estão concentradas na classe `Validate`
* Evita duplicação de lógica e facilita manutenção

### Separação por Domínio

* Cada entidade possui sua própria classe (`User`, `Municipality`, `Place`, `Order`)
* Facilita leitura, testes e evolução do domínio

### Normalização de Dados

* Conversão de datas para formato padrão
* Normalização de status (uppercase e remoção de acentos)
* Conversão de nomes de colunas para `snake_case`

### Processamento Simples e Explícito

* Iteração linha a linha prioriza **clareza** sobre performance
* Facilita debugging e avaliação técnica

---

## Possíveis Evoluções

Este projeto foi desenvolvido com foco em clareza e robustez, mas pode ser facilmente evoluído para cenários mais complexos de dados. Algumas melhorias naturais seriam:

### Observabilidade e Logs

* Implementação de logs estruturados com `logging`
* Persistência de logs por execução (ETL run)
* Diferenciação de logs de erro, warning e info

### Resiliência e Confiabilidade

* Mecanismo de **retry** para falhas temporárias de banco de dados
* Controle transacional por lote (batch)
* Dead-letter queue para registros inválidos

### Performance

* Inserções em lote ao invés de linha a linha
* Uso de `executemany` no MySQL
* Paralelização do processamento por aba (complexo, pois uma tabela precisa de valores de outras. Mas nada que uma equipe nao possa resolver)

### Qualidade de Código

* Testes unitários com `pytest`
* Testes de integração utilizando banco MySQL em container

### Orquestração e Escalabilidade

* Integração com **Apache Airflow** para agendamento e monitoramento
* Versionamento de datasets

### Arquitetura

* Aplicação de princípios de **Clean Architecture**
* Camada de repositórios para acesso a dados
* Uso de DTOs para transporte entre camadas

---
