# ExpenseTracker

Projeto Django para registar receitas e despesas pessoais.

As descrições da estrutura abaixo explicam a responsabilidade de cada camada num projeto Django e Django REST Framework. São um guia de arquitetura: a existência de um ficheiro não significa, por si só, que toda a funcionalidade descrita já esteja implementada.

## Tecnologias

- Python
- Django 6.1.4
- Django REST Framework
- PostgreSQL

As versões das dependências estão listadas em [`requirements.txt`](requirements.txt).

## Instalação e execução

1. Clone o repositório e entre na pasta:

   ```powershell
   git clone https://github.com/GilsonDeBrito/API_ListaDespesas.git
   cd API_ListaDespesas
   ```

2. Crie e ative um ambiente virtual:

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

3. Instale as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

4. Configure as variáveis de ambiente. O projeto lê estas variáveis diretamente do ambiente do sistema; um ficheiro `.env` não é carregado automaticamente:

   ```powershell
   $env:SECRET_KEY = "chave-local-de-desenvolvimento"
   $env:DEBUG = "True"
   $env:POSTGRES_DB = "expensetracker"
   $env:POSTGRES_USER = "postgres"
   $env:POSTGRES_PASSWORD = "a-sua-senha"
   $env:POSTGRES_HOST = "localhost"
   $env:POSTGRES_PORT = "5432"
   ```

   Inicie o PostgreSQL com uma base de dados correspondente às variáveis configuradas.

5. Aplique as migrações e inicie o servidor:

   ```powershell
   python manage.py migrate
   python manage.py runserver
   ```

   A administração do Django fica disponível em <http://127.0.0.1:8000/admin/>. Para entrar, crie um superutilizador com `python manage.py createsuperuser`.

## Estrutura e função dos ficheiros

### Ficheiros da raiz

| Ficheiro | Função |
|---|---|
| `.gitignore` | Indica ao Git ficheiros e pastas locais que não devem ser versionados, como caches Python, ambientes virtuais e `.env`. |
| `manage.py` | Interface de linha de comandos do Django para executar tarefas administrativas, migrações e o servidor local. |
| `requirements.txt` | Lista as dependências Python e as respetivas versões. |
| `README.md` | Documentação do projeto, da instalação e da estrutura do código. |

### `config/` — configuração do projeto Django

| Ficheiro | Função |
|---|---|
| `config/__init__.py` | Marca `config` como um pacote Python. |
| `config/settings.py` | Reúne as configurações globais: aplicações, middleware, base de dados, idioma, segurança, autenticação e opções da API. |
| `config/urls.py` | É o ponto de entrada das URLs. Liga os caminhos principais às rotas das aplicações e a funcionalidades globais, como a administração. |
| `config/asgi.py` | Disponibiliza a aplicação Django através da interface ASGI, usada por servidores que suportam comunicação assíncrona. |
| `config/wsgi.py` | Disponibiliza a aplicação Django através da interface WSGI, usada por servidores web tradicionais. |

### `users/` — perfis de utilizador

| Ficheiro | Função |
|---|---|
| `users/__init__.py` | Marca `users` como um pacote Python. |
| `users/admin.py` | Regista modelos relacionados com utilizadores na interface de administração do Django. |
| `users/apps.py` | Guarda a configuração e a identidade da aplicação `users` dentro do projeto Django. |
| `users/migrations/__init__.py` | Marca a pasta `migrations` como pacote Python; as migrações nessa pasta registam alterações ao esquema da base de dados. |
| `users/models.py` | Define a estrutura e as regras dos dados de utilizadores e perfis, por exemplo os tipos de perfil e a relação com uma conta. |
| `users/serializers.py` | Converte dados de utilizadores e perfis entre objetos Python e formatos da API, como JSON, e valida dados recebidos. |
| `users/permissions.py` | Reúne regras para decidir que utilizadores podem consultar ou alterar recursos relacionados com contas e perfis. |
| `users/services.py` | Concentra operações e regras de negócio de utilizadores que não devem ficar misturadas com HTTP ou apresentação. |
| `users/views.py` | Recebe pedidos relacionados com utilizadores, coordena validações e operações necessárias e devolve respostas. |
| `users/urls.py` | Liga os caminhos da API de utilizadores às views correspondentes. |
| `users/tests.py` | Contém testes das regras, validações e comportamentos da aplicação de utilizadores. |

### `categories/` — categorias de receitas e despesas

| Ficheiro | Função |
|---|---|
| `categories/__init__.py` | Marca `categories` como um pacote Python. |
| `categories/admin.py` | Regista modelos de categorias na interface de administração do Django. |
| `categories/apps.py` | Guarda a configuração e a identidade da aplicação `categories` dentro do projeto Django. |
| `categories/migrations/__init__.py` | Marca a pasta `migrations` como pacote Python; as migrações nessa pasta registam alterações ao esquema da base de dados. |
| `categories/models.py` | Define a estrutura e as regras dos dados de categorias, por exemplo o nome, o tipo e a associação ao proprietário. |
| `categories/serializers.py` | Converte categorias entre objetos Python e formatos da API, como JSON, e valida dados recebidos. |
| `categories/permissions.py` | Reúne regras que determinam quem pode consultar, criar, alterar ou remover categorias. |
| `categories/services.py` | Concentra operações e regras de negócio de categorias, como verificar se uma categoria pode ser usada ou alterada. |
| `categories/views.py` | Recebe pedidos da API de categorias, coordena permissões, validações e operações e devolve respostas. |
| `categories/urls.py` | Liga os caminhos da API de categorias às views correspondentes. |
| `categories/tests.py` | Contém testes das regras, validações e comportamentos da aplicação de categorias. |

### `transactions/` — transações financeiras

| Ficheiro | Função |
|---|---|
| `transactions/__init__.py` | Marca `transactions` como um pacote Python. |
| `transactions/admin.py` | Regista modelos de transações na interface de administração do Django. |
| `transactions/apps.py` | Guarda a configuração e a identidade da aplicação `transactions` dentro do projeto Django. |
| `transactions/migrations/__init__.py` | Marca a pasta `migrations` como pacote Python; as migrações nessa pasta registam alterações ao esquema da base de dados. |
| `transactions/models.py` | Define a estrutura e as regras dos dados financeiros, por exemplo valor, data e relações com utilizadores e categorias. |
| `transactions/serializers.py` | Converte transações entre objetos Python e formatos da API, como JSON, e valida dados recebidos. |
| `transactions/permissions.py` | Reúne regras que determinam quem pode consultar ou alterar transações, incluindo limites por utilizador ou perfil. |
| `transactions/services.py` | Concentra regras e operações de negócio, como cálculos ou consultas que envolvem transações. |
| `transactions/views.py` | Recebe pedidos da API de transações, coordena permissões, validações e operações e devolve respostas. |
| `transactions/urls.py` | Liga os caminhos da API de transações às views correspondentes. |
| `transactions/tests.py` | Contém testes das regras, validações e comportamentos da aplicação de transações. |

## Como as camadas trabalham em conjunto

Uma aplicação típica segue este fluxo: uma URL encaminha o pedido para uma view; a view verifica permissões e usa um serializer para validar e converter os dados; regras de negócio podem ser delegadas a serviços; os models consultam ou alteram a base de dados; por fim, a view devolve uma resposta. Os testes verificam estas regras e comportamentos, enquanto as migrações mantêm o esquema da base de dados alinhado com os models.
