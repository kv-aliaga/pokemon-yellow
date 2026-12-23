# Organização da narrativa

## Ao editar

1. Consulte [direction.md](direction.md) para as decisões do autor. Registre cada decisão nessa página, sob o tema correspondente. Nos demais arquivos, use um link para a seção pertinente.
2. Consulte [timeline.md](timeline.md) ao mudar acesso, ordem ou estados. Registre as condições de entrada, saída e revisita, incluindo visitas fora da ordem numerada.
3. Edite o documento responsável pelo conteúdo local. Confira os documentos ligados à decisão e atualize cenas, referências e condições afetadas.
4. Ao concluir, confira cada decisão alterada em busca de cópias, links quebrados e contradições entre atos, estados e pós-jogo.

## Onde escrever

- [README.md](README.md) orienta a navegação. [story.md](story.md) resume a jornada.
- [locations/](locations/README.md) reúne os locais, interiores e interações. Use `routes/` para rotas, `underground-path/` para as passagens e `special/` para locais fora da exploração normal. Mantenha casas comuns no arquivo da cidade ou rota e crie arquivos próprios para complexos relevantes.
- `acts/` organiza a sequência narrativa e referencia os locais e as equipes. Use uma estrutura breve quando o conteúdo não sustentar cenas distintas.
- `characters/` guarda voz, motivação e evolução. `arcs/` acompanha relações entre atos. Ambos apontam para as decisões em direção e para as cenas.
- `world/` guarda lugares, objetos e documentos do universo. `side-quests/` guarda missões opcionais. `postgame/` guarda cenas e encontros após a Liga.
- [implementation-notes.md](implementation-notes.md) guarda evidências do código de Yellow e pendências técnicas.

## Cenas e estados

Em atos com cenas distintas, registre premissa, condições de entrada, sequência, variações, continuidade e saída conforme houver conteúdo. Vincule cada cena ao local e cada batalha à equipe. Preserve a ordem sugerida e sinalize revisitas ou condições que permitam outra ordem.

Em `locations/`, registre localização, presença, conhecimento e fala dos NPCs por estado. Para eventos de mapa, confira posição visual, coordenadas de interação e colisões conforme [maps.md](../../engineering/maps.md).

Trate decisões do autor como fatos. Registre questões ainda abertas em direção. Preserve falas e detalhes locais ao mover conteúdo. Para afirmações sobre a ROM, consulte o código de Yellow e registre a evidência em notas de implementação.

## Ao editar localizações

- Coloque a narrativa da hack perto do início, identificando o que está planejado e o que já foi implementado.
- Reúna cada NPC, suas falas, condições e ações na mesma seção. Vincule a declaração do objeto, a rotina e os textos às linhas relevantes do código.
- Inclua interiores, placas e interações com o cenário, inclusive eventos ocultos. Confira os mapas e a arte conforme [mapas](../../engineering/maps.md).
- Agrupe encontros por espécie e método em tabelas. Separe a taxa de encontro da distribuição das espécies e omita seções sem conteúdo.
- Preserve os links dos atos e demais documentos ao mover arquivos ou seções.
