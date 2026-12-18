# Goal: Pokémon liberados reencontráveis — card 21

## Objetivo

Implementar a soltura pelo PC e o reencontro do indivíduo na rota associada ao local da soltura. O jogador deve poder recapturar o Pokémon com seu apelido, nível ajustado e possível evolução. A soltura acontece exclusivamente pelo PC. Preserve o fluxo existente de proteção do Pikachu.

## Referências

Leia [AGENTS.md](../../../AGENTS.md), [pesquisa](research.md), [mapa Sherlock](implementation-map.md) e [card 21](https://trello.com/c/iRImgJa1). A decisão posterior do usuário substitui a exigência do card de soltura pela equipe. Consulte [docs/engineering/maps.md](../../engineering/maps.md) ao mapear Centros e rotas.

## Execução

1. Rode `git status --short` e preserve as alterações existentes. Rastreie `BillsPCRelease`, `RemovePokemon`, carregamento de encontros, `LoadEnemyMonData`, captura e save. Identifique a memória disponível antes de escolher a capacidade dos registros.
2. Implemente a gravação após a confirmação de soltura no PC e antes da compactação do box. Copie espécie, nível e apelido corretos. Para PCs fora de Centros, estabeleça e documente uma associação explícita ao Centro e à rota mais próximos. Valide os mapas e acessos. Preserve cancelamento e a proteção existente do Pikachu.
3. Persista registros individuais no save com capacidade definida, validação de registros e tratamento de saves antigos. Ao atingir a capacidade, impeça a soltura com mensagem e mantenha o Pokémon no box. Permita indivíduos da mesma espécie com apelidos distintos.
4. Sorteie uma vez na soltura um aumento uniforme de 0 a 5, limitado a 100. Aplique evoluções por nível cujos limiares forem cruzados, inclusive cadeias. Ignore evoluções por pedra. Use chance de 25% para evolução por troca elegível, como decisão inicial de balanceamento, e documente o tratamento por etapa.
5. Integre os registros ao seletor de encontros da rota, independentemente do habitat original. Use inicialmente 10% dos encontros elegíveis para selecionar um registro local ao acaso. Preserve Repel, encontros roteirizados e encontros comuns. Defina os métodos elegíveis e limpe o marcador transitório ao encerrar a batalha.
6. Preserve o apelido durante a inicialização da batalha e ao armazenar a captura na equipe ou no box. Remova o registro somente após captura e armazenamento bem-sucedidos. Fuga, derrota e tentativa de captura falha mantêm o registro. Rastreie recargas de dados e Transform.
7. Aplique inicialmente metade da taxa de captura efetiva ao indivíduo liberado. Trate taxas mínimas para produzir dificuldade maior em condições comparáveis. Preserve a garantia da Master Ball como exceção documentada. Confirme que recargas não anulam o ajuste e que Pokémon comuns mantêm suas taxas.
8. Atualize a documentação com capacidade, associação de locais, frequência, evolução e captura. Revise o diff e verifique os caminhos de sucesso e falha.

## Verificação

Siga as regras de build de AGENTS.md. Selecione um `pokeyellow.sav` estável para este cenário e preserve-o. Consulte docs/engineering/install.md e Makefile, compile os targets normal e debug na raiz e registre os resultados reais. Se faltar save estável, prepare ou solicite um antes de compilar.

Verifique soltura confirmada e cancelada, box cheio, dois indivíduos iguais, rotas diferentes, save/reload e registro cheio. Cubra níveis 97 e 100, limiares de evolução, pedras e troca. Teste captura na equipe e no box, falha, fuga, Transform, Repel e Master Ball. Use Emulicious conforme AGENTS.md quando disponível. Registre passos reproduzíveis para os casos sem observação em jogo e deixe SameBoy para o usuário.

## Critérios de conclusão

- A soltura confirmada ocorre pelo PC e produz um registro persistente sem perda do indivíduo em falhas.
- Cada registro pode gerar um encontro na rota associada, com apelido, nível e evolução corretos.
- A captura preserva o apelido nos dois destinos e remove somente o registro correspondente após sucesso.
- A captura comum é mais difícil em condições equivalentes, com exceções documentadas.
- O relatório separa inspeção, compilação e gameplay e lista qualquer verificação pendente.
