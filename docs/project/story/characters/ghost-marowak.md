# Ghost Marowak

O espírito da mãe de Cubone pode integrar a equipe do jogador após a captura. Conserva sua identidade e a forma GHOST/GROUND. A aparência própria será desenhada durante a implementação.

## Dados planejados

| Atributo base | Valor |
|---|---:|
| HP | 60 |
| Attack | 80 |
| Defense | 110 |
| Speed | 45 |
| Special | 65 |

Os atributos preservam a resistência física de Marowak e ampliam seu Special para representar a forma espiritual. O encontro ocorre no nível 30, com taxa de captura 75 e experiência base 124. A forma não evolui. O crescimento segue Marowak.

**Golpes do encontro:** Bone Club, Earthquake, Night Shade e Rest. A forma pode aprender as TMs compatíveis com Marowak, com Night Shade disponível no conjunto próprio da forma. A lista de aprendizado precisa incluir esses golpes para preservar a forma após a captura.

## Registro e menus

- Reservar um identificador interno próprio para a forma, após verificar os índices livres e as referências existentes. Persistir esse identificador na equipe, no PC e no save.
- Vincular a forma ao número da Pokédex de Marowak. A captura registra Marowak como obtido e preserva a forma no exemplar. A evolução normal de Cubone continua produzindo Marowak comum.
- Exibir Ghost Marowak no encontro e indicar a forma na tela de resumo. O nome padrão do exemplar pode ser MAROWAK para respeitar o limite de nomes. O resumo mostra GHOST/GROUND.
- Usar sprites próprios de frente e costas após a captura, inclusive no resumo e na batalha. O desenho e os recursos finais serão definidos na implementação. Verificar também a apresentação na equipe, no PC e na Pokédex.
- Restringir o comportamento de fantasma desconhecido ao encontro da torre antes da Silph Scope. O exemplar capturado participa de batalhas normais com seus tipos e golpes.

A implementação requer conferir as tabelas de espécies, índices da Pokédex, golpes, cries e dados de armazenamento. Validar a preservação da forma ao depositar, retirar, salvar e carregar.
