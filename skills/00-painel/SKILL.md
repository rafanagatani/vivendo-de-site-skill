---
name: 00-painel
description: >-
  Painel do Vivendo de Site 1.0: mostra as 11 etapas para transformar um app
  de referência em um app próprio (investigar, planejar, design, construir,
  backend, testar, comparar, oportunidades, marca, lançamento, publicar), em
  qual etapa o projeto está e qual é o próximo passo. Usar quando o usuário
  disser "vivendo de site", "painel", "onde estou", "em que etapa estou",
  "qual o próximo passo", "status do projeto", "por onde começo", "quais são
  as etapas", ou "continuar o projeto".
---

# Painel do Vivendo de Site 1.0

Converse sempre com o usuário em português do Brasil, em linguagem simples.

## As 11 etapas

| etapa | comando | o que entrega | arquivo que marca como feita |
| --- | --- | --- | --- |
| 1 Investigar | `/01-investigar` | mapa de telas, fluxos, dados e funcionalidades do app de referência | `recon.md` |
| 2 Planejar | `/02-planejar` | stack, banco de dados, rotas e ordem de construção | `architecture.md` |
| 3 Design | `/03-design` | cores, tipografia, espaçamentos e componentes em tokens | `design/tokens.json` |
| 4 Construir | `/04-construir` | as telas, uma por uma, com todos os estados | `build-log.md` |
| 5 Backend | `/05-backend` | login, banco, pagamentos, e-mails e integrações | `backend.md` |
| 6 Testar | `/06-testar` | plano de testes, testes automáticos e lista de bugs | `bugs.md` |
| 7 Comparar | `/07-comparar` | nota de paridade com o original e o que falta | `parity.md` |
| 8 Oportunidades | `/08-oportunidades` | o que os usuários do original odeiam, plano de melhorias e posicionamento | `fixes.md` |
| 9 Marca | `/09-marca` | nome, paleta, briefing de logo, voz e varredura limpa | `brand.md` |
| 10 Lançamento | `/10-lancamento` | landing page, preço e ficha das lojas | `launch/landing.md` |
| 11 Publicar | `/11-publicar` | checagem final, domínio, DNS e app no ar | `deploy.md` |

Todos os arquivos ficam na pasta `vivendo-de-site/` do projeto do usuário.

## O que fazer

1. Descubra o progresso: leia `vivendo-de-site/progresso.md` se existir. Se
   não existir, veja quais dos arquivos da última coluna já existem em
   `vivendo-de-site/`. Se não houver pasta nenhuma, o projeto ainda não
   começou.
2. Mostre o painel, com ✅ nas etapas concluídas, ▶️ na etapa atual (a
   primeira não concluída) e ⬜ nas demais:

   ```
   🧭 Vivendo de Site 1.0 · Você está na Etapa N de 11: {nome}
   ✅ 1 Investigar · ✅ 2 Planejar · ▶️ 3 Design · ⬜ 4 Construir · ⬜ 5 Backend · ⬜ 6 Testar · ⬜ 7 Comparar · ⬜ 8 Oportunidades · ⬜ 9 Marca · ⬜ 10 Lançamento · ⬜ 11 Publicar
   ```

3. Se `progresso.md` tiver o resultado de cada etapa, liste em uma linha
   cada o que já saiu de cada etapa concluída.
4. Se houver bugs S1 ou S2 abertos em `bugs.md`, ou se `parity.md` disser
   "não publicável", avise: isso muda o próximo passo (Testar ou Construir de
   novo, antes de seguir).
5. Termine sempre com:

   ```
   👉 Próximo passo: Etapa N, {nome}
      O que ela faz: {uma linha}.
      Para seguir, digite /NN-nome ou diga "seguir".
   ```

   Projeto novo: o próximo passo é a Etapa 1, e peça o link ou o nome do app
   de referência.

Se o usuário disser "seguir", "próximo" ou "continuar", carregue a skill da
etapa sugerida e comece por ela. O usuário pode rodar qualquer etapa sozinha
(por exemplo, Oportunidades num app que ainda só está considerando).

## Regras que valem para todas as etapas

- Reconstrói o que um app **faz** (funcionalidades e fluxos), nunca o que ele
  **possui**: código, logo, textos, conteúdo, marca.
- Só fontes públicas e a conta do próprio usuário. Nada de raspar dados atrás
  de login ou contra os termos de uso.
- Nada vai ao ar sem marca própria: a Etapa 11 só publica com a varredura da
  Etapa 9 limpa.
- Nenhum dado, avaliação ou número inventado.
- Não é aconselhamento jurídico: antes de vender, checar marca (INPI) e falar
  com um advogado se houver dinheiro em jogo.
