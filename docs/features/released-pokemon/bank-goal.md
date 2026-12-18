# Goal — banco ROM de Pokémon liberados e limite de 100

## Objetivo

Implemente em duas etapas a migração da funcionalidade do card 21 para um banco ROM dedicado e a capacidade de 100 Pokémon liberados simultaneamente. Preserve o comportamento atual do jogo e a compatibilidade dos saves existentes. A soltura continua disponível exclusivamente pelo PC. O novo banco ROM contém código e tabelas constantes da funcionalidade. Os registros individuais mutáveis ficam em SRAM.

## Referências

Leia AGENTS.md, docs/engineering/glossary.md, docs/features/released-pokemon/bank-research.md, docs/features/released-pokemon/bank-migration-map.md e docs/features/released-pokemon/verification-initial.md. Examine a implementação atual, os testes em tools/test_released_pokemon.py, layout.link, ram/sram.asm, ram/wram.asm e engine/menus/save.asm. Confirme as evidências no checkout antes de escolher o layout. Os endereços dos mapas de build anteriores são referências sujeitas ao próximo link.

## Execução

### 1. Estabelecer a base

1. Execute `git status --short` antes de editar. Preserve todas as alterações existentes e os saves do usuário. Registre a revisão e a situação dos artefatos de build.
2. Rastreie soltura, encontro, captura, gravação, carregamento, novo jogo e limpeza de SRAM. Identifique entradas alternativas de save e chamadas que mudam bancos. Registre os contratos de registradores, flags e temporários nas fronteiras bancadas.
3. Consulte docs/engineering/install.md e Makefile. Antes de qualquer build, selecione um `pokeyellow.sav` estável para o cenário e preserve seu hash. Se não houver save adequado, interrompa a compilação e registre o impedimento conforme AGENTS.md.

### 2. Separar a funcionalidade em ROM

1. Escolha e fixe um banco ROM dedicado para a seção de Pokémon liberados usando layout.link. Inspecione a ocupação atual e as referências. Priorize espaço existente quando disponível. Se um banco físico adicional for necessário, valide o tamanho de ROM resultante, o cabeçalho e o suporte do controlador. Registre a escolha.
2. Mova código e tabelas constantes pertinentes para a seção. Mantenha os pontos de integração nos módulos responsáveis e use chamadas bancadas conforme a convenção local. Revise leituras de tabelas externas, ponteiros, mensagens, flags e registradores.
3. Verifique a paridade da funcionalidade com três registros antes de ampliar a capacidade. Inspecione o mapa e símbolos dos dois targets. Confirme os caminhos de sucesso e falha nos testes de rotina.

### 3. Ampliar para 100 registros

1. Defina 100 slots de rota, espécie, nível e apelido. Calcule o tamanho com constantes do projeto. Preserve os offsets de sGameData, checksum principal, boxes e Hall da Fama. Reserve espaço explicitamente no layout e inclua ASSERTs de limites.
2. Avalie o snapshot no prefixo reservado do banco SRAM 1 e a cópia de trabalho no sufixo. Confirme usos e limites reais antes de adotá-los. Use scratch pequeno em WRAM e acesso à SRAM por banco. Se a auditoria invalidar essa disposição, escolha uma alternativa fundamentada que preserve os saves e documente a decisão. Mantenha a configuração de 32 KiB de SRAM se a disposição validada comportar as duas cópias.
3. Implemente uma cópia de trabalho para a sessão e um snapshot associado ao save. Solturas e capturas alteram a cópia de trabalho. O salvamento efetivo confirma o snapshot e o carregamento restaura a cópia validada. Reiniciar sem salvar recupera a equipe e os registros do mesmo save. Rastreie todas as entradas reais de salvamento antes de escolher o ponto de integração.
4. Dê ao formato assinatura, versão e verificação de integridade. Preserve o checksum principal. Ao carregar saves anteriores ao card, inicialize vazio. Ao carregar saves legados do card 21, migre até três registros válidos da região antiga após validar o save principal. Diferencie a ausência de extensão de uma extensão inválida para evitar ressuscitar registros. Defina recuperação segura e documentada para corrupção e gravação interrompida. Preserve o save principal válido e descreva os limites de recuperação.
5. Centralize acesso à SRAM com seleção explícita e encerramento coerente. Audite chamadas aninhadas, interrupções, rotinas de sprites, Hall da Fama e troca de box. Preserve flags e registradores conforme os contratos dos chamadores.
6. Substitua limpezas limitadas a 8 bits e o sorteio restrito a quatro ordinais. Selecione uniformemente entre todos os registros da rota, inclusive o último slot. Meça o custo das varreduras com 100 registros e evite trabalho integral em cada passo. Reutilize slots livres sem alterar outros indivíduos.
7. Ao lotar, informe o jogador e mantenha o Pokémon no box. Registre antes de removê-lo. Consuma somente o registro correspondente após armazenamento bem-sucedido da captura. Preserve apelidos, regras de evolução, nível, chance de encontro e penalidade de captura existentes.

## Verificação

- Atualize os testes de rotina para 0, 1, 99, 100 e 101 tentativas, slots reutilizados, indivíduos iguais com apelidos diferentes, rotas distintas e 100 registros na mesma rota. Demonstre que o sorteio alcança os últimos slots e respeita a distribuição.
- Teste saves anteriores ao card, legados com três registros e novos com 100. Cubra novo jogo, salvar/carregar repetidamente, reiniciar sem salvar após soltura e captura, extensão inválida, mudança de save e interrupção de cópia quando simulável. Verifique equipe, boxes, Hall da Fama e sprites.
- Cubra cancelamento, local sem rota, Pikachu protegido, captura na equipe e no box, falha, fuga, derrota, Transform, Repel, caminhada, Surf, pesca, eventos roteirizados e Master Ball. Confira níveis, evolução por nível e troca, pedras e taxa mínima.
- Execute os testes de rotina disponíveis e os novos testes pertinentes. Siga AGENTS.md para compilar `make -j4 yellow yellow_debug` na raiz com save estável preservado. Confira mapas, símbolos, cabeçalhos, espaço e hashes dos saves.
- Para verificação visual ou de gameplay, siga a exigência de computer-use com Emulicious de AGENTS.md. Se indisponível, registre a limitação e forneça passos reproduzíveis. Deixe SameBoy para o usuário.

## Conclusão

Entregue o código, os testes e a documentação atualizados. Demonstre a seção ROM dedicada e a capacidade de 100 registros, com migração e persistência verificadas nos testes executados. Revise o diff preservando mudanças anteriores. Relate separadamente inspeção, testes de rotina, resultados de cada build e gameplay observado. Liste qualquer verificação pendente e seus passos reproduzíveis.
