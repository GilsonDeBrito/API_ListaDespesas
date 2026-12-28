# ExpenseTracker

Aplicação web em Django para registar e acompanhar receitas e despesas pessoais, com três perfis de acesso: utilizador, gestor e admin.

## Funcionalidades

- Registo e login por email
- Três perfis: Utilizador, Gestor e Admin
- Categorias de receitas e despesas (globais ou por utilizador)
- Registo de transações (receitas e despesas) por utilizador
- Cálculo de saldo através de agregações
- Gestores e admins podem consultar as transações da equipa

## Tecnologias

- Python 3.12+
- Django 5.2+
- Pillow
- python-dotenv

## Como instalar

```bash
# 1. Clonar o repositório
git clone <url-do-repositorio>
cd expensetracker

# 2. Criar e ativar o ambiente virtual
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Linux/Mac

# 3. Instalar as dependências
pip install -r requirements.txt

# 4. Criar a base de dados
python manage.py migrate

# 5. Criar um superutilizador
python manage.py createsuperuser

# 6. Arrancar o servidor
python manage.py runserver
```

A aplicação fica disponível em http://127.0.0.1:8000/

## Estrutura do projeto

```
expensetracker/
├── config/          # Configurações do projeto
├── users/           # Utilizadores e perfis de acesso (User custom)
├── categories/      # Categorias de receitas e despesas
├── transactions/    # Transações (receitas e despesas)
├── manage.py
└── requirements.txt
```

## Modelos

| App          | Modelo        | Descrição                                          |
|--------------|---------------|----------------------------------------------------|
| users        | `User`        | Utilizador com login por email e campo `role`      |
| categories   | `Category`    | Categoria do tipo receita ou despesa               |
| transactions | `Transaction` | Movimento com valor, data, categoria e utilizador  |

## Perfis de acesso

| Perfil     | Permissões                                  |
|------------|---------------------------------------------|
| Utilizador | Gere as suas próprias transações e categorias |
| Gestor     | Consulta as transações da equipa            |
| Admin      | Acesso total à aplicação                    |

## Variáveis de ambiente

Cria um ficheiro `.env` na raiz do projeto:

```env
SECRET_KEY=a-tua-chave-secreta
DEBUG=True
```

## Autor

Gilson Silva De Brito