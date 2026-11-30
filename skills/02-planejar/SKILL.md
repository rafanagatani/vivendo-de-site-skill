---
name: 02-planejar
description: >-
  Etapa 2 de 11 do Vivendo de Site 1.0. Planeja a estrutura técnica: stack,
  banco de dados (SQL com índices e regras de acesso), rotas da API por fluxo
  e a ordem de construção. Usar quando o usuário disser "planejar o projeto",
  "qual stack usar", "montar o banco de dados", "escrever o schema", "planejar
  a API", "arquitetura", "plan the clone", ou depois da etapa Investigar.
---

# Etapa 2 de 11: Planejar a estrutura

## Vivendo de Site 1.0: como conduzir esta etapa

Converse sempre com o usuário em português do Brasil, em linguagem simples.
Os arquivos de trabalho do projeto ficam na pasta `vivendo-de-site/` do projeto do
usuário. As ferramentas Python desta etapa (se houver) ficam na pasta desta
skill: rode-as pelo caminho completo dessa pasta.

**Ao começar**, antes de qualquer outra coisa, mostre o painel de progresso.
Para saber o que já foi feito, leia `vivendo-de-site/progresso.md` se existir; se não,
considere concluída cada etapa cujo arquivo principal já existe em `vivendo-de-site/`
(1 recon.md, 2 architecture.md, 3 design/tokens.json, 4 build-log.md,
5 backend.md, 6 bugs.md, 7 parity.md, 8 fixes.md, 9 brand.md,
10 launch/landing.md, 11 deploy.md). Troque ⬜ por ✅ nas concluídas:

```
🧭 Vivendo de Site 1.0 · Etapa 2 de 11: Planejar a estrutura
⬜ 1 Investigar · ▶️ 2 Planejar · ⬜ 3 Design · ⬜ 4 Construir · ⬜ 5 Backend · ⬜ 6 Testar · ⬜ 7 Comparar · ⬜ 8 Oportunidades · ⬜ 9 Marca · ⬜ 10 Lançamento · ⬜ 11 Publicar
```

Em seguida, diga em uma frase o que esta etapa vai entregar. Se uma etapa
anterior que esta precisa ainda não foi feita, avise e sugira rodá-la antes.

**Durante o trabalho**, ao passar de um passo para outro desta etapa, diga em
qual está (por exemplo: "Etapa 2 · Passo 2 de N: ...").

## Método

Reads `vivendo-de-site/recon.md` and `vivendo-de-site/features.csv`. Writes
`vivendo-de-site/architecture.md` (template: architecture.md in this folder).

If there is no recon map, stop and run `/01-investigar` first. Planning a
clone from memory of what an app does is how you miss half of it.

## Step 1: the stack

Use what the user already knows if they have a stack. Otherwise the default,
because every part is managed, documented and cheap at zero users:

| layer | default | swap for |
| --- | --- | --- |
| web app | Next.js (App Router) + TypeScript | Remix, SvelteKit, Rails |
| styling | Tailwind, tokens from 03-design | CSS modules |
| mobile | Expo (React Native) | SwiftUI, Kotlin |
| database | Postgres on Supabase or Neon | PlanetScale, SQLite (Turso) |
| ORM | Drizzle or Prisma | raw SQL |
| auth | Supabase Auth or Auth.js | Clerk |
| payments | Stripe Checkout + Billing | Lemon Squeezy, Paddle |
| email | Resend or Postmark | SES |
| jobs | Vercel Cron, Inngest or Trigger.dev | a worker on Fly |
| files | Supabase Storage or Cloudflare R2 | S3 |
| hosting | Vercel | Netlify, Fly, Render |

Write each choice with one line of why. One database. No microservices. The
clone does not need the original's architecture, it needs the original's
features.

## Step 2: the schema

Turn the inferred data model into SQL. For every table:

- `id uuid primary key default gen_random_uuid()`, `created_at`, `updated_at`
- an owner column (`user_id` or `org_id`) on everything a user owns
- foreign keys with an `on delete` rule decided, not defaulted
- indexes on every foreign key and every column you filter or sort by
- enums or check constraints for status fields
- times as `timestamptz`, always, stored in UTC
- money as integer cents plus a currency column
- access rules: Postgres row level security on Supabase, or one
  authorisation check per query in the data layer. Write which.

Example, for a booking app:

```sql
create table bookings (
  id uuid primary key default gen_random_uuid(),
  event_type_id uuid not null references event_types(id) on delete cascade,
  host_id uuid not null references users(id) on delete cascade,
  start_at timestamptz not null,
  end_at timestamptz not null,
  guest_name text not null,
  guest_email text not null,
  guest_timezone text not null,
  status text not null default 'confirmed'
    check (status in ('confirmed','cancelled','rescheduled')),
  answers jsonb not null default '{}',
  created_at timestamptz not null default now(),
  constraint no_zero_length check (end_at > start_at)
);
create index on bookings (host_id, start_at);
```

Then the hard constraints the recon found. Two guests booking the same slot
is a database problem (an exclusion constraint or a unique index), not a UI
problem.

## Step 3: the API

One table per flow from the recon map. For every route or server action:

`method path | what it does | who can call it | input | output | flow`

Plus webhooks in (Stripe, calendar providers) and out, and background jobs
(reminders, sync, cleanup) with their schedule.

Only official, public APIs with the user's own keys. Never the original app's
private endpoints, even if they are visible in a browser.

## Step 4: the parts that bite

Write a line on each that applies: time zones and daylight saving, idempotency
(webhooks arrive twice), race conditions, rate limits, file size limits,
search, realtime, offline, email deliverability, multi-tenancy, GDPR deletion.

## Step 5: build order

1. **Vertical slice.** The core loop end to end, ugly: sign up, do the one
   thing, see the result. Proves the stack.
2. **Must-haves** from `features.csv`, by area.
3. **Should-haves**, then could-haves.
4. **The fixes** 08-oportunidades finds, once it has run.

Each milestone lists its screens (S-IDs), tables and routes.

## Output

`vivendo-de-site/architecture.md`, the SQL in `vivendo-de-site/schema.sql` or as the first
migration, and a summary: stack in one line, table count, route count, the
three riskiest parts, and the next step: `/03-design`.

## Encerramento: próximo passo (obrigatório)

Ao terminar, faça sempre estas três coisas, nesta ordem:

1. Atualize `vivendo-de-site/progresso.md` (crie se não existir): uma linha por etapa, com ✅ e a data nas concluídas. Marque a Etapa 2 como concluída e anote em uma linha o resultado principal.
2. Mostre o resumo desta etapa (o que a seção Output acima pede) e o painel de progresso atualizado, com ✅ nesta etapa.
3. Termine com o bloco abaixo, escolhendo o próximo passo pela regra:

```
✅ Etapa 2 de 11 concluída: Planejar a estrutura
👉 Próximo passo: Etapa 3, Design e identidade visual
   O que ela faz: montar cores, tipografia e componentes em tokens.
   Para seguir, digite /03-design ou diga "seguir".
```

Se o usuário disser "seguir", "próximo" ou "continuar", carregue a skill do próximo passo e comece por ela.
