# Equipes de treinadores notáveis

Planejamento de batalhas da hack. Cada treinador tem um arquivo canônico com a ordem dos Pokémon, níveis, golpes e itens que o treinador pode usar. Os valores são propostas de balanceamento, salvo quando o encontro indica evidência existente.

## Treinadores

### Ginásios

Cada líder pode ser enfrentado uma vez por ciclo da Liga. Uma nova vitória na Liga libera outra luta contra cada líder. Consulte [a direção](../direction.md#rematches-de-ginásio).
- [Brock](leaders/brock.md)
- [Misty](leaders/misty.md)
- [Lt. Surge](leaders/lt-surge.md)
- [Erika](leaders/erika.md)
- [Koga](leaders/koga.md)
- [Sabrina](leaders/sabrina.md)
- [Blaine](leaders/blaine.md)
- [Viridian](leaders/viridian.md) — Giovanni e Blue.

### Elite dos Quatro
- [Lorelei](elite-four/lorelei.md)
- [Bruno](elite-four/bruno.md)
- [Agatha](elite-four/agatha.md)
- [Lance](elite-four/lance.md)

### Confrontos especiais
- [Kavhsao](kavhsao.md)
- [Imposter Oak](imposter-oak.md)
- [Professor Oak](professor-oak.md)

## Como ler

- A ordem é a ordem de envio. Golpes ausentes deixam slots vazios. Os links dos golpes apontam para a espécie, o aprendizado por nível ou os overrides existentes. Um golpe ligado à tabela de TM/HM indica compatibilidade, não aquisição já implementada.
- Os itens são consumíveis usados pelo treinador durante a batalha. Quantidades e gatilhos são limites propostos por confronto. A Special Stone é recompensa, fora da bolsa de batalha.
- A geração padrão de golpes de treinadores pode produzir conjuntos diferentes. Para reproduzir as tabelas, planeje overrides em [special_moves.asm](../../../../data/trainers/special_moves.asm) e confira [read_trainer_party.asm](../../../../engine/battle/read_trainer_party.asm).
- O motor já possui rotinas para Potion, Super Potion, Hyper Potion, Full Heal e Full Restore em [trainer_ai.asm](../../../../engine/battle/trainer_ai.asm). A classe e o contador de IA são definidos em [ai_pointers.asm](../../../../data/trainers/ai_pointers.asm). As quantidades e combinações aqui propostas exigem verificar ou adaptar a IA por confronto, inclusive o controle de usos e a prioridade dos gatilhos.
- A divisão física/especial segue o tipo do golpe em Yellow. Consulte [moves.asm](../../../../data/moves/moves.asm) para tipo, poder e efeito, [evos_moves.asm](../../../../data/pokemon/evos_moves.asm) para aprendizado e [parties.asm](../../../../data/trainers/parties.asm) para as equipes de referência.
- A progressão proposta usa espécies presentes no checkout. A forma com armadura está descrita em [Mewtwo](../characters/mewtwo.md). Os rematches dependem da liberação pós-Liga prevista na [especificação](../../spec.md).

## Decisões abertas

- Confirmar o desafio opcional de Blaine.

- Revisar as equipes propostas de Imposter Oak e Professor Oak.
- Definir a implementação de Armored Mewtwo e a política final de itens e IA por encontro.
