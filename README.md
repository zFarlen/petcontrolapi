# 🐾 PetControl API

> API REST para controle e cadastro de animais de estimação, desenvolvida com Django e Django Rest Framework.

![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)
![Django](https://img.shields.io/badge/Django-4.2+-green?style=flat-square&logo=django)
![DRF](https://img.shields.io/badge/Django%20Rest%20Framework-3.14+-red?style=flat-square)
![License](https://img.shields.io/badge/license-MIT-lightgrey?style=flat-square)

---

## 📌 Sobre o Sistema

O **PetControl API** é um sistema de back-end para cadastro e consulta de animais de estimação. Ele permite registrar informações detalhadas sobre cada pet — como espécie, porte, peso e situação vacinal — e expõe esses dados por meio de uma API REST que retorna respostas em JSON.

O projeto foi desenvolvido como trabalho prático da disciplina de **Desenvolvimento Back-End**, aplicando os conceitos de arquitetura **MTV do Django**, modelagem de dados com `choices`, migrações, painel administrativo e criação de rotas de API.

---

## ✨ Funcionalidades

- ✅ Cadastro de animais com informações completas
- ✅ Listagem de **todos os animais** via API (`GET /api/animais/`)
- ✅ Listagem **filtrada por porte** via API (`GET /api/animais/porte/<porte>/`)
- ✅ Painel administrativo Django para gerenciar registros
- ✅ Banco de dados SQLite (padrão Django, sem configuração extra)

---

## 🗂️ Dados Armazenados

A entidade central do sistema é o **Animal**, com os seguintes campos:

| Campo          | Tipo             | Descrição                                      |
|----------------|------------------|------------------------------------------------|
| `nome`         | `CharField`      | Nome do animal                                 |
| `raca`         | `CharField`      | Raça do animal                                 |
| `tutor`        | `CharField`      | Nome do responsável/tutor                      |
| `especie`      | `CharField`      | Espécie: Cão, Gato, Pássaro, Peixe, Roedor ou Réptil (choices) |
| `porte`        | `CharField`      | Porte: Pequeno, Médio ou Grande (choices)      |
| `idade`        | `IntegerField`   | Idade em anos                                  |
| `peso`         | `DecimalField`   | Peso em kg                                     |
| `cor_pelagem`  | `CharField`      | Cor ou padrão da pelagem                       |
| `data_cadastro`| `DateField`      | Data de cadastro no sistema                    |
| `observacoes`  | `TextField`      | Observações gerais sobre o animal              |

---

## 🚀 Como Rodar o Projeto

### Pré-requisitos
- Python 3.11+
- pip

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/seu-usuario/petcontrol-api.git
cd petcontrol-api

# 2. Crie e ative o ambiente virtual
python -m venv venv

# Linux/Mac:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# 3. Instale as dependências
pip install -r requirements.txt

# 4. Execute as migrações
python manage.py migrate

# 5. Crie o superusuário para o Admin
python manage.py createsuperuser

# 6. Inicie o servidor
python manage.py runserver
```

---

## 🔌 Rotas da API

| Método | Rota                          | Descrição                              |
|--------|-------------------------------|----------------------------------------|
| `GET`  | `/api/animais/`               | Retorna todos os animais cadastrados   |
| `GET`  | `/api/animais/porte/<porte>/` | Retorna animais filtrados pelo porte   |

### Exemplo de resposta — `GET /api/animais/`

```json
[
  {
    "id": 1,
    "nome": "Rex",
    "raca": "Golden Retriever",
    "tutor": "João Silva",
    "especie": "Cão",
    "porte": "Grande",
    "idade": 3,
    "peso": "28.50",
    "cor_pelagem": "Dourado",
    "data_cadastro": "2024-03-15",
    "observacoes": "Animal dócil e vacinado."
  }
]
```

### Exemplo de resposta — `GET /api/animais/porte/P/`

```json
[
  {
    "id": 2,
    "nome": "Mel",
    "raca": "Poodle",
    "tutor": "Maria Souza",
    "especie": "Cão",
    "porte": "Pequeno",
    "idade": 2,
    "peso": "4.20",
    "cor_pelagem": "Branco",
    "data_cadastro": "2024-05-10",
    "observacoes": ""
  }
]
```

---

## 🗃️ Estrutura do Projeto

```
petcontrol-api/
├── petcontrol/           # Projeto principal Django
│   ├── settings.py
│   └── urls.py
├── animais/              # App da aplicação
│   ├── models.py         # Entidade Animal com choices
│   ├── views.py          # Lógica da API com JsonResponse
│   ├── admin.py          # Registro no painel administrativo
│   └── urls.py           # Rotas do app
├── manage.py
├── requirements.txt
└── README.md
```

---

## 🛠️ Tecnologias Utilizadas

- [Python](https://www.python.org/)
- [Django](https://www.djangoproject.com/)
- [Django Rest Framework](https://www.django-rest-framework.org/)
- SQLite (banco de dados padrão)

---

## 👩‍💻 Autor

Desenvolvido como projeto acadêmico — Disciplina de Desenvolvimento Back-End.
