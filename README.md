# Pokémon Yellow [![Build Status][ci-badge]][ci]

This is a disassembly of Pokémon Yellow.

It builds the following ROMs:

- Pokemon Yellow (UE) [C][!].gbc  `sha1: cc7d03262ebfaf2f06772c1a480c7d9d5f4a38e1`
- YELLMONS.GB (debug build) `sha1: d44e96eddfbdad633cbe4e6e64915e9e198974b0`
- Dmgapse0.h08.patch `sha1: f3346a5559d52c296b8feab0cdbbfb0e250ac161`

To set up the repository, see [**docs/engineering/install.md**](docs/engineering/install.md).


Project documentation is indexed in [docs/README.md](docs/README.md).

## Credits

Raichu reaction and overworld graphics are sourced in part from
[EvoYellow by longlostsoul](https://github.com/longlostsoul/EvoYellow), at
[revision fc39e58](https://github.com/longlostsoul/EvoYellow/tree/fc39e58b79e7805480e5b92bda2ad33e937423ff).
See the upstream [Unlicense](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/LICENSE)
and [README](https://github.com/longlostsoul/EvoYellow/blob/fc39e58b79e7805480e5b92bda2ad33e937423ff/README.md)
for its reuse terms and the credit to Dannye's Gen 2 Sprites base.
Pokémon and related character artwork remain the property of their respective owners.
Reaction sources are recorded in
[the sprite mapping](docs/features/raichu/pikachu-raichu-mapping.json).

## See also

- [**Wiki**][wiki] (includes [tutorials][tutorials])
- [**Symbols**][symbols]
- [**Tools**][tools]

You can find us on [Discord (pret, #pokered)](https://discord.gg/d5dubZ3).

For other pret projects, see [pret.github.io](https://pret.github.io/).

[wiki]: https://github.com/pret/pokeyellow/wiki
[tutorials]: https://github.com/pret/pokeyellow/wiki/Tutorials
[symbols]: https://github.com/pret/pokeyellow/tree/symbols
[tools]: https://github.com/pret/gb-asm-tools
[ci]: https://github.com/pret/pokeyellow/actions
[ci-badge]: https://github.com/pret/pokeyellow/actions/workflows/main.yml/badge.svg
