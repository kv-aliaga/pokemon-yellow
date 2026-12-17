# Card 41 — The Missing Signal

Base local: pret/pokeyellow, revisão dde02110c1fe984f7186d94c1c18e64d4eb5eea9.
O [card](https://trello.com/c/W0TnfGr1/41-task-add-a-safe-capturable-missingno-easter-egg) retornou erro de acesso no navegador e HTTP 401 na API pública. Os critérios registrados em [missingno-research.md](missingno-research.md) e o objetivo fornecido orientaram a implementação. A versão atual do card permanece sem confirmação.

## Missão e localização

O Gambler de Cinnabar apresenta o rumor. O diário existente no porão da Mansion permanece sobre a mesa em (16,20). Ao pisar em (16,22), no piso logo abaixo da mesa, o jogador lê o texto sobre Mewtwo e a página solta automaticamente. A leitura ativa EVENT_READ_MISSINGNO_PAGE ($9EB). A captura concluída ativa EVENT_CAUGHT_MISSINGNO ($9EC). Depois disso o Gambler reconhece o fim do fenômeno.

A faixa indicada na imagem fica na conexão leste de Cinnabar com Route 20. A interação está em **Route 20 (0,6)**, com o jogador em **(1,6)**, surfando e voltado para oeste. Pressione A. A partir de Cinnabar, entre na água a leste e ajuste a posição para o primeiro bloco da rota. A coordenada exata pode ser conferida com uma ferramenta de mapas ou depurador.

A renderização de CinnabarIsland e Route20 foi feita com tools/render_map.py. A conexão usa deslocamento 0. O bloco (0,3) de Route20 é $65 (101), do blockset overworld.bst. Sua primeira metade contém os tiles $32,$14,$32,$14. A célula (1,6) ocupa a metade direita do mesmo bloco e contém apenas $14. O motor usa $14 para água e as colisões de pares não incluem OVERWORLD. A interação usa um evento de fundo e não altera encontros comuns, warps ou NPCs. A imagem renderizada e os dados de colisão sustentam a posição proposta. A passagem e a interação ainda precisam de confirmação em jogo.

## Espécie

O ID interno $20 recebe cabeçalho próprio, com atributos 55/65/45/75/70, tipo Psychic, captura 120, experiência 100 e crescimento Medium Fast. A entrada local #153 usa flags de evento para visto e captura, preservando o tamanho dos campos de Pokédex nos saves existentes. O ID interno continua $20. O ícone genérico e a paleta de Mew são usados na interface. O grito usa uma sequência original em dois canais de onda quadrada e um canal de ruído, com cortes de volume e saltos de frequência. A reprodução pela Pokédex e em batalha passa por GetCryData. O ID de efeito não utilizado SFX_59 encaminha para a sequência dedicada nos quatro bancos de áudio. Os demais IDs e a ordem da dex permanecem iguais.

Os sprites preparados são convertidos por RGBGFX e pkmncompress. O linker colocou a seção MissingNo Pics no banco $01, com frente $7B86 e costas $7C73 na ROM normal. A frente tem dimensão $77 e as costas 32×32. O aprendizado por nível usa a tabela existente, sem evolução. As TMs permitidas são Psychic e Mimic.

## Verificação

- Save raiz: 32 KiB, checksum principal válido, equipe com seis membros. SHA-256 58bcfb12bb1ed99399747afe4a242975e53112bdabd02369506edd8f6fea912e, preservado.
- `make yellow`: montagem, link e rgbfix concluídos. ROM pokeyellow.gbc.
- `make yellow_debug`: montagem, link e rgbfix concluídos após ajuste de espaço em ROM0. ROM pokeyellow_debug.gbc.
- `git diff --check` sem erros. Revisão estática de tabelas, ponteiros, flags e caminho de captura. Nenhum teste de gameplay foi observado.

### Teste em jogo

1. Converse com o Gambler, entre na Mansion e pise em (16,22), abaixo da mesa do diário no porão. Confira os textos originais e a página solta.
2. Antes da leitura, tente A na água da costa. Depois da leitura, use Surf, vá a Route 20 (1,6), vire para oeste e pressione A.
3. Confira o nível 30, os sprites frontal e traseiro, os golpes Confusion, Screech, Psybeam e Mimic. Fuja ou derrote o oponente e repita a interação.
4. Capture com espaço na equipe. Confira nome, status, troca de posição, depósito e retirada no PC. Salve, recarregue e confirme que a interação não inicia outra batalha.
5. Em outro save anterior à captura, teste equipe cheia com espaço no box, falha de captura, falta de bolas, equipe e box cheios e derrota. Confira que a missão continua disponível quando não houver captura.
6. Confira nome do treinador, inventário, Pokédex e encontros comuns antes e depois. Verifique também Transform/Ditto e aprendizado por nível.

## Entrada da Pokédex

MissingNo. aparece como #153 após ser visto. A descrição da categoria STATIC está disponível após a captura. A ordem dos 151 originais e o layout do save permanecem intactos. Os builds normal e debug concluíram. A reprodução do grito e a navegação da entrada ainda precisam de teste em jogo.

## Correção do grito

A rotina de áudio consultava novamente o cabeçalho padrão de SFX_59 ao iniciar os canais, descartando o cabeçalho personalizado. Os quatro motores agora selecionam o cabeçalho personalizado também nessa etapa. A sequência foi alongada e usa dois canais de onda quadrada e um de ruído. A seleção da opção CRY na Pokédex chama GetCryData e PlaySound. Os alvos `pokeyellow.gbc` e `pokeyellow_debug.gbc` concluíram montagem, link e rgbfix. O áudio ainda precisa ser ouvido em jogo.
