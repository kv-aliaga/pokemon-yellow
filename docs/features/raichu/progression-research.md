# Progressão de Kavhsao e Special Stone

As decisões posteriores sobre ciclos e equipes estão em [decisions.md](decisions.md).

## Evidências e limites

Pesquisa estática do checkout. A direção narrativa prevê a recompensa após a vitória sobre Kavhsao e a evolução opcional do inicial ([direção](../../project/story/direction.md), [Special Stone](../../project/story/postgame/special-stone.md)). O código atual ainda contém um gatilho de prova.

| Área | Evidência local | Alteração candidata |
| --- | --- | --- |
| Liga | [HallOfFame.asm](../../../scripts/HallOfFame.asm#L23) seta `BIT_UNUSED_BEAT_ELITE_4` em `wElite4Flags` depois da vitória completa e antes de salvar. | Consultar o bit antes de setá-lo. Se já estava ativo, registrar um novo evento permanente de rematch concluído. |
| Reinício da Liga | [IndigoPlateauLobby.asm](../../../scripts/IndigoPlateauLobby.asm#L5) e [HallOfFame.asm](../../../scripts/HallOfFame.asm#L38) limpam eventos de sala. | Manter o novo evento fora de `INDIGO_PLATEAU_EVENTS_START/END`. Não usar apenas `EVENT_BEAT_CHAMPION_RIVAL`, que é limpo. |
| Evento | [event_constants.asm](../../../constants/event_constants.asm#L793) reserva eventos da hack perto de $9E1–$9EE; `NUM_EVENTS` vale $A00. | Procurar bits livres, por exemplo $9E3, $9E4 e $9EC, para rematch concluído, vitória sobre Kavhsao e entrega da pedra. Conferir ocupação e manter IDs existentes. |
| Persistência | [wram.asm](../../../ram/wram.asm#L2479) define `wEventFlags` na área principal; [save.asm](../../../engine/menus/save.asm#L39) copia os dados principais e [sram.asm](../../../ram/sram.asm#L27) preserva o layout de SRAM. | Usar os bits livres do array existente evita ampliar os dados salvos. Preservar o tamanho e os offsets. Saves antigos com o bit de Liga ativo podem registrar rematch na próxima vitória. |
| Kavhsao | [SafariZoneCenterRestHouse.asm](../../../scripts/SafariZoneCenterRestHouse.asm#L16) usa `EVENT_BEAT_KAVHSAO_POC` e o reseta ao falar com o NPC. | Remover o reset, testar liberação antes de `TalkToTrainer` e usar uma flag definitiva no cabeçalho do treinador. Substituir o texto que convida a lutar novamente. |
| Resultado | [home/trainers.asm](../../../home/trainers.asm#L179) marca o evento do treinador quando a batalha não termina em `LOST_BATTLE`. O retorno de `EndTrainerBattle` não encerra automaticamente o script chamador. | No script de fim de batalha, verificar o resultado antes de exibir a recompensa. Reiniciar `wCurMapScript` conforme o fluxo do mapa. |
| Recompensa | [GiveItem](../../../home/give.asm#L1) retorna carry em sucesso. [Museum1F.asm](../../../scripts/Museum1F.asm#L35) separa vitória e entrega e permite nova tentativa. | Depois da vitória, oferecer `SPECIAL_STONE` uma vez. Marcar entrega só após `GiveItem` retornar carry. Se a bolsa estiver cheia, permitir receber na próxima conversa sem refazer a luta. |

## Fluxo proposto

1. Na primeira entrada válida no Hall da Fama, o bit de vitória anterior está desligado. O código atual o liga.
2. Na próxima vitória completa, o bit já está ligado. Setar o evento permanente de rematch antes de `SaveGameData`.
3. Na conversa com Kavhsao, verificar primeiro o evento de vitória. Se a pedra ainda não foi entregue, tentar entregar. Se já foi entregue, exibir diálogo posterior.
4. Sem vitória anterior, verificar o evento de rematch. Se ausente, exibir diálogo de espera. Se presente, iniciar a batalha pelo cabeçalho do treinador existente.
5. Após vitória, exibir a explicação da pedra e tentar entregá-la. Em derrota, deixar a batalha disponível. Se a bolsa estiver cheia, preservar a entrega pendente.

O bit de rematch proposto registra uma segunda vitória completa desde o início do save. Ele não conta ciclos posteriores. A distinção das equipes de rematch da Elite exige seleção de equipe própria se ainda não estiver implementada. Os scripts atuais de [Champion](../../../scripts/ChampionsRoom.asm#L69) e as [equipes](../../../data/trainers/parties.asm#L706) devem ser avaliados em conjunto. A direção narrativa menciona rematches de ginásio, mas a solicitação atual explicita o rematch da Liga como condição de Kavhsao. A exigência de vencer todos os líderes novamente precisa de decisão própria.

## Texto e apresentação

Os textos do NPC estão em [text/SafariZoneCenterRestHouse.asm](../../../text/SafariZoneCenterRestHouse.asm) e no script do mapa. A descrição narrativa da pedra pode usar esses textos e a rotina de recebimento existente de outros itens como referência. A confirmação da evolução deve ocorrer no fluxo de uso da pedra para o inicial. A aceitação do item precisa ocorrer após a confirmação e evolução efetiva.

## Verificação futura

O mapa de código acima é evidência de inspeção. Não houve montagem de ROM nem observação em jogo. Verificar em saves separados a primeira Liga, a segunda Liga, a conversa antes da liberação, derrota contra Kavhsao, bolsa cheia, entrega posterior, conversa após entrega e persistência após salvar e carregar.
