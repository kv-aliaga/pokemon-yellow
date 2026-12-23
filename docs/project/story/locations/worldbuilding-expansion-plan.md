# Plano de ampliação dos diálogos de Kanto

## Estado da expansão

As 236 propostas adicionais foram documentadas. A seleção alcança 331
objetos de NPC com propostas. As cotas abaixo refletem a distribuição
executada. As propostas continuam na documentação.

## Meta

Planejar pelo menos 40% dos 729 NPCs humanos catalogados com falas alteradas.
O alvo de trabalho é **331 interações (45,4%)**, incluindo as 95 já propostas.
Foram acrescentadas **236** propostas nesta expansão. O mínimo matemático é 292, portanto há uma margem de 39.

A unidade é o objeto de NPC por mapa, incluindo treinadores e funcionários.
A contagem exclui Pokémon, objetos, placas e serviços sem NPC humano. Um
personagem em dois objetos de cena pode contar duas vezes. Variantes de uma
mesma interação contam uma vez. A conversa proposta com Mewtwo fica fora da
métrica. As propostas atuais são documentação, e a ROM permanece intacta.

## Direção

Cada local recebe assuntos próprios e uma ligação com outras áreas. Para
cada fala nova, escolha uma observação concreta, uma dúvida, uma consequência
ou uma interpretação. Alterne pistas da trama com vida local, pesquisa,
cuidados, exploração e humor. Distribua informações por moradores, viajantes,
cientistas e agentes conforme o acesso de cada um aos fatos.

## Individualidade dos diálogos

A meta editorial é que cada NPC selecionado tenha uma contribuição própria.
Uma cidade pode compartilhar um tema, enquanto cada pessoa conhece uma parte
diferente dele. A individualidade aparece no assunto, na observação e na voz,
com poucas palavras e sem exigir uma biografia.

Para cada interação selecionada, registrar junto da proposta

- Identificador do mapa e objeto, rotina e momento da fala.
- Assunto específico e informação nova que o jogador recebe.
- Fonte do conhecimento, grau de certeza e atitude diante do assunto.
- Traço de voz observável, como vocabulário técnico, humor seco ou hesitação.
- NPCs próximos que abordam o mesmo assunto e a diferença entre as falas.

A revisão das falas já escritas está em [dialogue-review/report.md](dialogue-review/report.md).
Execute `python3 docs/project/story/locations/dialogue-review/check.py --report`
após editar propostas. Atualize a revisão editorial de cada fala alterada.

### Revisão de repetição

1. Comparar as falas de todos os NPCs da mesma área, incluindo interiores.
   Marcar paráfrases que entregam a mesma informação com a mesma atitude.
2. Comparar áreas conectadas e revisitas. Uma retomada deve acrescentar
   evidência, consequência, dúvida relevante ou interpretação diferente.
3. Reescrever ou retirar falas redundantes. Trocar palavras mantendo a mesma
   mensagem exige nova revisão. Realocar a cota quando faltar assunto.
4. Ler as falas sem os nomes. Conferir se os assuntos e perspectivas permitem
   distinguir os interlocutores. Ajustar as falas intercambiáveis.
5. Conferir também as 95 propostas anteriores. A aprovação exige que cada
   fala selecionada tenha uma contribuição identificável e que cada
   repetição intencional tenha uma função registrada.

### Exemplo de diferenciação em Pewter

Os rascunhos mostram possibilidades de voz. A associação aos objetos e às
rotinas existentes será conferida na seleção.

| Interlocutor | Contribuição | Fala |
|---|---|---|
| Pesquisador | Procedência do acervo | “Sem o número da etiqueta, aquela pedra perde o lugar onde foi encontrada.” |
| Viajante | Condições da expedição | “A mochila voltou mais pesada. Minhas botas voltaram sem sola.” |
| Treinador | Método de Brock | “Brock esperou meu Pokémon se cansar. Eu já teria mandado atacar de novo.” |
| Morador | Efeito do museu na cidade | “Em dia de exposição nova, a fila chega até a esquina.” |
| Explorador | Dúvida sobre a coleta | “Na montanha deixei uma pedra para trás. Só depois percebi a marca na superfície.” |
| Visitante | Reação pessoal | “Eu queria ver um Pokémon antigo. Acabei lendo todas as etiquetas.” |

A mesma revisão vale para cidades com forte presença da Rocket. Em Celadon,
um cliente pode falar de prêmios, um entregador do horário das encomendas e
um agente dos relatórios. Reservar o vínculo financeiro com a pesquisa para
quem tem acesso aos registros. Os demais podem ter assuntos próprios.

## Ordem de trabalho

1. **Pallet, Viridian, Pewter e Mt. Moon.** Introduzir confiança e pesquisa.
   Distribuir indícios da retirada de fósseis entre museu, estrada e caverna.
2. **Cerulean, Vermilion e Lavender.** Ligar os roubos à transformação,
   à carga do navio e às consequências para Cubone. Preservar a revelação
   do recrutador na Nugget Bridge.
3. **Celadon e Saffron.** Revelar o financiamento e a ocupação em camadas.
   Reservar os detalhes do Silph Sync a quem conhece o aparelho.
4. **Fuchsia, Cinnabar e Route 20.** Explorar cuidado e limites da captura,
   registros dos experimentos e anomalias. Respeitar os estados da Mansion.
5. **Viridian e Indigo.** Retomar pistas após a revelação de Giovanni e
   mostrar a mudança de Blue. Revisar também rotas, interiores e pós-jogo.

A ordem organiza a escrita. A exibição segue os eventos e permite visitas
fora dessa sequência. Para cada fala condicionada, registrar a versão
anterior, o gatilho e a versão posterior. Se faltar uma flag, registrar a
dependência para a implementação futura.

## História a distribuir

| Arco | Revelação e consequência | Assuntos locais complementares |
|---|---|---|
| Confiança | Pallet apresenta cuidado voluntário. Lavender mostra o que significa perder um parceiro. Indigo retoma as escolhas da jornada. | Hábitos de alimentação, caminhos seguros e lembranças de viagens. |
| Fósseis | Pewter explica a procedência. Mt. Moon mostra a retirada. A ponte revela a descoberta de Mew. | Etiquetas do museu, técnicas de observação e dúvidas dos exploradores. |
| Rocket | Vermilion mostra os efeitos do assalto. Celadon expõe os pagamentos. Saffron revela o uso do controle. | Atrasos de viagem, comércio e rotinas interrompidas. |
| Experimentos | Bill levanta a questão da identidade. Cinnabar registra os testes. Viridian expõe a tentativa de Giovanni de controlar Mewtwo. | Notas técnicas acessíveis, culpa de Blaine e testemunhos parciais. |
| Autonomia | Mewtwo escolhe seu caminho. O pós-jogo mostra como Blue assume responsabilidades. | Treinadores discutem descanso, limites e motivos para competir. |

A Rocket mantém segredo sobre os resultados. Um cliente pode notar pagamentos
e um cientista pode reconhecer um registro. Reserve a confirmação de Mew e
Mewtwo para as cenas previstas na história.

## Metas por arquivo

As metas incluem propostas existentes. Aplicam aproximadamente 42% por
arquivo com NPCs catalogados, arredondando para cima. Os locais sem NPC
humano mantêm as interações funcionais e recebem pistas pelas áreas vizinhas.
As cotas foram redistribuídas quando faltaram interlocutores comuns elegíveis, preservando cenas especiais e serviços.

| Local | NPCs | Base inicial | Total documentado | Acrescentadas | Assuntos |
|---|---:|---:|---:|---:|---|
| [celadon-city](celadon-city.md) | 64 | 2 | 31 | 29 | Comércio, receitas do Game Corner, entregas suspeitas e repercussão da operação. |
| [celadon-mansion](celadon-mansion.md) | 6 | 2 | 3 | 1 | Notícias de compras, reputação de Oak e pistas opcionais da missão pós-Liga. |
| [cerulean-city](cerulean-city.md) | 28 | 2 | 12 | 10 | Casa vandalizada, arquivos roubados, transformação de Bill e desafio de Misty. |
| [cinnabar-island](cinnabar-island.md) | 26 | 2 | 11 | 9 | Restauração de fósseis, responsabilidade de Blaine e relatos dos três estados da Mansion. |
| [fuchsia-city](fuchsia-city.md) | 27 | 2 | 12 | 10 | Regras da reserva, cuidados com Pokémon raros, pertences do diretor e Koga. |
| [indigo-plateau](indigo-plateau.md) | 12 | 2 | 2 | 0 | Preparação, limites pessoais, reconhecimento de Blue e desafios após a Liga. |
| [lavender-town](lavender-town.md) | 16 | 2 | 7 | 5 | Memórias dos parceiros, visitas à torre e histórias sobre Cubone. |
| [mt-moon](mt-moon.md) | 13 | 2 | 6 | 4 | Marcas de escavação, disputa pelo fóssil e limites da pesquisa. |
| [pallet-town](pallet-town.md) | 12 | 2 | 5 | 3 | Confiança, primeiros cuidados, pesquisa de Oak e expectativa da partida. |
| [pewter-city](pewter-city.md) | 30 | 2 | 13 | 11 | Museu, procedência dos fósseis, critérios de Brock e memória das expedições. |
| [pokemon-mansion](pokemon-mansion.md) | 6 | 2 | 3 | 1 | Registros dos testes, diferença entre Ditto e Mewtwo, falha energética e chave. |
| [pokemon-tower](pokemon-tower.md) | 24 | 2 | 11 | 9 | Rituais de visita, sinais do espírito, proteção de Cubone e consequências da cena. |
| [rock-tunnel](rock-tunnel.md) | 19 | 2 | 8 | 6 | Orientação no escuro, preparação e chegada a Lavender. |
| [rocket-hideout](rocket-hideout.md) | 12 | 2 | 6 | 4 | Recebimentos, despesas, relatórios incompletos e fuga de Mew. |
| [routes/route-01](routes/route-01.md) | 2 | 2 | 2 | 0 | Confiança na caminhada, degraus e ritmo do parceiro. |
| [routes/route-02](routes/route-02.md) | 5 | 2 | 3 | 1 | Sinais da floresta e passagem dos Diglett. |
| [routes/route-03](routes/route-03.md) | 9 | 2 | 4 | 2 | Preparação para Mt. Moon e observação de fósseis. |
| [routes/route-04](routes/route-04.md) | 7 | 2 | 3 | 1 | Marcas da escavação e relatos da saída da montanha. |
| [routes/route-05](routes/route-05.md) | 2 | 1 | 1 | 0 | Guarda, bloqueio e desvio subterrâneo. |
| [routes/route-06](routes/route-06.md) | 7 | 2 | 3 | 1 | Viajantes desviados de Saffron e notícias do porto. |
| [routes/route-07](routes/route-07.md) | 1 | 1 | 1 | 0 | Acesso fechado e comércio de Celadon. |
| [routes/route-08](routes/route-08.md) | 10 | 2 | 5 | 3 | Movimento comercial e rumores sobre a Silph. |
| [routes/route-09](routes/route-09.md) | 9 | 2 | 4 | 2 | Preparação para Rock Tunnel e terreno irregular. |
| [routes/route-10](routes/route-10.md) | 6 | 2 | 3 | 1 | Usina abandonada, Pokémon elétricos e entrada do túnel. |
| [routes/route-11](routes/route-11.md) | 14 | 2 | 6 | 4 | Buracos dos Diglett e ligação com a Route 2. |
| [routes/route-12](routes/route-12.md) | 10 | 2 | 5 | 3 | Snorlax, espera e orientação sobre a Poké Flute. |
| [routes/route-13](routes/route-13.md) | 10 | 2 | 5 | 3 | Resistência na caminhada e descanso dos parceiros. |
| [routes/route-14](routes/route-14.md) | 10 | 2 | 5 | 3 | Experiências de captura e preparação para a reserva. |
| [routes/route-15](routes/route-15.md) | 12 | 2 | 6 | 4 | Espécies de Fuchsia e expectativa da Safari Zone. |
| [routes/route-16](routes/route-16.md) | 11 | 2 | 5 | 3 | Snorlax e acesso de bicicleta à Cycling Road. |
| [routes/route-17](routes/route-17.md) | 10 | 2 | 5 | 3 | Velocidade, controle e ritmo da equipe. |
| [routes/route-18](routes/route-18.md) | 5 | 2 | 3 | 1 | Fim da descida e chegada a Fuchsia. |
| [routes/route-19](routes/route-19.md) | 12 | 2 | 6 | 4 | Condições do mar e travessia por Surf. |
| [routes/route-20](routes/route-20.md) | 10 | 2 | 5 | 3 | Interferência na água e pista dos registros da Mansion. |
| [routes/route-21](routes/route-21.md) | 9 | 2 | 4 | 2 | Retorno marítimo a Pallet e mudança de perspectiva. |
| [routes/route-22](routes/route-22.md) | 3 | 2 | 2 | 0 | Rivalidade com Blue e evolução das equipes. |
| [routes/route-23](routes/route-23.md) | 7 | 2 | 3 | 1 | Insígnias e exigências dos guardas da Liga. |
| [routes/route-24](routes/route-24.md) | 8 | 2 | 4 | 2 | Recrutamento na ponte e revelação sobre Mew. |
| [routes/route-25](routes/route-25.md) | 11 | 2 | 5 | 3 | Transformação de Bill e identidade dos parceiros. |
| [safari-zone](safari-zone.md) | 14 | 2 | 6 | 4 | Observação, regras de captura, habitats e encontro planejado com Kavhsao. |
| [saffron-city](saffron-city.md) | 41 | 2 | 18 | 16 | Rotina dos funcionários, bloqueios, ordens pelo emissor e lembranças após a crise. |
| [silph-co](silph-co.md) | 52 | 2 | 22 | 20 | Ordens recebidas, memória fragmentada, manual de calibração e escolha de Sabrina. |
| [ss-anne](ss-anne.md) | 45 | 2 | 20 | 18 | Vida a bordo, interrupção da viagem, informações parciais e destino de Giovanni. |
| [underground-path/route-5-to-6](underground-path/route-5-to-6.md) | 2 | 1 | 1 | 0 | Passagem discreta. A travessia liga o bloqueio urbano à chegada a Vermilion. |
| [underground-path/route-7-to-8](underground-path/route-7-to-8.md) | 3 | 2 | 2 | 0 | Circulação comercial. A passagem liga Celadon à região de Lavender. |
| [vermilion-city](vermilion-city.md) | 25 | 2 | 11 | 9 | Rotas marítimas, atraso do navio, relatos do assalto e caminhão da doca. |
| [victory-road](victory-road.md) | 11 | 2 | 5 | 3 | Cooperação na travessia, pedras e expectativa da Liga. |
| [viridian-city](viridian-city.md) | 30 | 2 | 13 | 11 | Entradas no ginásio, versões contraditórias sobre o líder e retorno após a Liga. |
| [viridian-forest](viridian-forest.md) | 11 | 2 | 5 | 3 | Comportamento dos insetos, caminhos e observações sobre a mata. |
| **Total** | **729** | **95** | **331** | **236** | |

## Distribuição sugerida nos locais com mais NPCs

A distribuição abaixo era a previsão inicial. A seleção executada consta na tabela por arquivo acima.

| Local | Distribuição |
|---|---|
| Celadon (27) | Exterior 5, Game Corner 8, ginásio 5, lanchonete 3, loja 4, casa do chefe 2. |
| Saffron (18) | Exterior 8, ginásio 4, dojo 3, loja 1, casa de Copycat 1, centro 1. |
| Silph Co. (22) | 2º andar 4, 3º 2, 4º 2, 5º 2, 6º 4, 7º 4, 8º 2, 9º 2. |
| SS Anne (19) | Corredor do 1º andar 2, quartos do 1º 4, quartos do 2º 5, cozinha 3, proa 2, porão 3. |
| Pewter (13) | Exterior 3, museu 5, ginásio 2, casas 2, centro 1. |
| Viridian (13) | Exterior 5, ginásio 5, escola 2, centro 1. |

Em Celadon, por exemplo, os clientes comentam prêmios, os funcionários
conhecem entregas e os agentes conhecem os pagamentos. Na Silph, um funcionário
pode lembrar a ordem recebida e um cientista reconhecer o aparelho. Distribuir
as revelações conforme o acesso à informação.

## Exemplos de expansão

As falas abaixo são rascunhos editoriais. Associar cada uma a um objeto
disponível antes de fechar a seleção.

**Pewter**
- Pesquisador do museu — “A etiqueta registra onde a pedra foi achada. Sem ela, perdemos parte da história.”
- Viajante — “Voltei de Mt. Moon com uma pedra. No museu disseram que a marca era de um Pokémon.”
- Treinador — “Brock observa como seus Pokémon reagem antes de mandar atacar.”

**Vermilion**
- Marinheiro — “O SS Anne ficou na doca. A tripulação ainda confere os quartos.”
- Passageiro — “Perguntaram pela carga destinada a Cinnabar. Eu nem sabia que havia uma.”
- Após Celadon, morador — “Ouvi dizer que voltaram a examinar o caminhão da doca.”

**Cinnabar**
- Pesquisador, antes da destruição — “Nos primeiros testes, Ditto voltava à forma original quando cortávamos a corrente.”
- Blaine, cena planejada — “Esta chave guarda a frequência. Sabrina poderá reconhecer o sinal.”
- Morador, após a crise — “As janelas da Mansion se apagaram. Desde então, ninguém voltou a acender as luzes.”

## Execução e revisão

1. Inventariar os objetos do mapa, script, textos e condições. Selecionar
   os NPCs até alcançar a meta local, preservando serviços e instruções.
2. Para cada interação selecionada, registrar fala original, proposta,
   assunto, fonte do conhecimento e condição. Em treinadores, indicar
   se a fala ocorre antes ou depois da batalha.
3. Revisar repetições entre vizinhos. Cada retomada deve acrescentar
   uma evidência ou uma consequência. Aplicar a revisão de individualidade
   e conferir caminhos alternativos.
4. Recontar objetos únicos com propostas. Conferir links e continuidade.
   Se um local tiver poucos interlocutores viáveis, registrar a diferença
   e realocar a meta para outro local, mantendo ao menos 292 no total.

A implementação em ASM e os testes em jogo ficam para uma etapa posterior.
