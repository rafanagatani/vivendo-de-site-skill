# Vivendo de Site 1.0

11 etapas para transformar um app de referência em um app seu: investigar,
reconstruir, testar, achar o que os usuários do original odeiam, dar marca
própria e colocar no ar.

Cada etapa mostra em que ponto do processo você está e, no final, sugere o
próximo passo com o comando pronto para seguir.

## Instalação

São 12 skills soltas. Os comandos ficam curtos: `/00-painel`, `/01-investigar` e assim por diante.

**Claude Code:**

```bash
git clone https://github.com/rafanagatani/vivendo-de-site-skill.git
cp -r vivendo-de-site-skill/skills/* ~/.claude/skills/
```

Só para um projeto: copie as mesmas pastas para `.claude/skills/` dentro do projeto.

**App do Claude:** envie cada pasta de `skills/` compactada em .zip (uma skill por arquivo) na área de Skills das configurações. Instale as 12 para o fluxo completo funcionar.

## As etapas

| comando | o que faz |
| --- | --- |
| `/00-painel` | Mostra as 11 etapas, onde o projeto está e o próximo passo. |
| `/01-investigar` | Investiga o app: telas, fluxos, componentes, modelo de dados e matriz de funcionalidades. |
| `/02-planejar` | Planeja stack, banco de dados, API e ordem de construção. |
| `/03-design` | Monta o sistema de design em tokens, com assets próprios. |
| `/04-construir` | Constrói o app tela por tela. |
| `/05-backend` | Login, banco, pagamentos, e-mails e integrações. |
| `/06-testar` | Testa cada fluxo e registra os bugs por gravidade. |
| `/07-comparar` | Nota de paridade com o original e o que falta. |
| `/08-oportunidades` | Lê avaliações reais e transforma reclamações em melhorias e posicionamento. |
| `/09-marca` | Nome, paleta, logo, voz e varredura de restos do original. |
| `/10-lancamento` | Landing page, preço e ficha das lojas. |
| `/11-publicar` | Checagem final e publicação no seu domínio. |

Ordem:

```
investigar -> planejar -> design -> construir -> backend -> testar -> comparar -> oportunidades -> marca -> lançamento -> publicar
```

Também dá para pedir em linguagem natural ("quero fazer um app igual ao X",
"qual o próximo passo?", "seguir").

Os arquivos de cada projeto ficam na pasta `vivendo-de-site/` do projeto, com
um `progresso.md` que cada etapa atualiza.

## Ferramentas

Seis scripts em Python puro (3.8+), sem instalar nada e sem acessar a rede:
`03-design/contrast.py`, `07-comparar/imgdiff.py`, `07-comparar/parity.py`,
`08-oportunidades/reviews.py`, `09-marca/sweep.py`, `10-lancamento/listing.py`.

```bash
python3 -m unittest discover -s tests
```

## Regras

- Reconstrói funcionalidades e fluxos, nunca código, logo, textos ou conteúdo
  do original.
- Só fontes públicas e a conta do próprio usuário.
- Nada vai ao ar sem marca própria e varredura limpa.
- Nenhuma avaliação, citação ou número inventado.
- Não é aconselhamento jurídico. Antes de vender, cheque a marca e fale com um
  advogado se houver dinheiro em jogo.

## Licença

MIT. Veja o arquivo LICENSE.
