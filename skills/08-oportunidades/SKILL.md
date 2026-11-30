---
name: 08-oportunidades
description: >-
  Etapa 8 de 11 do Vivendo de Site 1.0. Lê o que os usuários reais do app
  original dizem em avaliações públicas (App Store, Google Play, G2, Capterra,
  Trustpilot, Reddit, Reclame Aqui, Hacker News), ranqueia o que odeiam, o que
  falta e o que ninguém resolve, e transforma isso em plano de melhorias e
  posicionamento vendável. Toda citação é real e com link. Usar quando o
  usuário disser "o que as pessoas odeiam no X", "ler as avaliações", "como
  faço o meu melhor", "achar a brecha", "como posicionar", "deixar vendável",
  ou depois da etapa Comparar.
---

# Etapa 8 de 11: Oportunidades: o que os usuários odeiam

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
🧭 Vivendo de Site 1.0 · Etapa 8 de 11: Oportunidades: o que os usuários odeiam
⬜ 1 Investigar · ⬜ 2 Planejar · ⬜ 3 Design · ⬜ 4 Construir · ⬜ 5 Backend · ⬜ 6 Testar · ⬜ 7 Comparar · ▶️ 8 Oportunidades · ⬜ 9 Marca · ⬜ 10 Lançamento · ⬜ 11 Publicar
```

Em seguida, diga em uma frase o que esta etapa vai entregar. Se uma etapa
anterior que esta precisa ainda não foi feita, avise e sugira rodá-la antes.

**Durante o trabalho**, ao passar de um passo para outro desta etapa, diga em
qual está (por exemplo: "Etapa 8 · Passo 2 de N: ...").

## Método

A straight copy of an app has no reason to exist. This skill finds the reason:
what the original's users hate, in their own words, and fixes it in yours.

Tool in this folder:

```bash
python3 reviews.py vivendo-de-site/reviews.csv --out vivendo-de-site/feedback.md
```

## The rules, which are not negotiable

- **Never fabricate.** No invented reviews, quotes, ratings, counts, users or
  sources. If a source cannot be reached, say so and move on. If there are 14
  reviews, say 14.
- **Every quote is verbatim and linked.** Copied exactly from the page, with
  the URL of the review or thread. `reviews.py` drops any row without a link.
- **Reading, not scraping.** Read review pages the way a person does, in the
  browser, and copy rows into the sheet. No scraping libraries against stores
  or review sites whose terms forbid it. Official public feeds and APIs are
  fine within their terms: Apple's customer reviews RSS feed
  (`https://itunes.apple.com/us/rss/customerreviews/id=<APP_ID>/sortBy=mostRecent/json`),
  the Hacker News Algolia API (`hn.algolia.com/api/v1/search?query=...`),
  Reddit's official API under its terms.
- **No fake reviews, ever.** Not for your app, not against theirs. It is
  illegal in the US (the FTC's 2024 rule) and in many other places.
- **Reviewers are not your testimonials.** Their words are research. Do not
  put them on your landing page.

## Step 1: collect

Aim for 100+ reviews across at least three sources, recent first:

| source | where |
| --- | --- |
| App Store | the app page, Ratings and Reviews, See All; or the RSS feed above |
| Google Play | the listing, See all reviews, sort by newest |
| G2, Capterra, Trustpilot | the product's review pages, filter to 1 to 3 stars too |
| Reddit | search "X alternative", "switched from X", "X sucks", "X vs" |
| Hacker News | the Algolia API or site search, same queries |
| the original's own board | its public roadmap or feature-request board (Canny and similar) and the vote counts |
| its changelog | what it shipped, so you do not "fix" what is already fixed |

Each row in `vivendo-de-site/reviews.csv`: `source,url,date,rating,text`, text copied
exactly. Read the 3 and 4 star reviews too. "Love it, but..." is where the
best fixes hide.

## Step 2: rank

```bash
python3 reviews.py vivendo-de-site/reviews.csv --out vivendo-de-site/feedback.md
```

It sorts reviews into themes (`themes.json`, edit it for the app's category),
weights low ratings and recent reviews higher, marks themes with fewer than 3
reviews or only one source as thin, lists every request in the users' own
words, and surfaces low ratings that matched no theme. Read that last list by
hand. It is often the best part.

## Step 3: three lists

From `feedback.md`, write three ranked lists. Each item: the problem in one
line, how many reviews, how many sources, one or two linked quotes.

1. **What they hate.** Complaints about things the app does.
2. **What is missing.** Features people ask for by name.
3. **What is unsolved.** Whole jobs or groups the app ignores ("not built for
   teams", "useless for therapists"). These become positioning.

Thin themes are listed as thin. Do not present three angry Reddit comments as
a trend.

## Step 4: the fix plan

Pick the top 5 to 8 by evidence times how cheaply you can fix them. For each:
what to build or change, size (S, M, L), which skill does it, and the
evidence. Add each one to `vivendo-de-site/features.csv` as a row with `original` set
to `no`. Pricing and billing complaints go to `/10-lancamento`.

## Step 5: the angle

Three positioning options, each grounded in a top theme:

```
For {{who}} who {{hate this about the original, in plain words}},
{{your app}} {{does this instead}}.
Evidence: {{theme}}, {{n}} reviews across {{n}} sources.
```

Recommend one. It drives 09-marca's name and voice and 10-lancamento's
hero. Do not put the original's name in your app name, ads or store listing.
A factual comparison page is a legal question for a lawyer in your country.

## Output

`vivendo-de-site/reviews.csv`, `vivendo-de-site/feedback.md`, `vivendo-de-site/fixes.md` (three
lists, fix plan, angle), new rows in `features.csv`, and a summary that
states the sample size. Next: `/09-marca`.

## Encerramento: próximo passo (obrigatório)

Ao terminar, faça sempre estas três coisas, nesta ordem:

1. Atualize `vivendo-de-site/progresso.md` (crie se não existir): uma linha por etapa, com ✅ e a data nas concluídas. Marque a Etapa 8 como concluída e anote em uma linha o resultado principal.
2. Mostre o resumo desta etapa (o que a seção Output acima pede) e o painel de progresso atualizado, com ✅ nesta etapa.
3. Termine com o bloco abaixo, escolhendo o próximo passo pela regra:

```
✅ Etapa 8 de 11 concluída: Oportunidades: o que os usuários odeiam
👉 Próximo passo: Etapa 9, Marca própria
   O que ela faz: dar nome, cores e voz próprios ao app.
   Para seguir, digite /09-marca ou diga "seguir".
```

Se o usuário disser "seguir", "próximo" ou "continuar", carregue a skill do próximo passo e comece por ela.
