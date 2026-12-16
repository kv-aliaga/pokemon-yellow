# Ho-Oh na equipe de Kavhsao

## Integração

Ho-Oh usa o índice interno reservado `$1F` e o índice local de Pokédex 152. Seu número nacional oficial é 250. A equipe usa Ho-Oh no quarto slot, nível 87. Os outros cinco integrantes e seus golpes foram comparados com a ROM anterior à alteração e permanecem iguais.

Os dados-base são 106 HP, 130 ataque, 90 defesa, 90 velocidade e 255 Special, total 671. Crystal separa ataque especial 110 e defesa especial 154. Yellow tem um único byte Special. A soma 264 foi limitada a 255 para fortalecer deliberadamente o chefe. O maior total entre as outras espécies locais é 590, de Mewtwo. Os tipos são Fire/Flying. A tabela global de tipos permanece intacta.

Os golpes são Fire Blast, Thunderbolt, Earthquake e Recover, nessa ordem. Os PP do quarto integrante são inicializados após os overrides. A seleção de golpes de Kavhsao favorece Recover abaixo de metade do HP quando disponível. As outras classes mantêm a seleção anterior.

## Gráficos e tabelas

Os PNGs vieram de [Crystal na revisão fixada](https://github.com/pret/pokecrystal/tree/96e5274b540c3b7f82be6622c18b6c419ea81f72/gfx/pokemon/ho_oh). O frontal usa o primeiro quadro da tira 56×280. Os índices 0, 1, 2 e 3 foram mapeados para 255, 170, 85 e 0 em cinza. A traseira foi reduzida de 48×48 para 32×32 com correções de contorno orientadas pela cobertura dos pixels de origem. As prévias ampliadas foram inspecionadas visualmente.

Os arquivos `.pic` são produzidos pelo fluxo PNG → 2bpp → pkmncompress do Makefile. Os dois sprites ficam juntos na seção Ho-Oh Pics, no banco $10. A seleção de banco em `UncompressMonSprite` trata explicitamente o índice $1F. O grito reutiliza o de Moltres.

Foram atualizados os dados de espécie, conversões de índice, nomes, evolução e golpes, grito, entrada da Pokédex, ícone e paleta. Os arrays de vistos e obtidos continuam com 19 bytes cada. Os endereços correspondentes no símbolo da ROM anterior e da nova coincidem.

## Verificação

O alvo `make yellow` concluiu assemble, link e rgbfix na raiz. A ROM, os símbolos, o mapa e o log estão na raiz. O save `pokeyellow.sav` permaneceu intacto, com SHA-256 `413a893a9beb29d0118e0b245de2aee02367397b87df55058cf3f24ef7e2791d`.

A inspeção da ROM ligada confirmou os dados de atributos, os ponteiros dos sprites no banco $10, o total máximo e os quatro golpes do slot 4. A comparação com a ROM anterior confirmou que apenas o ID de espécie desse slot mudou na equipe e que os overrides dos outros cinco não mudaram.

As fórmulas de atributos em `home/move_mon.asm` usam aritmética de vários bytes e limitam atributos finais a 999. Em `engine/battle/core.asm`, o cálculo de dano reduz atributos grandes e limita o dano neutro. O código registra uma limitação preexistente de Reflect/Light Screen quando a defesa relevante é pelo menos 512. Nenhuma fórmula global foi alterada.

Não houve teste de gameplay observado. Para verificar no SameBoy, carregue `pokeyellow.gbc` com uma cópia de `pokeyellow.sav`, entre na batalha de Kavhsao e avance até o quarto Pokémon. Confira o nome, nível 87 e o retrato frontal. Observe o sprite traseiro em uma visualização de equipe caso Ho-Oh seja disponibilizado em um save de teste. Para conferir atributos e golpes do adversário diretamente, use os símbolos `pokeyellow.sym` no depurador do Emulicious e examine `wEnemyMonBaseStats`, `wEnemyMonMoves` e `wEnemyMonPP` durante o turno de Ho-Oh. Observe a escolha de Recover com HP abaixo da metade.

## Disponibilização futura

Ho-Oh é exclusivo da equipe do treinador nesta alteração. Um encontro, evento ou método de captura para o jogador exige planejamento próprio, incluindo persistência, Pokédex e testes de obtenção e salvamento.
