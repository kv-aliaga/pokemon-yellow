# Verificação dos tutores

A seção 2 de learnset-proposal.md define os golpes e locais. Cada mapa possui um evento de objeto com uma oferta própria. O fluxo compartilhado usa a seleção de equipe, verifica a compatibilidade e golpes conhecidos, protege HMs na substituição, carrega PP base e debita ¥1000 somente após validar a seleção e a carteira. O cientista da Safari consulta apenas os golpes por nível.

## Verificação estática

Execute `python3 tools/check_tutor_distribution.py` na raiz. O verificador compara a matriz de compatibilidade com a proposta, confere os 48 eventos e scripts e percorre células passáveis a partir de entradas de warps e conexões declaradas, considerando pares de colisão de terreno. A inspeção usa os layouts e blocksets locais. Os resultados de coordenadas e referências gráficas estão em `tutor-map-inspection.json`. A análise estática não simula movimento de NPCs, todas as regras de bordas conectadas, eventos condicionais ou todas as regras de movimento.

O tutor da Route 20 fica sobre água perto da entrada de Cinnabar e exige Surf. No Power Plant, o último item visível ocupava a 14ª e última posição regular de sprite. O TM Reflect passa a ser recolhido por interação no mesmo ponto, usando a flag original de coleta para preservar saves antigos. O tutor ocupa a posição de sprite liberada. O item não aparece como uma Poké Bola no mapa.

## Testes em jogo pendentes

- Em Pewter Speech House, fale com o tutor. Recuse a oferta, depois aceite com um Pokémon incompatível e com um compatível. Confira a mensagem de custo, os PP e o saldo. Repita com quatro golpes, cancelando a troca e depois concluindo-a.
- Em Power Plant, com Surf e Soul Badge, chegue pela Route 10. Confirme que o tutor está visível e que o TM Reflect permanece recolhível no ponto original, inclusive após salvar e recarregar. Teste também um save que já tenha recolhido o item.
- Na Route 20, use Surf a partir de Cinnabar e fale com o nadador próximo à entrada. Confirme o retorno normal ao mapa.
- Visite os demais tutores nas localizações da seção 2, respeitando os requisitos de acesso. Verifique visibilidade, interação e retorno ao mapa. Teste novamente o cientista da Safari para conferir a lista de golpes por nível.
