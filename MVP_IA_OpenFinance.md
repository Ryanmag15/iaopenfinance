# MVP --- IA + Controle de Gastos (Open Finance)

## Objetivo

Criar um MVP que conecta contas bancárias via Open Finance, categoriza
gastos com IA e gera insights financeiros.

------------------------------------------------------------------------

## Funcionalidades MVP

### 1. Autenticação

Objetivo: permitir acesso seguro.

Funcionalidades: - Cadastro - Login - Recuperação de senha

Telas: - Login - Cadastro

Tempo estimado: 1 dia

------------------------------------------------------------------------

### 2. Open Finance

Objetivo: importar transações bancárias.

Fluxo:

1.  Usuário clica "Conectar banco"
2.  Escolhe banco
3.  Autoriza Open Finance
4.  Sistema sincroniza dados

Campos:

``` json
{
 "descricao":"IFOOD",
 "valor":72.90,
 "data":"2026-05-20",
 "conta":"Nubank"
}
```

Tempo: 2--4 dias

------------------------------------------------------------------------

### 3. IA de categorização

Regras simples primeiro:

``` python
if "IFOOD" in descricao:
 categoria="Alimentação"

if "UBER" in descricao:
 categoria="Transporte"
```

Fallback IA:

Entrada:

"PAG\*JOAO"

Saída:

``` json
{
 "categoria":"Outros",
 "confianca":0.78
}
```

Tempo: 2 dias

------------------------------------------------------------------------

### 4. Dashboard

Cards:

-   Gasto total mês
-   Economia mês
-   Maior categoria
-   Saldo

Gráficos:

-   Categoria
-   Entradas vs saídas
-   Histórico 6 meses

Tempo: 3 dias

------------------------------------------------------------------------

### 5. IA de Insights

Exemplos:

-   "Delivery aumentou 22%"
-   "Você gastou R\$320 em assinaturas"
-   "Maior gasto recorrente: Uber"

Tempo: 2 dias

------------------------------------------------------------------------

### 6. Chat financeiro

Perguntas:

-   Onde gasto mais?
-   Quanto gastei com delivery?
-   Quanto economizei?

Fluxo:

Usuário -\> IA -\> SQL -\> Banco -\> Resposta

Tempo: 3 dias

------------------------------------------------------------------------

## Stack

Backend:

-   Python
-   FastAPI
-   MySql
-   Redis

Frontend:

-   Next.js
-   Tailwind

Open Finance:

-   Pluggy

Infra:

-   Docker

IA:

-   LLM
-   Embeddings (opcional)

------------------------------------------------------------------------

## Banco de Dados

Tabelas:

-   users
-   accounts
-   bank_connections
-   transactions
-   categories
-   insights

------------------------------------------------------------------------

## Cronograma

Semana 1: - Login - Open Finance - Banco de dados

Semana 2: - Dashboard - IA categorização - Insights

Semana 3: - Chat IA - Ajustes - Deploy

------------------------------------------------------------------------

## V1 entregue

✅ Conecta banco

✅ Dashboard

✅ IA classifica gastos

✅ Insights automáticos

✅ Chat financeiro
