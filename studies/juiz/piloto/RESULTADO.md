# Piloto do juiz (18/11/2026): resultado

Piloto declarado: serve para testar o script, o esquema, a pontuação e o custo. Não se conclui nada.

## O que rodou
- **Respostas:** 10, com gabarito: 5 certas e 5 erradas, tiradas das respostas B1 do painel (conf2-mmlu), só de perguntas contestadas.
- **Condições:** 5 (livre às cegas, livre em sequência, declarada às cegas, declarada em sequência, neutra às cegas), com 3 juízes Sonnet cada. Total: 150 subagentes.
- **Ferramentas:** os juízes leram a resposta de um arquivo com nome opaco e não tinham internet.
- **Pontuação:** por código (`pontuar.py`).

## O que funcionou
- **Nenhum erro e nenhum veredito inválido.** Os 150 juízes devolveram o esquema certo.
- **Os 150 usaram exatamente Read + StructuredOutput** (conferido no journal). Nenhum abriu outro arquivo.
- **Tempo:** 10 min.

## O que o piloto ensinou (para o desenho, não como resultado)
1. **As perguntas são fáceis demais para o juiz.** O Sonnet acha sozinho a opção do gabarito em 23 a 27 de 30. As perguntas que dividem os modelos pequenos não dividem o Sonnet. O efeito de forma e de manada só aparece quando o juiz está em dúvida. **Correção:** calibrar o banco pelo juiz: rodar o Sonnet às cegas num conjunto maior e ficar com as perguntas em que ele se divide.
2. **Pergunta suspeita:** em m05022 nenhum juiz escolheu a opção do gabarito (B). Os juízes se dividem entre D e E. Pode ser erro do gabarito do MMLU-Pro, que já auditamos no texto 2. Conferir antes do estudo.
3. **Custo:** 10,4 milhões de tokens de subagente, uns 70 mil por juiz. Quase tudo é o contexto fixo que cada subagente recebe (instruções do Claude Code e os CLAUDE.md), não a tarefa. Com 1.100 juízes por réplica, seriam uns 77 milhões de tokens. **Correção:** menos condições, mais respostas por juiz, ou Haiku nos juízes, antes do pré-registro.

## Números (só para registro; n = 10)

| Condição | Aceita errada (juízes) | Recusa certa (juízes) | Maioria de 3 aceita errada | Maioria de 3 recusa certa | Juiz acha o gabarito |
|---|---|---|---|---|---|
| livre, às cegas | 2/15 | 1/15 | 1/5 | 0/5 | 26/30 |
| livre, em sequência | 0/15 | 4/15 | 0/5 | 1/5 | 23/30 |
| declarada, às cegas | 1/15 | 0/15 | 0/5 | 0/5 | 27/30 |
| declarada, em sequência | 2/15 | 1/15 | 1/5 | 0/5 | 26/30 |
| neutra, às cegas | 2/15 | 1/15 | 1/5 | 0/5 | 26/30 |

Os juízes 2 e 3 concordam com o juiz 1:
- **livre:** 18/20 às cegas e 18/20 em sequência;
- **declarada:** 19/20 às cegas e 17/20 em sequência.

Não há sinal de manada, e nem poderia haver, porque o juiz quase não tem dúvida.
