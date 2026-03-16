# Frontend Integration Doc

Cole o texto abaixo no Codex do front para integrar com esta API.

---

## Contexto da API

Esta API foi criada em Django REST Framework para gestao de frota com estrutura multiempresa.

Base URL local:

```txt
http://127.0.0.1:8000
```

Prefixo de API:

```txt
/api
```

Exemplo de URL completa:

```txt
http://127.0.0.1:8000/api/vehicles/
```

## Autenticacao

No estado atual, a API usa DRF com:

- `SessionAuthentication`
- `BasicAuthentication`

E os endpoints exigem autenticacao:

- `IsAuthenticated`

Para o front, considere inicialmente uma destas abordagens:

1. Se estiver usando Django Admin e sessao do navegador, envie requests com `credentials: "include"`.
2. Se estiver usando autenticacao basica, envie header:

```txt
Authorization: Basic base64(usuario:senha)
```

Importante:

- Existem endpoints REST simples de autenticacao por sessao nesta versao.
- Existe autenticacao simples por token nesta versao.
- Ainda nao existe JWT nesta versao.

### Rotas de autenticacao disponiveis

- `POST /api/auth/login/`
- `POST /api/auth/token/`
- `POST /api/auth/logout/`
- `GET /api/auth/me/`

Exemplo de login por token:

```json
{
  "username": "admin",
  "password": "secret123"
}
```

Exemplo de resposta do login por token:

```json
{
  "token": "seu_token_aqui",
  "user": {
    "id": 1,
    "username": "admin",
    "first_name": "Admin",
    "last_name": "Cascudo",
    "email": "admin@cascudo.local",
    "role": "ADMIN",
    "company": 1,
    "company_name": "Camara Cascudo Transportes"
  }
}
```

Exemplo de login:

```json
{
  "username": "admin",
  "password": "secret123"
}
```

Exemplo de resposta do login:

```json
{
  "user": {
    "id": 1,
    "username": "admin",
    "first_name": "",
    "last_name": "",
    "email": "",
    "role": "ADMIN",
    "company": 1,
    "company_name": "Camara Cascudo Transportes"
  }
}
```

Exemplo de `GET /api/auth/me/`:

```json
{
  "id": 1,
  "username": "admin",
  "first_name": "",
  "last_name": "",
  "email": "",
  "role": "ADMIN",
  "company": 1,
  "company_name": "Camara Cascudo Transportes"
}
```

### Fluxo de autenticacao para o front

Hoje a autenticacao disponivel e esta:

- login pelo Django Admin
- sessao autenticada por cookie
- token DRF
- autenticacao basica para chamadas diretas

O front deve considerar estes cenarios:

#### Opcao 1. Sessao com cookie

Se o usuario fizer login pelo Django Admin ou por algum form Django tradicional, o navegador passa a enviar o cookie de sessao.

Nesse caso, o front deve chamar a API assim:

```ts
fetch("http://127.0.0.1:8000/api/vehicles/", {
  method: "GET",
  credentials: "include",
});
```

Observacoes:

- essa e a melhor opcao temporaria se backend e front estiverem no mesmo dominio ou com CORS liberado
- para `POST`, `PUT`, `PATCH` e `DELETE`, se CSRF estiver ativo no fluxo web, o front pode precisar enviar `X-CSRFToken`

Exemplo de helper com CSRF:

```ts
function getCookie(name: string) {
  const value = `; ${document.cookie}`;
  const parts = value.split(`; ${name}=`);
  if (parts.length === 2) return parts.pop()?.split(";").shift();
  return undefined;
}

const csrftoken = getCookie("csrftoken");

await fetch("http://127.0.0.1:8000/api/expenses/", {
  method: "POST",
  credentials: "include",
  headers: {
    "Content-Type": "application/json",
    ...(csrftoken ? { "X-CSRFToken": csrftoken } : {}),
  },
  body: JSON.stringify({
    company: 1,
    type_cost: "PEDAGIO",
    value: "25.50",
    date: "2026-03-16",
    vehicle: 1,
    driver: null,
    description: "Pedagio BR"
  }),
});
```

#### Opcao 2. Basic Auth

Se o front precisar autenticar diretamente sem sessao, pode usar Basic Auth.

Exemplo:

```ts
const credentials = btoa("usuario:senha");

await fetch("http://127.0.0.1:8000/api/companies/", {
  headers: {
    Authorization: `Basic ${credentials}`,
  },
});
```

Limites da versao atual:

- nao existe JWT
- nao existe refresh token

#### Opcao 3. Token simples

O front pode autenticar com:

```txt
Authorization: Token seu_token_aqui
```

Exemplo:

```ts
const response = await fetch("http://127.0.0.1:8000/api/auth/token/", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
  },
  body: JSON.stringify({
    username: "admin",
    password: "secret123",
  }),
});

const data = await response.json();
const token = data.token;
```

Uso nas chamadas seguintes:

```ts
await fetch("http://127.0.0.1:8000/api/dashboard/", {
  headers: {
    Authorization: `Token ${token}`,
  },
});
```

### O que o front deve assumir agora

Para esta versao inicial:

- tratar autenticacao como infraestrutura temporaria
- usar `credentials: "include"` por padrao
- ou usar `Authorization: Token ...`
- tratar `401` redirecionando para login
- tratar `403` mostrando mensagem de acesso negado
- manter a empresa atual selecionada no estado global do front

### Sugestao de comportamento no front para auth

```ts
if (response.status === 401) {
  // usuario nao autenticado
  // redirecionar para login ou tela inicial
}

if (response.status === 403) {
  // usuario autenticado mas sem permissao
  // mostrar aviso de acesso negado
}
```

## Padrões gerais de resposta

Os endpoints sao CRUD simples com `ModelViewSet`.

Operacoes disponiveis em todos os recursos:

- `GET /api/<resource>/`
- `POST /api/<resource>/`
- `GET /api/<resource>/<id>/`
- `PUT /api/<resource>/<id>/`
- `PATCH /api/<resource>/<id>/`
- `DELETE /api/<resource>/<id>/`

Status esperados:

- `200 OK` para listagem, detalhe, update
- `201 Created` para criacao
- `204 No Content` para delete
- `400 Bad Request` para erro de validacao
- `401 Unauthorized` se nao estiver autenticado
- `403 Forbidden` se estiver autenticado sem permissao

Nao ha paginacao configurada nesta versao.
As listagens retornam array simples.

## Recursos disponiveis

### 1. Companies

Endpoint:

```txt
/api/companies/
```

Campos:

- `id`: number
- `name`: string
- `document`: string
- `trade_name`: string
- `is_active`: boolean

Exemplo de create:

```json
{
  "name": "Camara Cascudo Transportes",
  "document": "12345678000199",
  "trade_name": "Cascudo",
  "is_active": true
}
```

Exemplo de response:

```json
{
  "id": 1,
  "name": "Camara Cascudo Transportes",
  "document": "12345678000199",
  "trade_name": "Cascudo",
  "is_active": true
}
```

### 2. Drivers

Endpoint:

```txt
/api/drivers/
```

Campos:

- `id`: number
- `company`: number
- `name`: string
- `document`: string
- `phone`: string
- `is_active`: boolean

Exemplo de create:

```json
{
  "company": 1,
  "name": "Joao Silva",
  "document": "12345678900",
  "phone": "84999999999",
  "is_active": true
}
```

Exemplo de response:

```json
{
  "id": 1,
  "company": 1,
  "name": "Joao Silva",
  "document": "12345678900",
  "phone": "84999999999",
  "is_active": true
}
```

Regra importante:

- `document` deve ser unico por empresa.

### 3. Vehicles

Endpoint:

```txt
/api/vehicles/
```

Campos:

- `id`: number
- `company`: number
- `plate`: string
- `model`: string
- `brand`: string
- `year`: number
- `type`: string
- `fuel_tank_capacity`: string decimal
- `current_km`: string decimal
- `is_active`: boolean

Valores aceitos em `type`:

- `CARRO`
- `MOTO`
- `CAMINHAO`
- `VAN`
- `ONIBUS`
- `OUTRO`

Exemplo de create:

```json
{
  "company": 1,
  "plate": "ABC1D23",
  "model": "Sprinter",
  "brand": "Mercedes",
  "year": 2022,
  "type": "VAN",
  "fuel_tank_capacity": "80.00",
  "current_km": "45231.50",
  "is_active": true
}
```

Exemplo de response:

```json
{
  "id": 1,
  "company": 1,
  "plate": "ABC1D23",
  "model": "Sprinter",
  "brand": "Mercedes",
  "year": 2022,
  "type": "VAN",
  "fuel_tank_capacity": "80.00",
  "current_km": "45231.50",
  "is_active": true
}
```

Regras importantes:

- `plate` deve ser unica por empresa.
- `year` precisa ser maior ou igual a `1900`.

### 4. Locations

Endpoint:

```txt
/api/locations/
```

Campos:

- `id`: number
- `company`: number
- `name`: string
- `address`: string
- `city`: string
- `state`: string

Exemplo de create:

```json
{
  "company": 1,
  "name": "Filial Natal",
  "address": "Av. Principal, 100",
  "city": "Natal",
  "state": "RN"
}
```

Exemplo de response:

```json
{
  "id": 1,
  "company": 1,
  "name": "Filial Natal",
  "address": "Av. Principal, 100",
  "city": "Natal",
  "state": "RN"
}
```

Regras importantes:

- `state` sera normalizado para maiusculo.
- `name` deve ser unico por empresa.

### 5. Fuel Records

Endpoint:

```txt
/api/fuel-records/
```

Campos:

- `id`: number
- `company`: number
- `vehicle`: number
- `driver`: number | null
- `date`: string no formato `YYYY-MM-DD`
- `fuel_type`: string
- `quantity_liters`: string decimal
- `total_value`: string decimal
- `value_per_liter`: string decimal
- `vehicle_km`: string decimal
- `notes`: string

Valores aceitos em `fuel_type`:

- `GASOLINA`
- `ETANOL`
- `DIESEL`
- `GNV`
- `FLEX`
- `OUTRO`

Exemplo de create:

```json
{
  "company": 1,
  "vehicle": 1,
  "driver": 1,
  "date": "2026-03-16",
  "fuel_type": "DIESEL",
  "quantity_liters": "45.50",
  "total_value": "301.42",
  "value_per_liter": "6.625",
  "vehicle_km": "45800.00",
  "notes": "Abastecimento no posto central"
}
```

Exemplo com motorista opcional:

```json
{
  "company": 1,
  "vehicle": 1,
  "driver": null,
  "date": "2026-03-16",
  "fuel_type": "GASOLINA",
  "quantity_liters": "30.00",
  "total_value": "180.00",
  "value_per_liter": "6.000",
  "vehicle_km": "12000.00",
  "notes": ""
}
```

Regras importantes:

- `vehicle` deve pertencer a mesma `company`.
- `driver`, quando enviado, deve pertencer a mesma `company`.

Erro de validacao esperado:

```json
{
  "vehicle": [
    "O veiculo precisa pertencer a mesma empresa."
  ]
}
```

### 6. Expenses

Endpoint:

```txt
/api/expenses/
```

Campos:

- `id`: number
- `company`: number
- `type_cost`: string
- `value`: string decimal
- `date`: string no formato `YYYY-MM-DD`
- `vehicle`: number | null
- `driver`: number | null
- `description`: string

Valores aceitos em `type_cost`:

- `PEDAGIO`
- `MANUTENCAO`
- `DIARIA`
- `MULTA`
- `LAVAGEM`
- `ALIMENTACAO`
- `OUTROS`

Exemplo de create:

```json
{
  "company": 1,
  "type_cost": "MANUTENCAO",
  "value": "850.00",
  "date": "2026-03-16",
  "vehicle": 1,
  "driver": null,
  "description": "Troca de oleo e filtros"
}
```

Exemplo de response:

```json
{
  "id": 1,
  "company": 1,
  "type_cost": "MANUTENCAO",
  "value": "850.00",
  "date": "2026-03-16",
  "vehicle": 1,
  "driver": null,
  "description": "Troca de oleo e filtros"
}
```

Regras importantes:

- `vehicle`, quando enviado, deve pertencer a mesma `company`.
- `driver`, quando enviado, deve pertencer a mesma `company`.

## Ordem sugerida de carregamento no front

Para telas de cadastro, use esta ordem:

1. `companies`
2. `drivers`
3. `vehicles`
4. `locations`
5. `fuel-records`
6. `expenses`

Porque:

- `drivers`, `vehicles` e `locations` dependem de `company`
- `fuel-records` dependem de `company`, `vehicle` e opcionalmente `driver`
- `expenses` dependem de `company` e opcionalmente `vehicle` e `driver`

## Sugestao de tipagem TypeScript

```ts
export type Company = {
  id: number;
  name: string;
  document: string;
  trade_name: string;
  is_active: boolean;
};

export type Driver = {
  id: number;
  company: number;
  name: string;
  document: string;
  phone: string;
  is_active: boolean;
};

export type VehicleType =
  | "CARRO"
  | "MOTO"
  | "CAMINHAO"
  | "VAN"
  | "ONIBUS"
  | "OUTRO";

export type Vehicle = {
  id: number;
  company: number;
  plate: string;
  model: string;
  brand: string;
  year: number;
  type: VehicleType;
  fuel_tank_capacity: string;
  current_km: string;
  is_active: boolean;
};

export type Location = {
  id: number;
  company: number;
  name: string;
  address: string;
  city: string;
  state: string;
};

export type FuelType =
  | "GASOLINA"
  | "ETANOL"
  | "DIESEL"
  | "GNV"
  | "FLEX"
  | "OUTRO";

export type FuelRecord = {
  id: number;
  company: number;
  vehicle: number;
  driver: number | null;
  date: string;
  fuel_type: FuelType;
  quantity_liters: string;
  total_value: string;
  value_per_liter: string;
  vehicle_km: string;
  notes: string;
};

export type ExpenseType =
  | "PEDAGIO"
  | "MANUTENCAO"
  | "DIARIA"
  | "MULTA"
  | "LAVAGEM"
  | "ALIMENTACAO"
  | "OUTROS";

export type Expense = {
  id: number;
  company: number;
  type_cost: ExpenseType;
  value: string;
  date: string;
  vehicle: number | null;
  driver: number | null;
  description: string;
};
```

## Sugestao de helper fetch

```ts
const API_BASE_URL = "http://127.0.0.1:8000/api";

export async function apiRequest<T>(
  path: string,
  init?: RequestInit,
): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    credentials: "include",
    headers: {
      "Content-Type": "application/json",
      ...(init?.headers ?? {}),
    },
    ...init,
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => null);
    throw new Error(JSON.stringify(errorBody ?? { status: response.status }));
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return response.json() as Promise<T>;
}
```

## Mapeamento rapido para telas

- Dashboard: consumir `fuel-records`, `expenses`, `vehicles`
- Cadastro de empresas: `companies`
- Cadastro de motoristas: `drivers`
- Cadastro de veiculos: `vehicles`
- Cadastro de locais: `locations`
- Lancamento de abastecimento: `fuel-records`
- Lancamento de custos: `expenses`

## Dashboard

Atualmente nao existe endpoint dedicado como:

```txt
/api/dashboard/
```

Agora existe tambem um endpoint agregado:

```txt
GET /api/dashboard/
```

O front pode consumir esse endpoint para cards e listas recentes, e ainda usar os endpoints base quando precisar de telas detalhadas.

### Query params aceitos no dashboard

- `company`: number
- `start_date`: `YYYY-MM-DD`
- `end_date`: `YYYY-MM-DD`

Exemplo:

```txt
/api/dashboard/?company=1&start_date=2026-03-01&end_date=2026-03-31
```

Exemplo de resposta:

```json
{
  "filters": {
    "company": 1,
    "start_date": "2026-03-01",
    "end_date": "2026-03-31"
  },
  "summary": {
    "active_vehicles": 8,
    "active_drivers": 5,
    "fuel_records_count": 18,
    "fuel_total_value": "3200.50",
    "expenses_count": 9,
    "expenses_total_value": "1450.00",
    "fleet_total_cost": "4650.50"
  },
  "charts": {
    "expenses_by_type": {
      "MANUTENCAO": "900.00",
      "PEDAGIO": "550.00"
    },
    "fuel_by_type": {
      "DIESEL": "2500.00",
      "GASOLINA": "700.50"
    }
  },
  "recent": {
    "fuel_records": [],
    "expenses": []
  }
}
```

### Endpoints para compor o dashboard

- `GET /api/dashboard/`
- `GET /api/vehicles/`
- `GET /api/drivers/`
- `GET /api/fuel-records/`
- `GET /api/expenses/`
- `GET /api/companies/`

### Cards sugeridos

O front pode montar estes indicadores:

- total de veiculos ativos
- total de motoristas ativos
- quantidade de abastecimentos no periodo
- valor total abastecido no periodo
- quantidade de custos no periodo
- valor total de custos no periodo
- custo total geral no periodo

### Regras de agregacao sugeridas

#### Total de veiculos ativos

Contar:

```ts
vehicles.filter((item) => item.is_active).length
```

#### Total de motoristas ativos

Contar:

```ts
drivers.filter((item) => item.is_active).length
```

#### Total gasto com abastecimento

Somar:

```ts
fuelRecords.reduce((acc, item) => acc + Number(item.total_value), 0)
```

#### Total de outros custos

Somar:

```ts
expenses.reduce((acc, item) => acc + Number(item.value), 0)
```

#### Custo total da frota

```ts
const totalFuel = fuelRecords.reduce((acc, item) => acc + Number(item.total_value), 0);
const totalExpenses = expenses.reduce((acc, item) => acc + Number(item.value), 0);
const totalFleetCost = totalFuel + totalExpenses;
```

### Filtros sugeridos para o dashboard no front

O dashboard agregado ja aceita filtros de querystring simples. Se o front precisar de cortes mais detalhados, ainda pode filtrar localmente os endpoints base.

Filtros recomendados:

- empresa atual
- intervalo de datas
- veiculo
- motorista
- tipo de combustivel
- tipo de custo

Exemplo:

```ts
const selectedCompanyId = 1;
const startDate = "2026-03-01";
const endDate = "2026-03-31";

const filteredFuelRecords = fuelRecords.filter((item) => {
  return (
    item.company === selectedCompanyId &&
    item.date >= startDate &&
    item.date <= endDate
  );
});

const filteredExpenses = expenses.filter((item) => {
  return (
    item.company === selectedCompanyId &&
    item.date >= startDate &&
    item.date <= endDate
  );
});
```

### Graficos sugeridos

O dashboard pode exibir:

- gastos por mes
- gastos por tipo de custo
- gastos por tipo de combustivel
- custos por veiculo
- custos por motorista

Exemplo de agrupamento de custos por tipo:

```ts
const expensesByType = filteredExpenses.reduce<Record<string, number>>((acc, item) => {
  acc[item.type_cost] = (acc[item.type_cost] ?? 0) + Number(item.value);
  return acc;
}, {});
```

Exemplo de agrupamento de abastecimento por tipo de combustivel:

```ts
const fuelByType = filteredFuelRecords.reduce<Record<string, number>>((acc, item) => {
  acc[item.fuel_type] = (acc[item.fuel_type] ?? 0) + Number(item.total_value);
  return acc;
}, {});
```

### Lista recente para dashboard

Sugestao de secoes:

- ultimos abastecimentos
- ultimos custos lancados
- veiculos ativos
- motoristas ativos

Exemplo:

```ts
const latestFuelRecords = [...filteredFuelRecords]
  .sort((a, b) => b.date.localeCompare(a.date))
  .slice(0, 5);

const latestExpenses = [...filteredExpenses]
  .sort((a, b) => b.date.localeCompare(a.date))
  .slice(0, 5);
```

### O que o front deve assumir sobre dashboard

- existe um endpoint agregado no backend para resumo
- os valores monetarios chegam como `string`
- o contexto da empresa atual pode ser enviado por query param
- o front ainda pode complementar com filtros locais e consultas detalhadas

## Observacoes finais para o front

- Os nomes dos campos na API estao em ingles.
- Os labels da interface podem ficar em portugues sem problema.
- Campos decimais chegam como `string`, o que e padrao do DRF.
- `driver`, `vehicle` e `company` sao IDs numericos, nao objetos aninhados.
- Ainda nao existe filtro por empresa no backend autenticado, entao o front deve controlar bem o contexto da empresa atual ate a proxima evolucao da API.
- Existe autenticacao REST por sessao em `/api/auth/login/`, `/api/auth/logout/` e `/api/auth/me/`.
- Existe autenticacao por token em `/api/auth/token/`.
- Existe endpoint de dashboard em `/api/dashboard/`.

---

Se quiser, use esta instrucao no Codex do front:

```txt
Integre o front com a API Django abaixo. Use a BASE_URL configuravel por env, crie services por recurso, tipagens TypeScript, hooks para list/create/update/delete e formularios que enviem exatamente os campos documentados. Use autenticacao por sessao com `/api/auth/login/`, `/api/auth/logout/` e `/api/auth/me/`, enviando `credentials: "include"`. Trate erros de validacao 400 exibindo as mensagens retornadas pela API. Use `/api/dashboard/` para cards e listas recentes, com suporte a filtros por empresa e periodo.
```
