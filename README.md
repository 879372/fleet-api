# Fleet API

API inicial de gestao de frota com Django REST Framework, preparada para multiempresa e deploy futuro no Railway.

## Stack

- Python 3.12+
- Django
- Django REST Framework
- PostgreSQL
- uv
- Gunicorn
- Whitenoise

## Estrutura

- `companies`: empresas
- `users`: usuario customizado com `company` e `role`
- `drivers`: motoristas
- `vehicles`: veiculos
- `locations`: origens e destinos como locais reutilizaveis
- `fuel`: abastecimentos
- `expenses`: outros custos

## Requisitos

- Python 3.12+
- PostgreSQL local ou remoto
- `uv` instalado

## Como rodar localmente

```bash
uv venv
source .venv/bin/activate
uv sync
cp .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Se preferir instalar manualmente as dependencias principais:

```bash
uv add django djangorestframework psycopg2-binary dj-database-url gunicorn whitenoise django-cors-headers
```

## Variaveis de ambiente

- `SECRET_KEY`: chave secreta do Django
- `DEBUG`: `True` ou `False`
- `DATABASE_URL`: conexao principal do banco, preferencialmente PostgreSQL
- `DATABASE_PUBLIC_URL`: fallback util para conexoes publicas no Railway
- `PGDATABASE`, `PGHOST`, `PGPASSWORD`, `PGPORT`, `PGUSER`: fallback para montar a conexao quando `DATABASE_URL` nao estiver presente
- `ALLOWED_HOSTS`: lista separada por virgula
- `CORS_ALLOW_ALL_ORIGINS`: libera todas as origens em desenvolvimento
- `CORS_ALLOWED_ORIGINS`: lista separada por virgula
- `CSRF_TRUSTED_ORIGINS`: lista separada por virgula

## Endpoints principais

- `GET/POST /api/companies/`
- `GET/POST /api/drivers/`
- `GET/POST /api/vehicles/`
- `GET/POST /api/locations/`
- `GET/POST /api/fuel-records/`
- `GET/POST /api/expenses/`

Cada recurso tambem suporta `GET`, `PUT`, `PATCH` e `DELETE` em `/<id>/`.

## Deploy no Railway

1. Crie um projeto no Railway e conecte este repositorio.
2. Configure as variaveis de ambiente:
   - `SECRET_KEY`
   - `DEBUG=False`
   - `DATABASE_URL`
   - opcionalmente `DATABASE_PUBLIC_URL`
   - ou o conjunto `PGDATABASE`, `PGHOST`, `PGPASSWORD`, `PGPORT`, `PGUSER`
   - `ALLOWED_HOSTS`
   - `CSRF_TRUSTED_ORIGINS`
   - `CORS_ALLOWED_ORIGINS` ou `CORS_ALLOW_ALL_ORIGINS=False`

Para Railway, prefira `DATABASE_URL` apontando para o host privado interno do Postgres.
`DATABASE_PUBLIC_URL` pode ficar disponivel como fallback para acessos externos e ferramentas locais.
3. Use o comando de deploy com o `Procfile` incluído ou configure manualmente:

```bash
gunicorn fleet_api.wsgi --log-file -
```

4. Rode as migracoes apos o deploy:

```bash
python manage.py migrate
```

5. Opcionalmente, crie um superusuario:

```bash
python manage.py createsuperuser
```

## Observacoes

- A base esta pronta para crescer sem adicionar complexidade antecipada.
- O projeto usa `DATABASE_URL` quando disponivel e faz fallback para SQLite em desenvolvimento local.
- As validacoes iniciais garantem consistencia de empresa entre abastecimentos, custos, motoristas e veiculos.
