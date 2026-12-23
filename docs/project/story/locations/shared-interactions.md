# Interações e serviços compartilhados

## Interações compartilhadas

Textos e serviços usados em mais de um mapa. As condições específicas de cada mapa constam no respectivo local.

<a id="compartilhada-bouldertext"></a>
### Boulder

[Fonte](../../../../home/overworld_text.asm).

> This requires
> STRENGTH to move!

[Fonte](../../../../data/text/text_1.asm).

<a id="compartilhada-celadonmart2fclerk1text"></a>
### Atendente — Celadon Mart, 2º andar (1)

[Fonte](../../../../data/items/marts.asm#L22).

Vende `GREAT_BALL`, `SUPER_POTION`, `REVIVE`, `SUPER_REPEL`, `ANTIDOTE`, `BURN_HEAL`, `ICE_HEAL`, `AWAKENING`, `PARLYZ_HEAL`.

<a id="compartilhada-celadonmart2fclerk2text"></a>
### Atendente — Celadon Mart, 2º andar (2)

[Fonte](../../../../data/items/marts.asm#L25).

Vende `TM_DOUBLE_TEAM`, `TM_REFLECT`, `TM_RAZOR_WIND`, `TM_HORN_DRILL`, `TM_EGG_BOMB`, `TM_MEGA_PUNCH`, `TM_MEGA_KICK`, `TM_TAKE_DOWN`, `TM_SUBMISSION`.

<a id="compartilhada-celadonmart4fclerktext"></a>
### Atendente — Celadon Mart, 4º andar

[Fonte](../../../../data/items/marts.asm#L28).

Vende `POKE_DOLL`, `FIRE_STONE`, `THUNDER_STONE`, `WATER_STONE`, `LEAF_STONE`.

<a id="compartilhada-celadonmart5fclerk1text"></a>
### Atendente — Celadon Mart, 5º andar (1)

[Fonte](../../../../data/items/marts.asm#L31).

Vende `X_ACCURACY`, `GUARD_SPEC`, `DIRE_HIT`, `X_ATTACK`, `X_DEFEND`, `X_SPEED`, `X_SPECIAL`.

<a id="compartilhada-celadonmart5fclerk2text"></a>
### Atendente — Celadon Mart, 5º andar (2)

[Fonte](../../../../data/items/marts.asm#L34).

Vende `HP_UP`, `PROTEIN`, `IRON`, `CARBOS`, `CALCIUM`.

<a id="compartilhada-ceruleanmartclerktext"></a>
### Atendente — Cerulean Mart

[Fonte](../../../../data/items/marts.asm#L10).

Vende `POKE_BALL`, `POTION`, `ESCAPE_ROPE`, `REPEL`, `ANTIDOTE`, `BURN_HEAL`, `AWAKENING`, `PARLYZ_HEAL`.

<a id="compartilhada-cinnabarmartclerktext"></a>
### Atendente — Cinnabar Mart

[Fonte](../../../../data/items/marts.asm#L43).

Vende `ULTRA_BALL`, `GREAT_BALL`, `HYPER_POTION`, `MAX_REPEL`, `ESCAPE_ROPE`, `FULL_HEAL`, `REVIVE`.

<a id="compartilhada-fuchsiamartclerktext"></a>
### Atendente — Fuchsia Mart

[Fonte](../../../../data/items/marts.asm#L37).

Vende `ULTRA_BALL`, `GREAT_BALL`, `HYPER_POTION`, `REVIVE`, `FULL_HEAL`, `SUPER_REPEL`.

<a id="compartilhada-indigoplateaulobbyclerktext"></a>
### Indigo Plateau Lobby Clerk

[Fonte](../../../../data/items/marts.asm).

Vende `ULTRA_BALL`, `GREAT_BALL`, `FULL_RESTORE`, `MAX_POTION`, `FULL_HEAL`, `REVIVE`, `MAX_REPEL`.

<a id="compartilhada-lavendermartclerktext"></a>
### Atendente — Lavender Mart

[Fonte](../../../../data/items/marts.asm#L19).

Vende `GREAT_BALL`, `SUPER_POTION`, `REVIVE`, `ESCAPE_ROPE`, `SUPER_REPEL`, `ANTIDOTE`, `BURN_HEAL`, `ICE_HEAL`, `PARLYZ_HEAL`.

<a id="compartilhada-martsigntext"></a>
### Mart Sign

[Fonte](../../../../home/overworld_text.asm).

> All your item
> needs fulfilled!
> #MON MART

[Fonte](../../../../data/text/text_1.asm).

<a id="compartilhada-pewtermartclerktext"></a>
### Atendente — Pewter Mart

[Fonte](../../../../data/items/marts.asm#L7).

Vende `POKE_BALL`, `POTION`, `ESCAPE_ROPE`, `ANTIDOTE`, `BURN_HEAL`, `AWAKENING`, `PARLYZ_HEAL`.

<a id="compartilhada-pickupitemtext"></a>
### Pick Up Item

[Fonte](../../../../home/overworld_text.asm).

<a id="compartilhada-pokecentersigntext"></a>
### Poke Center Sign

[Fonte](../../../../home/overworld_text.asm).

> Heal Your #MON!
> #MON CENTER

[Fonte](../../../../data/text/text_1.asm).

<a id="compartilhada-saffronmartclerktext"></a>
### Atendente — Saffron Mart

[Fonte](../../../../data/items/marts.asm#L46).

Vende `GREAT_BALL`, `HYPER_POTION`, `MAX_REPEL`, `ESCAPE_ROPE`, `FULL_HEAL`, `REVIVE`.

<a id="compartilhada-vermilionmartclerktext"></a>
### Atendente — Vermilion Mart

[Fonte](../../../../data/items/marts.asm#L16).

Vende `POKE_BALL`, `SUPER_POTION`, `ICE_HEAL`, `AWAKENING`, `PARLYZ_HEAL`, `REPEL`.

<a id="compartilhada-viridianmartclerktext"></a>
### Atendente — Viridian Mart

[Fonte](../../../../data/items/marts.asm#L4).

Vende `POKE_BALL`, `POTION`, `ANTIDOTE`, `PARLYZ_HEAL`, `BURN_HEAL`.


Fonte de referência — checkout `kv-aliaga/pokemon-yellow`, revisão `b77d16471db9fa605b5bd5e50399e5e384af11b2`. Os identificadores de mapas remetem ao código local de Yellow.

## Serviços compartilhados

<a id="servico-centro-pokemon"></a>
### Centro Pokémon

A enfermeira oferece cura. A aceitação inicia a recuperação da equipe e dos Pokémon guardados. Em Pewter, com Pikachu dormindo no local, há uma resposta especial. [Fluxo](../../../../engine/events/pokecenter.asm).

- *“Welcome to our Pokémon CENTER! We heal your Pokémon back to perfect health!”* · [Texto](../../../../data/text/text_7.asm#L158)

- *“Shall we heal your Pokémon?”* · [Texto](../../../../data/text/text_7.asm#L167)

- *“OK. We'll need your Pokémon.”* · [Texto](../../../../data/text/text_7.asm#L172)

- *“Thank you! Your Pokémon are fighting fit!”* · [Texto](../../../../data/text/text_7.asm#L177)

- *“We hope to see you again!”* · [Texto](../../../../data/text/text_7.asm#L183)

- *“It looks very content asleep.”* · [Texto](../../../../data/text/text_7.asm#L188)

- *“CHANSEY: Chaaan sey!”* · [Texto](../../../../data/text/text_1.asm#L151)


<a id="servico-cable-club"></a>
### Cable Club

A recepcionista conduz a conexão entre dois jogadores e solicita a gravação antes de abrir o link. [Fluxo](../../../../engine/link/cable_club_npc.asm).

- *“This area is reserved for 2 friends who are linked by cable.”* · [Texto](../../../../data/text/text_7.asm#L193)

- *“Welcome to the Cable Club!”* · [Texto](../../../../data/text/text_7.asm#L200)

- *“Please apply here. Before opening the link, we have to save the game.”* · [Texto](../../../../data/text/text_7.asm#L205)

- *“Please wait.”* · [Texto](../../../../data/text/text_8.asm#L1)

- *“Please come again! inactivity. The link has been closed because of inactivity. Please contact your friend and come again!”* · [Texto](../../../../data/text/text_8.asm#L5)

- *“Please come again!”* · [Texto](../../../../data/text/text_8.asm#L25)

- *“We're making preparations. Please wait.”* · [Texto](../../../../data/text/text_8.asm#L29)


<a id="servico-trocas"></a>
### Trocas com NPCs

O Pokémon oferecido pelo jogador e o recebido dependem da troca de cada personagem. [Fluxo](../../../../engine/events/in_game_trades.asm).

- *“[texto variável] went to [texto variável] .”* · [Texto](../../../../data/text/text_2.asm#L29)

- *“For &lt;PLAYER&gt;'s [texto variável] ,”* · [Texto](../../../../data/text/text_2.asm#L37)

- *“[texto variável] sends [texto variável] .”* · [Texto](../../../../data/text/text_2.asm#L44)

- *“[texto variável] waves farewell as”* · [Texto](../../../../data/text/text_2.asm#L52)

- *“[texto variável] is transferred.”* · [Texto](../../../../data/text/text_2.asm#L58)

- *“Take good care of [texto variável] .”* · [Texto](../../../../data/text/text_2.asm#L64)

- *“[texto variável] will trade [texto variável]”* · [Texto](../../../../data/text/text_2.asm#L71)

- *“for &lt;PLAYER&gt;'s [texto variável] .”* · [Texto](../../../../data/text/text_2.asm#L79)


<a id="servico-maquina-bebidas"></a>
### Máquina de bebidas

O menu oferece Fresh Water por ¥200, Soda Pop por ¥300 e Lemonade por ¥350. [Fluxo](../../../../engine/events/vending_machine.asm).

- *“A vending machine! Here's the menu!”* · [Texto](../../../../text/CeladonMartRoof.asm#L126)

- *“Oops, not enough money!”* · [Texto](../../../../text/CeladonMartRoof.asm#L131)

- *“[texto variável] popped out!”* · [Texto](../../../../text/CeladonMartRoof.asm#L136)

- *“There's no more room for stuff!”* · [Texto](../../../../text/CeladonMartRoof.asm#L142)

- *“Not thirsty!”* · [Texto](../../../../text/CeladonMartRoof.asm#L147)


<a id="servico-premios"></a>
### Prêmios do Game Corner

Os vendedores oferecem prêmios mediante moedas. As listas e custos constam nos dados de prêmios. [Fluxo](../../../../data/events/prizes.asm).


<a id="servico-sara"></a>
### Removedora de HM

[Fluxo](../../../../engine/events/hm_remover.asm).

> Hello! I'm Sara,
> the HM remover.
>
> I'll remove an HM
> for ¥1000. OK?
>
> Which Pokémon?
>
> Which HM?
>
> That Pokémon knows
> no HM moves.
>
> You need ¥1000
> for this service.
>
> HM removed!
> That'll be ¥1000.
>
> Come back anytime!

<a id="servico-relembrar"></a>
### Relembrar movimentos

[Fluxo](../../../../engine/events/move_relearner.asm).

> Hello! I'm the
> MOVE RELEARNER.
>
> Recall a move
> for ¥1000?
>
> Which Pokémon?
>
> No forgotten moves
> at this level.
>
> An HM move can't
> be forgotten.
>
> You need ¥1000
> to recall a move.
>
> Can't teach that
> move right now.
>
> Move remembered!
> Paid ¥1000.
>
> Come back anytime!

### Listas de prêmios

| Prêmio | Moedas |
|---|---:|
| Abra | 230 |
| Vulpix | 1000 |
| Wigglytuff | 2680 |
| Scyther | 6500 |
| Pinsir | 6500 |
| Porygon | 9999 |
| TM Dragon Rage | 3300 |
| TM Substitute | 7700 |

[Dados de Yellow](../../../../data/events/prizes.asm).

## Worldbuilding — proposta de diálogos

**Identidade e tom** — Serviços recorrentes.
**Eventos de referência** — Yellow: serviços e textos reutilizados em mapas diferentes.
**Conhecimento local** — Cada atendente conhece seu serviço e o local onde trabalha.
**Continuidade** — Ao propor uma fala local, mantenha as instruções de troca, recuperação e compra. Use a página da cidade para identificar o NPC e a rotina.

**Diálogos** — Preserve as interações funcionais. Esta página reúne referências para propostas locais e não acrescenta falas ao jogador remoto.
