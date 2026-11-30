---
name: 09-marca
description: >-
  Etapa 9 de 11 do Vivendo de Site 1.0. Dá nome e marca própria ao app:
  candidatos a nome com as checagens de marca registrada (INPI, USPTO),
  domínio, lojas e redes, nova paleta checada em contraste, briefing de logo,
  guia de voz, e uma varredura que acha qualquer resto do original no código.
  Usar quando o usuário disser "dar nome ao app", "criar a marca", "deixar com
  a minha cara", "escolher nome e cores", "briefing de logo", "tom de voz", ou
  depois da etapa Oportunidades. Sempre roda antes do Lançamento.
---

# Etapa 9 de 11: Marca própria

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
🧭 Vivendo de Site 1.0 · Etapa 9 de 11: Marca própria
⬜ 1 Investigar · ⬜ 2 Planejar · ⬜ 3 Design · ⬜ 4 Construir · ⬜ 5 Backend · ⬜ 6 Testar · ⬜ 7 Comparar · ⬜ 8 Oportunidades · ▶️ 9 Marca · ⬜ 10 Lançamento · ⬜ 11 Publicar
```

Em seguida, diga em uma frase o que esta etapa vai entregar. Se uma etapa
anterior que esta precisa ainda não foi feita, avise e sugira rodá-la antes.

**Durante o trabalho**, ao passar de um passo para outro desta etapa, diga em
qual está (por exemplo: "Etapa 9 · Passo 2 de N: ...").

## Método

Nothing launches under the original's identity. This skill is the line
between "a clone" and "your app".

Tool in this folder:

```bash
python3 sweep.py . --avoid "Original Name,Its Company" --domains original.com --colors "#006bff"
python3 sweep.py . --config vivendo-de-site/brand.json        # same, from the brand file
```

Writes `vivendo-de-site/brand.md` and `vivendo-de-site/brand.json` (`avoid`, `domains`,
`colors`, used by `sweep.py`, `listing.py` and 11-publicar).

## Step 1: the name

Read the angle from `vivendo-de-site/fixes.md`. Generate 20 candidates across styles:
descriptive (Booklink), compound (Slotwise), invented (Calvo), metaphor
(Harbor), verb (Book). Then cut to 5 with these filters:

- **Not confusingly similar to the original** in sound, look or meaning, and
  not to any other app in the same category. That is the test trademark
  offices use, so it is the test here. No puns on their name, no "-ly" twin.
- Short, spellable after hearing it once, no awkward meaning in big languages.
- Says something about the angle, or at least does not fight it.

## Step 2: the checks, run, not assumed

For each of the 5, a row per check. Mark each **to run**, or the result with
the date it was run. Never write "available" for a check nobody ran.

| check | where |
| --- | --- |
| US trademark | tmsearch.uspto.gov, the app's class (usually 9 and 42) |
| EU trademark | euipo.europa.eu eSearch, or TMview for many offices |
| Canada | ised-isde.canada.ca trademarks database |
| global | WIPO Global Brand Database |
| domain | `whois name.com`, or the registrar's search |
| App Store and Play | search the exact name |
| handles | X, Instagram, TikTok, GitHub |
| the web | search "name + category" |

These are screening checks, not legal clearance. Before spending money on
the name, a trademark lawyer should do a proper search.

## Step 3: palette

A new palette, written into the same token roles 03-design set up.
Pick a primary brand hue from a different family than the original's (if
theirs is blue, yours is not a nearby blue). Then:

```bash
python3 ../03-design/contrast.py vivendo-de-site/design/tokens.json
```

Zero AA failures. Add the original's brand colours to `brand.json` so the
sweep catches any that survive.

## Step 4: logo brief

Not a logo, a brief for whoever makes it (the user, a designer, an image
model):

- the idea in one line, tied to the name and angle
- mark type: wordmark, symbol plus wordmark, or monogram
- must work at 16px (favicon) and as a 1024px app icon
- deliverables: SVG, app icon 1024x1024 with no transparency for iOS,
  favicon set, social image 1200x630
- **must not resemble the original's mark**: no shared shape, colour pair or
  letterform trick. Put the original's logo next to the drafts and check.

## Step 5: voice

Three words for how it sounds, with what each does not mean ("direct, not
blunt"). Five do and don't pairs. Then rewrite the 10 most-seen strings in
the clone (sign up, empty states, the main button, the confirmation, the
error) in that voice. All fresh, none echoing the original's phrasing.

## Step 6: the sweep

Replace every placeholder name, colour and string. Then:

```bash
python3 sweep.py . --config vivendo-de-site/brand.json
```

It searches file contents and file names for the original's name (also inside
identifiers like `CalendlyEmbed`), domains and colours, skipping
`node_modules`, build output and the `vivendo-de-site/` planning folder. Exit 1 means
something is left. Fix until it says clean. Also check by eye: the favicon,
the page titles, the email templates, the OG image, the app icon.

## Output

`vivendo-de-site/brand.md` (name with checks, palette, logo brief, voice),
`vivendo-de-site/brand.json`, updated tokens, rewritten strings, and a clean sweep.
Next: `/10-lancamento`.

## Encerramento: próximo passo (obrigatório)

Ao terminar, faça sempre estas três coisas, nesta ordem:

1. Atualize `vivendo-de-site/progresso.md` (crie se não existir): uma linha por etapa, com ✅ e a data nas concluídas. Marque a Etapa 9 como concluída e anote em uma linha o resultado principal.
2. Mostre o resumo desta etapa (o que a seção Output acima pede) e o painel de progresso atualizado, com ✅ nesta etapa.
3. Termine com o bloco abaixo, escolhendo o próximo passo pela regra:

```
✅ Etapa 9 de 11 concluída: Marca própria
👉 Próximo passo: Etapa 10, Lançamento: landing page, preço e loja
   O que ela faz: escrever a landing page, definir o preço e preparar a loja.
   Para seguir, digite /10-lancamento ou diga "seguir".
```

Se o usuário disser "seguir", "próximo" ou "continuar", carregue a skill do próximo passo e comece por ela.
