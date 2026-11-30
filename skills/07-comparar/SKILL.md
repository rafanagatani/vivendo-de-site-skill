---
name: 07-comparar
description: >-
  Etapa 7 de 11 do Vivendo de Site 1.0. Compara o app com o original: nota de
  paridade de funcionalidades (pesada por obrigatório, desejável, opcional)
  com a lista do que falta, e comparação de layout por prints que ignora
  cores. Usar quando o usuário disser "quão perto está do original", "comparar
  com o original", "o que falta", "checar paridade", "está pronto?", ou depois
  da etapa Testar.
---

# Etapa 7 de 11: Comparar com o original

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
🧭 Vivendo de Site 1.0 · Etapa 7 de 11: Comparar com o original
⬜ 1 Investigar · ⬜ 2 Planejar · ⬜ 3 Design · ⬜ 4 Construir · ⬜ 5 Backend · ⬜ 6 Testar · ▶️ 7 Comparar · ⬜ 8 Oportunidades · ⬜ 9 Marca · ⬜ 10 Lançamento · ⬜ 11 Publicar
```

Em seguida, diga em uma frase o que esta etapa vai entregar. Se uma etapa
anterior que esta precisa ainda não foi feita, avise e sugira rodá-la antes.

**Durante o trabalho**, ao passar de um passo para outro desta etapa, diga em
qual está (por exemplo: "Etapa 7 · Passo 2 de N: ...").

## Método

Two tools in this folder, both standard-library Python, no installs:

```bash
python3 parity.py vivendo-de-site/features.csv                         # feature parity + missing list
python3 imgdiff.py vivendo-de-site/screens/S07.png vivendo-de-site/clone-screens/S07.png --out diff-S07.png
python3 imgdiff.py a.png b.png --json > vivendo-de-site/diffs/S07.json # for parity.py --visual
python3 parity.py vivendo-de-site/features.csv --visual vivendo-de-site/diffs/*.json --markdown > vivendo-de-site/parity.md
```

## What parity means here

**Parity means it does the same job, not that it looks the same.** The
feature score is the number that matters: can a user do everything they could
do in the original. The layout score checks structure (is the information in
the same places, in the same hierarchy), because that is what makes a switcher
feel at home. It deliberately ignores colour, because 09-marca changes
every colour on purpose. Do not chase pixel parity with the original. Its
exact look is its trade dress, and it changes before launch.

## Step 1: feature parity

Make sure `vivendo-de-site/features.csv` is current: every row's `clone` column is
`yes`, `partial` (with a note), `no`, or `skip` (with a reason). Then:

```bash
python3 parity.py vivendo-de-site/features.csv
```

It weights must 3, should 2, could 1, counts partial as half, leaves out
`skip` rows and rows you added that the original does not have, and prints:
the score, must-haves done of total, each area weakest first, and the missing
list in build order. Must-haves not done means not shippable, and it says so.

## Step 2: layout diff

For each key screen, take two screenshots at the **same viewport** (1440x900
desktop, 390x844 mobile) in the **same state** (same data shape, same tab
open, logged in the same way). The original's come from public pages or the
user's own account, saved in `vivendo-de-site/screens/`. The clone's go in
`vivendo-de-site/clone-screens/`.

```bash
python3 imgdiff.py vivendo-de-site/screens/S07.png vivendo-de-site/clone-screens/S07.png --out vivendo-de-site/diffs/S07.png
```

Layout mode (default) turns both into edge maps, cuts them into a grid, and
compares where things are, scoring only cells with something in them. It
reports the score (matches 90+, close 75+, partly 50+, different), the
regions that differ (in the original's pixel coordinates, biggest first), and
a height difference if the clone's page is much longer or shorter. Retina and
non-retina screenshots compare fine: both are scaled to the same width.

`--mode pixel` is exact comparison. Use it for your own regressions (clone
today against clone last week), not against the original.

## Step 3: behaviour diff

Walk each flow in both apps and compare what the scores cannot see: clicks to
finish the core flow, what happens on errors, what is remembered between
visits, what emails arrive. Fewer clicks than the original is a win. Write
each difference as: flow, original does, clone does, fix or keep.

## Step 4: the report

`vivendo-de-site/parity.md`: overall score, feature score, layout score per screen,
missing features in build order, behaviour differences, and a verdict:

- **not shippable**: any must-have missing, or any open S1 bug
- **shippable**: all must-haves done, feature score 80+, no open S1 or S2
- **better than the original**: shippable, plus fixes from
  08-oportunidades. This is the goal. A straight copy has no reason to exist.

Give honest numbers. A clone at 62% is at 62%.

## Output

`vivendo-de-site/parity.md`, the diff images, and the top five things to build next.
Then `/04-construir` for the gaps, or `/08-oportunidades` if parity is
there.

## Encerramento: próximo passo (obrigatório)

Ao terminar, faça sempre estas três coisas, nesta ordem:

1. Atualize `vivendo-de-site/progresso.md` (crie se não existir): uma linha por etapa, com ✅ e a data nas concluídas. Marque a Etapa 7 como concluída e anote em uma linha o resultado principal.
2. Mostre o resumo desta etapa (o que a seção Output acima pede) e o painel de progresso atualizado, com ✅ nesta etapa.
3. Termine com o bloco abaixo, escolhendo o próximo passo pela regra:

Se falta algo obrigatório (veredito: não publicável):

```
✅ Etapa 7 de 11 concluída: Comparar com o original
👉 Próximo passo: Etapa 4, Construir as telas
   O que ela faz: construir o que falta, na ordem da lista.
   Para seguir, digite /04-construir ou diga "seguir".
```

Se a paridade já está boa:

```
✅ Etapa 7 de 11 concluída: Comparar com o original
👉 Próximo passo: Etapa 8, Oportunidades: o que os usuários odeiam
   O que ela faz: descobrir o que os usuários do original odeiam e fazer melhor.
   Para seguir, digite /08-oportunidades ou diga "seguir".
```

Se o usuário disser "seguir", "próximo" ou "continuar", carregue a skill do próximo passo e comece por ela.
