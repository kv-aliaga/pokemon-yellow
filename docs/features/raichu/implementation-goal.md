# Goal — Implementar Special Stone e Raichu

Implemente a progressão pós-jogo de Kavhsao, a Special Stone e a evolução opcional do Pikachu inicial em Raichu. Entregue o fluxo jogável completo, incluindo rematches, recompensa, identidade persistente, seguidor e reações.

## Contexto obrigatório

Leia `AGENTS.md` e execute `git status --short` antes de editar. Preserve alterações existentes do usuário. Use [decisions.md](decisions.md) para as decisões aprovadas, [implementation-research.md](implementation-research.md) para os pontos de integração e [progression-research.md](progression-research.md) ao alterar eventos ou recompensas.

Ao implementar batalhas, consulte as equipes em [teams](../../project/story/teams/README.md) e a [direção](../../project/story/direction.md). Ao integrar gráficos, consulte [o mapping](pikachu-raichu-mapping.json) e os PNGs em `gfx/raichu/`. Consulte [a narrativa da pedra](../../project/story/postgame/special-stone.md) ao escrever os textos.

## Execução

### 1. Progressão e equipes

Implemente a seleção das equipes documentadas de primeira passagem e rematch. Registre a primeira conclusão da Liga e a vitória individual em cada rematch de ginásio. Após nova conclusão da Liga, libere os líderes para outro ciclo. Blue assume Viridian após a primeira Liga.

Ao concluir a Liga com os oito rematches registrados no ciclo, ative a liberação permanente de Kavhsao antes de reiniciar os indicadores do ciclo. A Elite usa as equipes de rematch após a primeira conclusão da Liga. Preserve a disponibilidade individual dos líderes e o estado de liberação após salvar e carregar.

**Concluído quando** a primeira Liga, um ciclo parcial e um ciclo completo produzem os estados esperados, e as equipes selecionadas correspondem aos arquivos canônicos.

### 2. Kavhsao e recompensa

Substitua o POC pela interação no lobby indicada nas decisões. Verifique coordenadas, colisões, warps e objetos no mapa. Reutilize a equipe existente com Ho-Oh no quarto slot. Exiba a explicação da Special Stone após a vitória.

Registre vitória e entrega separadamente. Em derrota, mantenha a batalha disponível. Com bolsa cheia, permita receber a pedra na próxima conversa. Após a entrega, exiba diálogo posterior sem duplicar a recompensa.

**Concluído quando** cada estado de conversa e resultado tem um caminho verificável, inclusive bolsa cheia e persistência após save/load.

### 3. Identidade persistente

Implemente o registro externo aprovado para localizar o inicial na equipe, caixa ou creche. Inicialize-o na obtenção do inicial e mantenha-o nas movimentações, reordenações, compactações, troca de caixa e evolução. Limpe-o ao soltar ou enviar o inicial por link. Pokémon recebidos por link não herdam a marca.

Audite o layout de SRAM, os checksums e as rotinas de save/load antes de reservar espaço. Preserve saves existentes com versionamento e migração. Para saves antigos, recupere a marca somente se houver um candidato inequívoco por espécie e OT. Em caso ambíguo, preserve os dados sem atribuir identidade incorreta. Registre a limitação encontrada.

Adapte as verificações especiais do inicial para usar o registro e validar a espécie. Preserve DVs, OT e dados do Pokémon.

**Concluído quando** outro Pikachu ou Raichu do mesmo OT não recebe a identidade, e todas as operações auditadas mantêm o registro consistente.

### 4. Special Stone e evolução

Registre o item nas tabelas e no fluxo de uso fora de batalha. Aceite apenas o Pikachu inicial. Mostre sua reação e a confirmação de uso. Em recusa, alvo inválido ou cancelamento, preserve a pedra. Em evolução concluída, consuma uma unidade pelo fluxo existente de evolução, incluindo stats, golpes e Pokédex.

**Concluído quando** os caminhos de sucesso, recusa, cancelamento e alvo inválido têm consumo correto e Thunder Stone mantém seu comportamento atual.

### 5. Overworld e reações

Valide os recursos do mapping contra dimensões, paletas, tiles, headers e tilemaps do compositor. Investigue `raichu_blink_2.png` e reconstrua o fragmento conforme a composição comprovada. Revise os 61 recursos lado a lado. Adapte tilemaps quando a anatomia exigir e preserve a origem dos gráficos.

Integre o overworld de Raichu com banco e tamanho explícitos. Selecione gráficos e paleta de reações pela identidade do inicial. Audite caminhada nas quatro direções, Surf, sono, status, reações específicas de mapa e entrada em batalha. Preserve os caminhos dos demais Pokémon.

**Concluído quando** todas as reações existentes têm recurso e composição válidos, e o inicial evoluído usa o seguidor e as reações de Raichu.

### 6. Verificação e entrega

Siga as regras de saves e builds de `AGENTS.md`. Consulte `docs/engineering/install.md` e `Makefile`. Selecione um save estável do cenário antes de compilar. Execute os alvos `make yellow` e `make yellow_debug` quando houver save e toolchain válidos. Preserve os artefatos conforme as regras do repositório.

Verifique os cenários dos critérios anteriores, incluindo identidade após depósito e retirada, save/load, outro Raichu do mesmo OT e evolução com confirmação. Para verificações de GUI em Emulicious, siga as instruções de computer-use em `AGENTS.md`. Deixe SameBoy para o humano e registre passos reproduzíveis para verificações não executadas.

**Concluído quando** cada requisito tem evidência de código e verificação correspondente. No relatório final, separe inspeção estática, builds concluídos e comportamento observado em jogo. Informe limitações concretas e passos de reprodução para o que permanecer sem teste.

## Decisões durante a execução

Resolva escolhas técnicas pela evidência do código e pelas decisões aprovadas. Registre escolhas e limitações em `decisions.md`. Se uma exigência depender de evidência externa inacessível, registre a tentativa e mantenha o critério pendente conforme `AGENTS.md`. Preserve o escopo e as alterações do usuário.
