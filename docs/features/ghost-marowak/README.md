# Marowak fantasma

Sprite de frente exclusivo para a revelação do Marowak da Torre Pokémon.
O sprite comum de Marowak permanece em `gfx/pokemon/front/marowak.png`.

## Referências

- [pret/pokeyellow, revisão b452f2ab](https://github.com/pret/pokeyellow/tree/b452f2ab07185075140061c5084ab866d5e4a794) — [fantasma](https://github.com/pret/pokeyellow/blob/b452f2ab07185075140061c5084ab866d5e4a794/gfx/battle/ghost.png) e [Marowak](https://github.com/pret/pokeyellow/blob/b452f2ab07185075140061c5084ab866d5e4a794/gfx/pokemon/front/marowak.png). Ambos coincidem pixel a pixel com os arquivos locais.
- [pret/pokered, revisão 1982c0c7](https://github.com/pret/pokered/tree/1982c0c7c5fee5ce28c6e3406cca1f4dc6b2b9c7) — [fantasma](https://github.com/pret/pokered/blob/1982c0c7c5fee5ce28c6e3406cca1f4dc6b2b9c7/gfx/battle/ghost.png), [Marowak](https://github.com/pret/pokered/blob/1982c0c7c5fee5ce28c6e3406cca1f4dc6b2b9c7/gfx/pokemon/front/marowak.png) e [sprite Red/Green](https://github.com/pret/pokered/blob/1982c0c7c5fee5ce28c6e3406cca1f4dc6b2b9c7/gfx/pokemon/front_rg/marowak.png).
- [Bulbapedia, Marowak fantasma](https://bulbapedia.bulbagarden.net/wiki/Marowak_(ghost)) — a mãe protege Cubone, morre pelas mãos da Equipe Rocket e é identificada pelo Silph Scope. O fantasma genérico aparece antes da revelação.

## Arte e integração

A dissolução começa nas extremidades inferiores e avança pelo corpo. A aura sobe pelos lados do crânio e do osso em mechas curvas de vapor. Os fragmentos, as mechas e a perda gradual de contraste são escolhas autorais. A forma de Alola não foi usada.
O PNG de 48×48 usa quatro tons de cinza opacos. A conversão RGBGFX e a compressão seguem o Makefile.
A animação de revelação carrega `gfx/battle/ghost_marowak.png` em uma seção própria. Outros usos do Marowak continuam com o sprite comum.

[Prévia ampliada](preview.png) · [Comparação, original à esquerda](comparison.png)

## Vista traseira

`gfx/battle/ghost_marowak_back.png` usa a base `gfx/pokemon/back/marowakb.png` em 32×32. A dissolução inferior e as mechas laterais seguem a direção artística da frente.
O recurso é incluído na ROM como `GhostMarowakPicBack`. A batalha da torre usa o sprite frontal do inimigo. O back permanece disponível para usos futuros e o Marowak comum continua com seu back original.

[Prévia traseira](back-preview.png) · [Comparação traseira](back-comparison.png)

## Verificação em jogo

Com o Silph Scope na mochila, suba à Torre Pokémon e aproxime-se da escada do 6º andar. Observe a revelação do fantasma e o sprite durante a batalha. Sem o Silph Scope, confira que o fantasma genérico continua aparecendo. Confira também um encontro com um Marowak comum. A execução em emulador permanece pendente.
