# Decisões de implementação — Special Stone e Raichu

## Progressão

- Usar as equipes canônicas de [teams](../../project/story/teams/README.md), incluindo os rematches de líderes e Elite. Preservar Ho-Oh no quarto slot de [Kavhsao](../../project/story/teams/kavhsao.md).
- Registrar a primeira vitória na Liga e a vitória em cada rematch de ginásio por eventos persistentes. Blue assume Viridian após a primeira Liga. Cada líder fica indisponível após sua vitória até uma nova conclusão da Liga.
- Manter um registro de quais dos oito rematches foram vencidos no ciclo. Ao concluir a Liga, consultar esse registro antes de reiniciá-lo. Se os oito estiverem registrados e a primeira Liga já tiver sido vencida, ativar permanentemente a liberação de Kavhsao. A Elite usa a equipe de rematch após a primeira conclusão da Liga, mesmo sem os oito líderes. Isso preserva a liberação individual por ciclo descrita na direção.
- Reservar bits livres em `event_constants.asm` sem deslocar IDs ou o layout de saves. Usar eventos distintos para liberação, vitória sobre Kavhsao e entrega da pedra. Em bolsa cheia, permitir receber depois sem repetir a batalha.
- Substituir o POC pela interação do lado de fora da porta da Liga em Indigo Plateau, conforme a orientação posterior do usuário. O objeto fica em (8, 6), à esquerda da porta, com aproximação por (8, 7). Os dois pilares diante da porta foram removidos. Reutilizar o treinador e os golpes existentes. Exibir a explicação da pedra antes da entrega.

## Evolução

- Implementar a Special Stone como item consumível fora de batalha. Validar o inicial Pikachu, exibir a reação e pedir confirmação. Recusa, alvo inválido ou cancelamento preservam a pedra. Em sucesso, usar o motor de evolução existente e consumir uma unidade.
- Manter Thunder Stone e evoluções comuns com o comportamento atual. A Special Stone só aceita o inicial. Raichu conserva o indivíduo, nome e dados pelo fluxo normal de evolução.

## Identidade do inicial

- Escolha aprovada — marcador persistente por indivíduo. Implementar um registro externo de localização do inicial, com estado ausente, equipe, caixa ou creche e índice correspondente. Inicializar ao receber o inicial. A identidade acompanha o registro durante movimentações, evolução e reordenação.
- Auditar `_MoveMon`, `_RemovePokemon`, trocas de posição na equipe, depósito e retirada, troca de caixa ativa, creche e rotinas de link. Atualizar índices dos demais registros quando houver compactação. Em troca para outro jogo ou soltura, limpar o marcador. Um Pokémon recebido por troca não herda a identidade local.
- Reservar espaço versionado e validado para o registro em SRAM, com cópia em WRAM e gravação junto ao save. Auditar offsets, checksum, bancos e migração de saves antigos antes de escolher bytes. Para saves antigos sem marcador, recuperar apenas quando houver um único candidato compatível com espécie e OT. Em caso ambíguo, deixar sem marca até existir uma recuperação explícita segura.
- Usar o marcador para os caminhos especiais do inicial, com verificação de espécie esperada como proteção de integridade. Não alterar DVs, OT ou catch rate para identificar o indivíduo. Testar outros Pikachu e Raichu do mesmo OT, movimentações, save/load e evolução.

## Gráficos

- Usar [mapping](pikachu-raichu-mapping.json) e os PNGs existentes em `gfx/raichu/` como base. Para cada recurso, registrar dimensões, tiles, índices de cor, header e tilemap esperado. Comparar com o original Yellow e conferir o candidato EvoYellow na revisão registrada.
- `raichu_blink_2.png` tem 40 × 16 e o original 40 × 8. Inspecionar as duas faixas e a composição para determinar a região correta. Recortar somente após confirmar a faixa; se ambas forem necessárias, reconstruir o fragmento conforme o tilemap. Preservar a imagem de origem em área de referência quando houver alteração.
- Normalizar os índices para a paleta de quatro cores sem interpolação. Converter com rgbgfx, validar tamanho e ordem dos tiles contra os headers e renderizar as sequências com os tilemaps existentes. Revisar lado a lado os 61 recursos, incluindo os quatro reaproveitados do Pikachu. Adaptar tilemaps específicos quando a anatomia exigir.
- Selecionar gráficos e paleta por identidade do inicial, mantendo os índices de animação existentes quando compatíveis. Carregar o overworld de Raichu com banco e tamanho explícitos. Revisar caminhada, direção, Surf, sono, status, reações de mapa e entrada em batalha.

## Verificação e limites

Seguir [a pesquisa técnica](implementation-research.md) e [a pesquisa de progressão](progression-research.md). Testar primeira Liga, rematches parciais e completos, reinício de ciclo, derrota, bolsa cheia, confirmação e cancelamento, save/load e identidade com outros indivíduos. Validar os gráficos no compositor e em jogo. Builds seguem as regras de saves de AGENTS.md.

Este documento registra decisões de projeto. A representação física do marcador e os recortes gráficos dependem da auditoria e da validação descritas acima.

## Resultado da implementação

O registro físico usa seis bytes adicionais em SRAM com assinatura, versão e checksum. O marcador ausente em saves antigos só é recuperado quando a busca encontra um candidato único. Os gráficos de reação reutilizam os tilemaps existentes, com o fragmento de blink recortado e Surf com recurso próprio. A verificação e seus limites estão em [implementation.md](implementation.md).

A forma Armored Mewtwo de Giovanni usa um índice próprio e os atributos documentados. O sprite traseiro reaproveita Mewtwo. A cena de ruptura permanece para a funcionalidade narrativa de Mewtwo. Os itens de IA por encontro continuam com a política existente, pois os valores específicos ainda constam como propostas nos documentos de equipes.
