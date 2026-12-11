# Westeros API
**Sistema de gerenciamento de personagens e casas de Westeros**

---

## 1. Sobre o Projeto

A **Westeros API** é uma aplicação REST desenvolvida em Python com FastAPI, destinada ao gerenciamento de personagens e casas do universo de *Game of Thrones*.

O projeto tem como objetivo substituir registros manuais por um sistema informatizado que permita cadastrar, consultar, atualizar, excluir e organizar informações dos personagens.

A aplicação utiliza **SQLite** para armazenamento persistente e **SQLModel** para modelagem e manipulação dos dados.

---

## 2. Tecnologias Utilizadas

* **Python:** Linguagem de programação.
* **FastAPI:** Framework para desenvolvimento da API REST.
* **Pydantic:** Validação dos dados recebidos.
* **SQLModel:** ORM para modelagem e comunicação com o banco.
* **SQLite:** Banco de dados relacional.
* **Pytest:** Testes automatizados.
* **Uvicorn:** Servidor ASGI para execução da aplicação.
* **Swagger:** Documentação e interface para testes dos endpoints.

---

## 3. Estrutura do Projeto

```text
WesterosAPI/
│
├── .venv/
├── main.py
├── database.py
├── models.py
├── requirements.txt
└── westeros.db
```

### Descrição dos arquivos:
* `main.py`: Contém a aplicação FastAPI e os endpoints.
* `database.py`: Configura a conexão, criação das tabelas e sessões do banco.
* `models.py`: Define os modelos, entidades e relacionamentos.
* `requirements.txt`: Lista as dependências do projeto.
* `westeros.db`: Arquivo SQLite que armazena os dados.

---

## 4. Instalação e Execução

### Pré-requisitos
* Python instalado.
* Pip instalado.

### Passo a passo

1. Clone ou baixe o projeto e entre na pasta correspondente.
2. Crie um ambiente virtual:
   ```bash
   python -m venv .venv
   ```
3. Ative o ambiente virtual:
   * **Windows PowerShell:**
     ```powershell
     .venv\Scripts\Activate.ps1
     ```
   * **Windows CMD:**
     ```cmd
     .venv\Scripts\activate.bat
     ```
4. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
5. Execute a aplicação:
   ```bash
   uvicorn main:app --reload
   ```
6. Acesse a documentação interativa no navegador:
   * 👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

---

## 5. Banco de Dados

O projeto utiliza SQLite com SQLModel para armazenar os registros de maneira persistente. O banco possui duas entidades principais:

### `CASA`
| Campo | Descrição |
| :--- | :--- |
| `id` | Identificador único |
| `nome` | Nome da casa |
| `lema` | Lema da casa |
| `regiao` | Região de Westeros |

### `PERSONAGEM`
| Campo | Descrição |
| :--- | :--- |
| `id` | Identificador único |
| `nome` | Nome do personagem |
| `titulo` | Título ou posição |
| `idade` | Idade do personagem |
| `vivo` | Indica se o personagem está vivo |
| `casa_id` | Referência à casa associada |

---

## 6. Endpoints da API

### Casas
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| `POST` | `/casas` | Cadastra uma nova casa |
| `GET` | `/casas` | Lista todas as casas cadastradas |

### Personagens
| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| `POST` | `/personagens` | Cadastra um novo personagem |
| `GET` | `/personagens` | Lista os personagens cadastrados |
| `GET` | `/personagens/{id}` | Consulta um personagem pelo identificador |
| `PUT` | `/personagens/{id}` | Atualiza os dados de um personagem |
| `DELETE` | `/personagens/{id}` | Remove um personagem |

---

## 7. Filtros e Paginação

A listagem de personagens permite filtrar por casa e utilizar paginação. O limite padrão é de **10 registros**, com máximo de **100** por requisição.

### Parâmetros
* `casa`: Filtra personagens pelo nome da casa.
* `offset`: Quantidade de registros ignorados.
* `limit`: Quantidade máxima de registros retornados.

### Exemplos de uso
```http
GET /personagens?casa=Stark
GET /personagens?offset=0&limit=10
GET /personagens?casa=Stark&offset=0&limit=5
```

---

## 8. Exemplos de Requisições

### Cadastrar uma casa
`POST /casas`
```json
{
    "nome": "Stark",
    "lema": "O inverno está chegando",
    "regiao": "Norte"
}
```

### Cadastrar um personagem
`POST /personagens`
```json
{
    "nome": "Arya Stark",
    "titulo": "Ninguém",
    "idade": 18,
    "vivo": true,
    "casa_id": 1
}
```

### Consultar personagem
`GET /personagens/1`

### Atualizar personagem
`PUT /personagens/1`
```json
{
    "nome": "Arya Stark",
    "titulo": "Assassina de Westeros",
    "idade": 19,
    "vivo": true,
    "casa_id": 1
}
```

### Excluir personagem
`DELETE /personagens/1`
