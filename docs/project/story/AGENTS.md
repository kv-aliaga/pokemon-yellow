# Organização da narrativa

## Ao editar

1. Consulte [direction.md](direction.md) para as decisões do autor. Registre cada decisão nessa página, sob o tema correspondente. Nos demais arquivos, use um link para a seção pertinente.
2. Consulte [timeline.md](timeline.md) ao mudar acesso, ordem ou estados. Registre as condições de entrada, saída e revisita, incluindo visitas fora da ordem numerada.
3. Edite o documento responsável pelo conteúdo local. Confira os documentos ligados à decisão e atualize cenas, referências e condições afetadas.
4. Ao concluir, confira cada decisão alterada em busca de cópias, links quebrados e contradições entre atos, estados e pós-jogo.

## Onde escrever

- [README.md](README.md) orienta a navegação. [story.md](story.md) resume a jornada.
- `acts/` guarda cenas, falas e interações no local em que ocorrem.
- `characters/` guarda voz, motivação e evolução. `arcs/` acompanha relações entre atos. Ambos apontam para as decisões em direção e para as cenas.
- `world/` guarda lugares, objetos e documentos do universo. `side-quests/` guarda missões opcionais. `postgame/` guarda cenas e encontros após a Liga.
- [implementation-notes.md](implementation-notes.md) guarda evidências do código de Yellow e pendências técnicas.

## Cenas e estados

Em cada ato, registre objetivo, condições de entrada, sequência, interações e saída conforme houver conteúdo. Para cada NPC, indique localização, presença, conhecimento e fala. Quando o progresso mudar a cena, registre a fala por estado. Para eventos de mapa, confira posição visual, coordenadas de interação e colisões conforme [maps.md](../../engineering/maps.md).

Trate decisões do autor como fatos. Registre questões ainda abertas em direção. Preserve falas e detalhes locais ao mover conteúdo. Para afirmações sobre a ROM, consulte o código de Yellow e registre a evidência em notas de implementação.
