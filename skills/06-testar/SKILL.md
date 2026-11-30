---
name: 06-testar
description: >-
  Etapa 6 de 11 do Vivendo de Site 1.0. Testa cada fluxo do app atrás de bugs:
  plano de testes com caminho feliz e casos extremos, testes automáticos com
  Playwright, clique a clique manual onde não der para automatizar, e
  relatório de bugs com gravidade. Usar quando o usuário disser "testar o
  app", "achar bugs", "fazer QA", "clicar em tudo", "testes e2e", "está
  funcionando?", ou depois das etapas Construir ou Backend.
---

# Etapa 6 de 11: Testar e caçar bugs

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
🧭 Vivendo de Site 1.0 · Etapa 6 de 11: Testar e caçar bugs
⬜ 1 Investigar · ⬜ 2 Planejar · ⬜ 3 Design · ⬜ 4 Construir · ⬜ 5 Backend · ▶️ 6 Testar · ⬜ 7 Comparar · ⬜ 8 Oportunidades · ⬜ 9 Marca · ⬜ 10 Lançamento · ⬜ 11 Publicar
```

Em seguida, diga em uma frase o que esta etapa vai entregar. Se uma etapa
anterior que esta precisa ainda não foi feita, avise e sugira rodá-la antes.

**Durante o trabalho**, ao passar de um passo para outro desta etapa, diga em
qual está (por exemplo: "Etapa 6 · Passo 2 de N: ...").

## Método

Reads the flows in `vivendo-de-site/recon.md`. Writes `vivendo-de-site/test-plan.md`,
`vivendo-de-site/bugs.md`, and end-to-end tests in the project (`e2e/`). Templates in
this folder: `test-plan.md`, `bug-report.md`, `e2e.example.spec.ts`.

## The rule

**Test your clone, not the original.** Never load test, fuzz, script or
hammer the original app's servers. Using the original by hand, as a normal
user, to see how it behaves is fine.

## Step 1: the plan

For every flow F01, F02... in the recon map, write:

- **Happy path**: the steps, and what the user should see at the end.
- **Edge cases** that apply. Go down this list for every flow:
  empty input, very long input, emoji and accents, two tabs at once,
  double click on submit, back button mid-flow, refresh mid-flow, slow
  network, offline, expired session, second user's data (must be invisible),
  time zones and daylight saving, mobile width, keyboard only, screen reader
  labels.
- **Negative cases**: wrong password, card declined (Stripe test card
  `4000 0000 0000 0002`), permission denied, deleted record.

Number every case: F01-H1, F01-E3, F01-N2.

## Step 2: automate what you can

Playwright, one spec per flow, against the local dev server with seed data.
Use roles and labels for selectors (`getByRole('button', { name: 'Book' })`),
never CSS classes. See `e2e.example.spec.ts`.

```bash
npm i -D @playwright/test && npx playwright install chromium
npx playwright test
```

Add to every spec: fail on console errors, fail on any 5xx response, and an
axe accessibility scan (`@axe-core/playwright`) on each screen.

## Step 3: click through the rest

What cannot be automated (emails arriving, OAuth with real providers,
payments end to end, visual glitches) gets a manual pass. If a browser tool is
available, drive the local clone with it and screenshot each step. Otherwise
give the user the checklist and wait for answers.

## Step 4: report bugs

Every bug goes in `vivendo-de-site/bugs.md` in the `bug-report.md` format: an ID, a
severity, exact steps, expected, actual, evidence. Severity:

| | means |
| --- | --- |
| S1 | data loss, security hole, payments wrong, core flow blocked |
| S2 | a feature broken, no workaround |
| S3 | broken with a workaround, or visibly wrong |
| S4 | cosmetic |

Only report what you reproduced. "Might be an issue" goes in a separate
"to check" list.

## Step 5: fix loop

Fix S1 and S2 first. For every fix: write the failing test first, fix, watch
it pass, keep the test. Re-run the whole suite after each batch. Update
`bugs.md` with the commit that fixed each one.

## Output

`test-plan.md`, the specs, `bugs.md`, and a summary: cases run, passed,
failed, bugs by severity, fixed so far. Ship nothing with an open S1. Next:
`/07-comparar`.

## Encerramento: próximo passo (obrigatório)

Ao terminar, faça sempre estas três coisas, nesta ordem:

1. Atualize `vivendo-de-site/progresso.md` (crie se não existir): uma linha por etapa, com ✅ e a data nas concluídas. Marque a Etapa 6 como concluída e anote em uma linha o resultado principal.
2. Mostre o resumo desta etapa (o que a seção Output acima pede) e o painel de progresso atualizado, com ✅ nesta etapa.
3. Termine com o bloco abaixo, escolhendo o próximo passo pela regra:

Se ainda há bug S1 ou S2 aberto:

```
✅ Etapa 6 de 11 concluída: Testar e caçar bugs
👉 Próximo passo: Etapa 6, Testar e caçar bugs
   O que ela faz: rodar de novo depois de corrigir.
   Para seguir, digite /06-testar ou diga "seguir".
```

Se não há bug S1 ou S2 aberto:

```
✅ Etapa 6 de 11 concluída: Testar e caçar bugs
👉 Próximo passo: Etapa 7, Comparar com o original
   O que ela faz: medir quão perto o app está do original.
   Para seguir, digite /07-comparar ou diga "seguir".
```

Se o usuário disser "seguir", "próximo" ou "continuar", carregue a skill do próximo passo e comece por ela.
