# Revisão de repetição

O relatório cobre as falas propostas nas seções de worldbuilding de
`locations/`, incluindo variantes de progresso. As falas originais em inglês
permanecem fora desta revisão editorial.

## Verificar

Na raiz do repositório, execute

```bash
python3 docs/project/story/locations/dialogue-review/check.py --report
```

O programa compara todos os pares por texto normalizado e semelhança lexical.
Também reúne as falas com a mesma família temática registrada na revisão
humana. O relatório mostra a contribuição de cada fala e as comparações
relevantes. Similaridade textual gera uma pendência para decisão editorial.
Duplicação literal impede a aprovação.

## Revisar alterações

1. Leia a fala alterada e as falas relacionadas no relatório. Compare o que o
   jogador aprende, a fonte do conhecimento e a perspectiva. Procure também
   paráfrases entre famílias diferentes.
2. Reescreva falas que repetem a mesma informação. Quando a repetição for
   necessária para orientar o jogador, registre a justificativa em
   `decisions.json`, usando as duas chaves ordenadas e separadas por ` | `.
3. Atualize a família, a contribuição e a decisão em `reviews.json`. Atualize
   o SHA-256 do texto exato da fala somente após a revisão. Inclusões e
   remoções exigem ajustar também o registro correspondente.
4. Execute a verificação e confira o relatório. A revisão humana deve
   confirmar a diferença de conteúdo mesmo quando o texto usa outras palavras.

Os identificadores usam o caminho relativo a `locations/` e a posição da
citação na seção. Reordenar falas exige revisar os identificadores afetados.
O verificador sinaliza texto alterado, registros ausentes e pares textuais
pendentes. A comparação semântica depende da leitura editorial.

## Correções desta revisão

Foram diferenciadas as falas sobre Bill em Cerulean, os fósseis em Pewter e
Mt. Moon, a travessia nas Routes 4, 13 e 20, a observação na Route 15 e a
explicação técnica da Silph. Os guardas das Routes 5 e 7 conservam orientações
de acesso específicas de cada lado.
