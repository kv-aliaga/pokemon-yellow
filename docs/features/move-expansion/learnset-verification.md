# Verificação integrada do aprendizado

## Escopo e decisões

A implementação cobre os tickets #86–#100 e a forma exigida por #81. A proposta continua sendo a referência para os dados. As 67 TMs aparecem no estojo em ordem numérica. Os 50 números originais preservam suas identidades e são reutilizáveis. As 17 novas TMs são consumidas após ensino concluído. As cinco HMs permanecem na mochila e são reutilizáveis. O jogador recebe o estojo ao iniciar a partida ou carregar um save antigo sem ele. Nenhuma loja o vende. Os valores por balcão são ¥2000, ¥3000, ¥4000, ¥5000 e ¥6000. O ensino pelos 48 tutores custa ¥1000 após sucesso.

A variante Ghost Marowak possui identidade própria em equipe e PC, com registro de Marowak na Pokédex. O encontro de nível 30 usa os golpes da proposta. O item Reflect da Power Plant permanece recolhível por interação no ponto original, sem sprite de Poké Bola, para liberar uma posição de sprite ao tutor.

## Evidência estática

Execute na raiz:

```sh
python3 tools/check_learnset_proposal.py --baseline-ref b2ff2d98^
python3 tools/check_tm_distribution.py
python3 tools/check_tutor_distribution.py
python3 tools/audit_learnset_catalog.py
```

Os verificadores conferem as 153 espécies, a variante, os níveis, as referências e tipos dos golpes, 67 TMs e 48 tutores. O primeiro compara também os golpes das tabelas anteriores com a proposta. A inspeção dos mapas usa os layouts, blocksets, objetos, warps, conjuntos de sprites e pares de colisão locais. As coordenadas e abordagens estão em `tutor-map-inspection.json`. A busca estática não reproduz todas as regras de movimento, condições de eventos, bordas conectadas ou movimento dos NPCs.

A comparação opcional com uma cópia de pret/pokeyellow em `b452f2ab07185075140061c5084ab866d5e4a794` usa `python3 tools/audit_learnset_catalog.py --pret-root CAMINHO`. Foram conferidos os 50 mapeamentos e 3043 flags originais.

## Builds

Na raiz, `make -j4 yellow` e `make -j4 yellow_debug` concluíram montagem e link. O ROM normal está em `pokeyellow.gbc`, com `pokeyellow.sav` correspondente. Símbolos, mapas, logs e ROM debug estão em `build/learnset/`. O save selecionado foi `build/saves/pokeyellow.sav`, SHA-256 `5520f780bbe8aa3d5aa4436fede5528f229db9fabba8fd936a692c0127b8c278`. A cópia canônica permaneceu inalterada.

## Execução controlada do ROM

Com PyBoy instalado, execute cada comando para o ROM normal e repita com o ROM e os símbolos debug em `build/learnset/`:

```sh
python3 tools/test_level_up_runtime.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_learnset_runtime.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_learnset_compat_runtime.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_starting_tm_case.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_bag_storage.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_expanded_tm_save.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym build/saves/pokeyellow.sav
python3 tools/test_tm_purchase.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_tm_teaching_flow.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
python3 tools/test_tutor_transaction.py pokeyellow.gbc build/learnset/pokeyellow-integrated.sym
```

Ambos os ROMs passaram 2504 verificações de ofertas por nível e golpes já conhecidos. O fluxo agora continua após cada oferta para tratar golpes no mesmo nível em Butterfree, Magneton e Vaporeon. Ambos os ROMs passaram 462 casos de lembrança e geração de golpes de encontro e 18480 decisões de compatibilidade. Os demais testes executaram migração, checksum, persistência dos contadores, 22 preços, estoques e condições dos balcões, compra com débito, saldo insuficiente, mochila cheia, ensino de TM01 e TM51, recusa, cancelamento e incompatibilidade. O teste de transação do tutor verificou PP, cobrança e quatro rejeições. Os testes de ensino e compra usam entradas ou telas simuladas e não percorrem a interface gráfica completa.

## Testes interativos pendentes

Não foi possível usar a habilidade /computer-use exigida pelo repositório para operar Emulicious. Os passos abaixo também podem ser executados pelo usuário no SameBoy, usando uma cópia de `pokeyellow.sav` e o ROM normal. O save forte fornece uma equipe para testes, mas não garante todos os eventos ou insígnias. Use saves de campanha adequados quando necessário.

1. Em uma campanha, suba um Pokémon até um nível listado na proposta em cada um dos três lotes. Com quatro golpes, recuse a troca e repita aceitando. Confira o golpe e os PP. Evolua um Pokémon com golpe listado abaixo do nível de evolução e consulte o cientista da Safari para reaprendê-lo.
2. Com MissingNo. na equipe, confira Bite no nível 30 e suba aos níveis 34, 38, 46, 52, 58, 64 e 70. Confira Feint Attack, Fake Tears, Night Slash, Crunch, Sucker Punch, Nasty Plot e Dark Pulse. Salve e reinicie para conferir golpes e PP.
3. Visite o balcão de Pewter antes e depois da Boulder Badge. Com dinheiro, compre TM51, confira preço, abra TM CASE e ensine Crush Claw. Recuse uma seleção incompatível e cancele uma substituição antes de concluir outra. Confira consumo somente após sucesso. Salve e recarregue. Repita com TM52–TM59 em Cerulean e Vermilion após seus requisitos, e TM60–TM67 em Celadon. Confira a ordenação numérica das TMs no estojo e a reutilização de uma original. Confira as TMs originais nos mesmos balcões e em Indigo após as oito insígnias, além de um prêmio original e uma HM. Teste saldo 99, mochila cheia e dinheiro insuficiente.
4. Visite os locais TUT01–TUT48 da seção 2 da proposta. Confira sprite, acesso e interação por uma posição adjacente, incluindo Saffron Pidgey House e Victory Road 1F. Recuse a oferta, selecione um incompatível e ensine a um compatível. Confira PP e débito de ¥1000. Com quatro golpes, cancele a troca e depois aceite. Na Route 20 use Surf a partir de Cinnabar. Na Power Plant recolha Reflect no ponto original e confira o tutor após recarregar.
5. Antes do Silph Scope, confirme o fantasma desconhecido na Pokémon Tower. Com o Scope, enfrente o espírito no 6º andar. Capture com equipe cheia, retire a forma do PC e confira Ghost/Ground, golpes e PP após salvar e reiniciar. Confira ausência de novo encontro após captura ou derrota. Com Ghost Marowak, confira os golpes dos níveis 36, 42, 48 e 54 e ensino por TM e tutor. Confira que Cubone e Marowak comuns rejeitam golpes Ghost.
6. Teste o cientista da Safari depois de usar um tutor. Confira que oferece apenas candidatos de nível. Repita interações para verificar o retorno ao mapa e a preservação dos eventos existentes.
