# Mensagem de reencontro

Depois do anúncio normal de um encontro com um Pokémon liberado, a batalha mostra uma segunda caixa de texto.

- Com apelido, por exemplo, “It's BUDDY!” e “Your former” e “PIKACHU!” após rolagem
- Sem apelido, por exemplo, “It's your former” e “PIKACHU!”

A espécie exibida é a espécie no momento da soltura, antes de qualquer evolução. Por exemplo, Machoke liberado e evoluído para Machamp é apresentado como “Your former MACHOKE!”. O apelido é comparado ao nome padrão da espécie original no momento da soltura. Nomes idênticos ao padrão são tratados como ausência de apelido.

O bit 7 do campo de nível indica apelido personalizado. O nível continua nos sete bits inferiores. O formato de snapshot passa à versão 4 e guarda a espécie original em uma tabela própria, incluída no checksum. Saves das versões 1 a 3 são importados usando a espécie registrada como alternativa, pois não guardavam a espécie original. A identificação de apelidos nas versões 1 e 2 compara o nome armazenado e a espécie registrada. Como esses formatos não guardavam o nome da espécie anterior à evolução, um nome padrão antigo de um Pokémon já evoluído pode ser interpretado como apelido.

## Verificação

Os targets normal e debug compilaram. Os testes de rotina verificam a seleção da mensagem, a migração das versões 2 e 3, a persistência de Machoke após evolução para Machamp, nomes padrão com evolução e nomes personalizados. Também executam os comandos de texto no tilemap com espera de botão simulada.

```sh
python3 tools/test_released_pokemon.py
YELLOW_VARIANT=debug python3 tools/test_released_pokemon.py
```

Logs em [normal](../../../build/release/pokeyellow-release-original-species-tests.log) e [debug](../../../build/release/pokeyellow-release-original-species-debug-tests.log). A apresentação completa em gameplay permanece pendente. Para conferir, solte pelo PC um Pokémon com apelido e outro com nome padrão. Caminhe na rota associada até reencontrar cada um e confira a segunda caixa após o anúncio. Teste também um encontro comum.
