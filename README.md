# 🎓 API de Matrículas Escolares

API RESTful para gerenciamento de **cursos**, **estudantes** e **matrículas** em instituições de ensino.

---

## 🛠️ Tecnologias

| Camada | Tecnologia |
|---|---|
| Linguagem | Python 3.13+ |
| Framework | Django + Django REST Framework |
| Banco de Dados | MySQL ou PostgreSQL |
| Padrão | REST / RESTful |
| Protocolo | HTTP |

---

## 📦 Entidades

- **Curso** — disciplinas ou turmas oferecidas pela escola
- **Estudante** — alunos cadastrados na instituição
- **Matrícula** — vínculo entre um estudante e um curso

---

## 🚀 Como executar

### Pré-requisitos

- Python 3.13+
- pip
- MySQL ou PostgreSQL instalado e configurado

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/api-matriculas.git
cd api-matriculas

# Crie e ative o ambiente virtual
python -m venv venv
source venv/bin/activate        # Linux/macOS
venv\Scripts\activate           # Windows

# Instale as dependências
pip install -r requirements.txt
```

### Configuração do banco de dados

Edite o arquivo `.env` (ou `settings.py`) com as credenciais do seu banco:

```env
DB_ENGINE=django.db.backends.mysql   # ou postgresql
DB_NAME=matriculas_db
DB_USER=seu_usuario
DB_PASSWORD=sua_senha
DB_HOST=localhost
DB_PORT=3306
```

### Executando

```bash
# Aplique as migrações
python manage.py migrate

# Inicie o servidor de desenvolvimento
python manage.py runserver
```

A API estará disponível em `http://localhost:8000/api/`

---

## 🔗 Endpoints

### Cursos

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/cursos/` | Lista todos os cursos |
| POST | `/api/cursos/` | Cria um novo curso |
| GET | `/api/cursos/{id}/` | Detalha um curso |
| PUT | `/api/cursos/{id}/` | Atualiza um curso |
| DELETE | `/api/cursos/{id}/` | Remove um curso |

### Estudantes

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/estudantes/` | Lista todos os estudantes |
| POST | `/api/estudantes/` | Cadastra um estudante |
| GET | `/api/estudantes/{id}/` | Detalha um estudante |
| PUT | `/api/estudantes/{id}/` | Atualiza um estudante |
| DELETE | `/api/estudantes/{id}/` | Remove um estudante |

### Matrículas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/matriculas/` | Lista todas as matrículas |
| POST | `/api/matriculas/` | Realiza uma matrícula |
| GET | `/api/matriculas/{id}/` | Detalha uma matrícula |
| DELETE | `/api/matriculas/{id}/` | Cancela uma matrícula |

---

## 📄 Exemplo de requisição

**POST** `/api/matriculas/`

```json
{
  "estudante": 1,
  "curso": 3
}
```

**Resposta** `201 Created`

```json
{
  "id": 10,
  "estudante": 1,
  "curso": 3,
  "data_matricula": "2026-05-26"
}
```

---

## 📂 Estrutura do projeto

```
api-matriculas/
├── core/
│   ├── models.py         # Curso, Estudante, Matrícula
│   ├── serializers.py
│   ├── views.py
│   └── urls.py
├── api_matriculas/
│   ├── settings.py
│   └── urls.py
├── requirements.txt
├── manage.py
└── README.md
```

---

## 📋 Códigos de status utilizados

| Código | Significado |
|---|---|
| 200 | OK — requisição bem-sucedida |
| 201 | Created — recurso criado |
| 400 | Bad Request — dados inválidos |
| 404 | Not Found — recurso não encontrado |
| 500 | Internal Server Error |

---

## 🤝 Contribuindo

1. Faça um fork do projeto
2. Crie uma branch: `git checkout -b feature/minha-feature`
3. Commit suas alterações: `git commit -m 'feat: minha feature'`
4. Push para a branch: `git push origin feature/minha-feature`
5. Abra um Pull Request

---

## 📝 Licença

Este projeto está sob a licença MIT. Consulte o arquivo [LICENSE](LICENSE) para mais detalhes.