# Gestão Financeira

API REST desenvolvida em Python para gerenciamento de usuários, categorias e transações financeiras. O projeto utiliza FastAPI para disponibilizar os endpoints, SQLAlchemy para a comunicação com o banco de dados e SQLite para armazenar as informações.

## Tecnologias

- **Python** — linguagem utilizada no desenvolvimento.
- **FastAPI** — framework para criação da API REST.
- **Uvicorn** — servidor ASGI para executar a aplicação.
- **SQLAlchemy** — ORM utilizado para mapear as classes Python para tabelas do banco de dados.
- **Pydantic** — validação dos dados recebidos pela API.
- **SQLite** — banco de dados relacional.

As dependências do projeto estão listadas no arquivo `requirements.txt`.

## Funcionalidades implementadas

- Cadastro e listagem de usuários.
- Cadastro e listagem de categorias.
- Cadastro e listagem de transações.
- Exclusão de transações por identificador.
- Criação das tabelas do banco de dados a partir dos modelos SQLAlchemy.


## Estrutura do projeto

```text
Gestao-Financeira/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── crud.py
│   └── rotas/
│       ├── usuarios.py
│       ├── categorias.py
│       └── transacoes.py
└── requirements.txt
```

### Organização dos arquivos

| Arquivo | Descrição |
|---|---|
| `app/main.py` | Cria a aplicação FastAPI, registra as rotas e solicita a criação das tabelas do banco. |
| `app/database.py` | Configura a conexão com o SQLite, o engine, as sessões e a dependência `get_db`. |
| `app/models.py` | Define os modelos ORM `Usuario`, `Categoria` e `Transacao`. |
| `app/schemas.py` | Define os schemas Pydantic `UsuarioCreate`, `CategoriaCreate` e `TransacaoCreate`. |
| `app/crud.py` | Contém as funções de criação, consulta e exclusão de registros no banco de dados. |
| `app/rotas/usuarios.py` | Define os endpoints de usuários. |
| `app/rotas/categorias.py` | Define os endpoints de categorias. |
| `app/rotas/transacoes.py` | Define os endpoints de transações. |
| `requirements.txt` | Lista as bibliotecas necessárias para executar o projeto. |

## Banco de dados

O projeto utiliza SQLite. A URL de conexão definida em `app/database.py` é:

```python
DATABASE_URL = "sqlite:///finance.db"
```

Assim, o banco de dados é armazenado no arquivo `finance.db`, criado no diretório de execução quando a aplicação inicializa e as tabelas ainda não existem.

Em `app/main.py`, a instrução abaixo solicita ao SQLAlchemy a criação das tabelas declaradas nos modelos:

```python
Base.metadata.create_all(bind=engine)
```

### Modelos

O arquivo `app/models.py` define três modelos:

#### Usuario

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | Integer | Identificador e chave primária. |
| `name` | String | Nome do usuário; obrigatório. |
| `email` | String | E-mail do usuário; definido como único. |

#### Categoria

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | Integer | Identificador e chave primária. |
| `name` | String | Nome da categoria; obrigatório. |

#### Transacao

| Campo | Tipo | Descrição |
|---|---|---|
| `id` | Integer | Identificador e chave primária. |
| `description` | String | Descrição da transação; obrigatória. |
| `amount` | Float | Valor da transação; obrigatório. |
| `type` | String | Tipo da transação; obrigatório. |
| `category_id` | Integer | Referência à categoria, por meio de chave estrangeira. |

A chave estrangeira de `Transacao.category_id` referencia `categorias.id`.

## Instalação e execução

### Pré-requisitos

- Python instalado.
- Git (caso queira clonar o repositório).
- Terminal ou prompt de comando.

### 1. Clonar o repositório

```bash
git clone https://github.com/gabrielpyramides/Gestao-Financeira-.git
cd Gestao-Financeira-
```

Se o projeto já estiver em seu computador, abra o terminal na pasta raiz do projeto.

### 2. Criar um ambiente virtual

```bash
python -m venv .venv
```

### 3. Ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
.venv\Scripts\Activate.ps1
```

**Linux ou macOS:**

```bash
source .venv/bin/activate
```

### 4. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 5. Executar a API

Na pasta raiz do projeto, execute:

```bash
uvicorn app.main:app --reload
```

Por padrão, a API ficará disponível em:

```text
http://127.0.0.1:8000
```

O parâmetro `--reload` reinicia o servidor automaticamente quando alterações são feitas nos arquivos durante o desenvolvimento.

## Documentação da API

Com o servidor em execução, a documentação interativa gerada pelo FastAPI pode ser acessada em:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Endpoints

Os caminhos abaixo correspondem aos prefixos e métodos definidos nos arquivos de rotas.

### Rota inicial

| Método | Endpoint | Descrição |
|---|---|---|
| `GET` | `/` | Retorna uma mensagem indicando que a API está em execução. |

Resposta:

```json
{
  "message": "Finance API Running"
}
```

### Usuários

Prefixo: `/usuarios`

| Método | Endpoint | Descrição |
|---|---|---|
| `POST` | `/usuarios/` | Cadastra um usuário. |
| `GET` | `/usuarios/` | Lista os usuários cadastrados. |

Exemplo de corpo para cadastro:

```json
{
  "name": "Nome do usuário",
  "email": "usuario@exemplo.com"
}
```

### Categorias

Prefixo: `/categories`

| Método | Endpoint | Descrição |
|---|---|---|
| `POST` | `/categories/` | Cadastra uma categoria. |
| `GET` | `/categories/` | Lista as categorias cadastradas. |

Exemplo de corpo para cadastro:

```json
{
  "name": "Alimentação"
}
```



### Transações

Prefixo: `/transactions`

| Método | Endpoint | Descrição |
|---|---|---|
| `POST` | `/transactions/` | Cadastra uma transação. |
| `GET` | `/transactions/` | Lista as transações cadastradas. |
| `DELETE` | `/transactions/{transaction_id}` | Exclui uma transação pelo identificador. |

Exemplo de corpo para cadastro:

```json
{
  "description": "Compra no mercado",
  "amount": 150.50,
  "type": "despesa",
  "category_id": 1
}
```

O `category_id` deve corresponder ao identificador de uma categoria existente. O campo `type` é definido como texto; o código não estabelece uma lista fechada de valores permitidos.

## Fluxo de funcionamento

1. O cliente envia uma requisição HTTP para um endpoint.
2. O FastAPI direciona a requisição para a rota correspondente.
3. Os schemas Pydantic validam os dados recebidos nas operações de cadastro.
4. A dependência `get_db`, definida em `database.py`, fornece uma sessão do SQLAlchemy.
5. As funções de `crud.py` executam as operações no banco de dados.
6. A rota retorna o resultado da operação ao cliente.

