# Rotinas da ROM0

Código na janela fixa da ROM, incluindo texto, troca de bancos, interrupções e auxiliares compartilhados.

## Ao alterar

Ao entrar em uma rotina de texto, rastreie quem abriu a janela, carregou a fonte e empilhou o banco. `PlaceString` termina em `@`, enquanto `text_end` encerra o script externo. Confira o fluxo inteiro até o fechamento.

Consulte a FAQ “por que a caixa mostrou caracteres incorretos?” em [lições aprendidas](../docs/quality/lessons.md) para os limites da evidência e os testes de regressão.
