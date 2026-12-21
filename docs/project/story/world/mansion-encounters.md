# Encontros da Mansion no estado 3

Plano para as ruínas após o assalto à Silph Co. Os estados 1 e 2 não têm encontros selvagens. A entrada no estado 3 fica disponível após a saída de Giovanni.

## Distribuição

Usar caminhada nos quatro mapas internos. A taxa por passo é 10/256 (3,91%) em cada andar, seguindo a taxa das [tabelas atuais](../../../../data/wild/maps/PokemonMansion1F.asm). Os pesos abaixo são condicionais ao início de um encontro. Cada coluna de andar contém nível e espécie.

| Slot | Peso | Chance | 1F | 2F | 3F | B1F |
|---:|---:|---:|---|---|---|---|
| 1 | 51/256 | 19.92% | 32 Growlithe | 35 Grimer | 38 Koffing | 40 Muk |
| 2 | 51/256 | 19.92% | 33 Grimer | 35 Koffing | 38 Grimer | 40 Weezing |
| 3 | 39/256 | 15.23% | 33 Koffing | 36 Magnemite | 39 Magnemite | 39 Koffing |
| 4 | 25/256 | 9.77% | 34 Magnemite | 36 Growlithe | 40 Ninetales | 41 Magneton |
| 5 | 25/256 | 9.77% | 35 Growlithe | 37 Muk | 40 Weezing | 38 Ditto |
| 6 | 25/256 | 9.77% | 35 Grimer | 37 Weezing | 40 Muk | 41 Electrode |
| 7 | 13/256 | 5.08% | 34 Voltorb | 37 Voltorb | 40 Voltorb | 42 Ninetales |
| 8 | 13/256 | 5.08% | 36 Muk | 36 Ditto | 40 Ditto | 38 Grimer |
| 9 | 11/256 | 4.30% | 34 Ditto | 38 Magneton | 41 Magneton | 42 Ditto |
| 10 | 3/256 | 1.17% | 36 Weezing | 39 Electrode | 42 Electrode | 40 Ponyta |

## Critério de seleção

- Ditto aparece em todos os andares, com maior frequência no B1F para destacar a área mais profunda das ruínas.
- Grimer, Muk, Koffing e Weezing representam resíduos e a presença da Rocket. Magnemite, Magneton, Voltorb e Electrode representam os equipamentos e as equipes dos cientistas.
- Growlithe, Ninetales e Ponyta vêm das equipes dos pesquisadores da área e dos treinadores ligados à Mansion. A frequência de espécies de Fogo diminui nos andares internos.
- As espécies foram selecionadas a partir das equipes de Scientist, Rocket e dos treinadores da Mansion classificados como Burglar no código. Blaine fornece a referência para Ninetales. Ver [parties.asm](../../../../data/trainers/parties.asm), [1F](../../../../scripts/PokemonMansion1F.asm), [2F](../../../../scripts/PokemonMansion2F.asm), [3F](../../../../scripts/PokemonMansion3F.asm) e [B1F](../../../../scripts/PokemonMansionB1F.asm).
- Rattata, Raticate e Magmar das tabelas selvagens atuais ficam fora deste plano do estado 3. O catálogo V1 prevê Magmar no B1F. A regra autoral de restringir as espécies às equipes e a Ditto prevalece neste estado.

## Níveis e implementação

Os níveis seguem os dados de caminhada de [level-insights.json](../../../encounters/level-insights.json). As medianas atuais são 34, 37, 40 e 38 para 1F, 2F, 3F e B1F. O plano concentra os níveis perto dessas medianas e eleva o B1F para 38–42 como área final das ruínas.

Os pesos seguem [probabilities.asm](../../../../data/wild/probabilities.asm). Somam 256 por andar. A taxa de encontros e a seleção de tabelas dependente do estado ainda precisam ser ligadas ao motor. Os dados existentes em `data/wild/maps/` permanecem como referência do jogo atual.
