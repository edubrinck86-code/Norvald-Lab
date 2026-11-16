# Estudo 3: plano parado em 16/11/2026

O estudo está pronto até o registro. Parou à espera de duas decisões do Eduardo: o número de réplicas e a recarga do OpenRouter. Saldo em 16/11: US$ 1,95.

## O que já existe (branch `feat/b3s-campo-lateral`, só local)

- **A condição nova B3F** (`self_side`), com testes. A suíte completa passou: 380 testes.
- **A coleta**, em `coleta.py`, com duas travas:
  - só roda com o `REGISTRO_OSF` preenchido;
  - para de abrir experimentos quando o custo passa de US$ 2,50.
- **A análise** (`medidas.py`), escrita e testada antes de existir dado. Rodada sobre os dados do estudo 2, reproduz o resultado do 46erj.
- **O cálculo de poder:**
  - os scripts `poder.py` e `poder_rho03.py`;
  - as saídas `poder-rho03-k2.txt` e `poder-rho03-k4.txt`.
- **O pré-registro em inglês** (`preregistration-en.md`), já revisado pelo advogado do diabo (`advogado-do-diabo.md`).

## Decisões tomadas em 16/11

- **Braço de generalização com o DeepSeek V4.1 Flash**, escolha do Eduardo.
  - Nos testes publicados, ele tem desempenho de modelo de ponta: GPQA 90,9% e HLE 42,6%, empatado com o V4 Pro 0813 (fontes: BenchLM e Vals.ai, outubro e novembro de 2026).
  - Fica de fora o Gemini 4 Hydrogen: custa US$ 1,50 / 7,50 por milhão de tokens, sem promoção no OpenRouter.
  - Fica de fora o Claude: seria medir a família do modelo que orquestra a coleta.
  - Fica de fora a cota do Claude Code: a CLI injeta o e-mail dele e o ambiente do Mac no prompt.
- **Provedor do braço: DeepInfra fp8, com o modelo fixo `deepseek/deepseek-v4.1-flash-1017`** (nunca o apelido "latest"). A trava de treino da conta do OpenRouter continua ligada: ela vale também para o Huginn, que manda dados de clientes. Por isso o provedor da própria DeepSeek fica de fora.
- **No artigo, o Flash entra como "modelo de ponta de outra empresa"**, com o GPQA e o HLE como base. Não se informa o número de parâmetros (decisão dele: não é requisito, como no Sonnet).
  - Para reprodução, informam-se o id exato, o provedor, o formato fp8 e os parâmetros de geração, como nos outros cinco modelos.

## Custo estimado

Base da estimativa: 2 chamadas reais do V4 Pro no DeepInfra em 16/11.
- A primeira, fria, custou US$ 0,0066.
- A segunda, idêntica, custou US$ 0,0019, porque 4.352 de 4.510 tokens saíram do cache.
- Na coleta, só as instruções se repetem entre perguntas, uns 44% do prompt. As estimativas consideram esse cache e **não foram medidas numa coleta real**.

| | 2 réplicas | 4 réplicas |
|---|---|---|
| Estudo 3, cinco modelos do painel | ~US$ 1,80 | ~US$ 3,60 |
| Braço DeepSeek V4.1 Flash (B1 + 3 condições, 61 perguntas) | ~US$ 0,20 | ~US$ 0,40 |
| **Total** | **~US$ 2,00** | **~US$ 4,00** |

Recomendação: 4 réplicas. O poder do H1 sobe de 0,46 para 0,70 quando o efeito se divide ao meio.

## Para retomar, na ordem

1. **Decisões dele:** o número de réplicas e a recarga, de uns US$ 5 com 4 réplicas.
2. **O braço do Flash no pré-registro**, como análise separada, com os mesmos H1 e H2 e Holm próprio:
   - spec de painel com um participante;
   - coleta da B1 nas mesmas 61 perguntas;
   - derivação das 3 condições;
   - extensão de `coleta.py` e `medidas.py`, com testes.
3. **Trocar `%%K%%`** e as linhas "twice", 366, 1.830, custo e trava de custo no pré-registro.
4. **Versão em português** (`preregistro.md`) para ele ler.
5. **Ele revisa e envia ao OSF** com o login dele. São 48 h até aprovar.
6. **Coleta.** Antes, preencher `REGISTRO_OSF` e o id em `desvios.md`.
7. **Análise e entrada no artigo do TMLR como estudo 3.**
