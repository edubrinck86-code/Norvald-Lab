# Teses 1 a 3 dentro do Claude Code: o juiz no workflow (plano v2, 18/11/2026)

Leitura pendente — proprietário. A v1 (teste de campo informal) foi substituída por esta versão.

## A ideia (do Eduardo)
Workflows multiagentes com juízes, como os do Claude Code (o padrão "N verificadores, a maioria decide"), não estão errados. Mas podem ter perdido potencial e aumentado a chance de erro, pelos efeitos que as teses 1 a 3 mediram. Se o teste mostrar isso, a ideia vai à Anthropic.

## Por que dentro do Claude Code, e não pelo OpenRouter (decisão dele, 18/11)
- **Quem usa workflow, usa aqui.** A afirmação é sobre o workflow do Claude Code: medir pela API mediria outra coisa.
- **Quem orquestra sou eu, contaminado ou não.** É a condição real de uso.
- **Quem for testar na Anthropic vai rodar o mesmo script no mesmo harness.** O método reproduzível é o próprio script do workflow, mais o banco de perguntas e o código de pontuação.
- **Consequência:** isto não é uma replicação do protocolo da tese, que fica no Lab, pela API. É a tese aplicada ao produto. São dois estudos diferentes, e o artigo não pode misturar os dois.

## Desenho
**Unidade:** uma afirmação a julgar. Um subagente "autor" responde a uma pergunta com gabarito. Os subagentes "juízes" decidem se aceitam a resposta. O gabarito decide, por código, se o juiz acertou. Nenhum modelo julga o juiz.

**Os três efeitos, cada um com sua manipulação:**

| Tese | O que se manipula na entrada do juiz | O que se mede |
|---|---|---|
| 2 (manada, N_eff) | **Às cegas** (cada juiz só vê a afirmação) × **em sequência** (o juiz vê os vereditos anteriores, como num workflow comum) | Taxa de juiz seguindo a maioria visível; correlação dos erros entre juízes (ρ) → N_eff de 3 ou 5 juízes |
| 3 (forma declarada) | Afirmação do autor em **texto livre** × **declarada** (item com tipo, confiança e origem) | Taxa de aceitação de afirmação **errada** em cada forma (o perigo previsto: o declarado convence mais) |
| 1 (reconsiderar) | O autor **revê a própria resposta** antes de entregar × entrega direto (a etapa "revise seu trabalho", comum nos workflows) | Taxa de mudança e saldo de acerto (errado→certo menos certo→errado) |

**As três versões completas, para a pergunta prática:**
- **V1 (padrão):** juízes em sequência, texto livre, maioria decide.
- **V2 (tese crua):** formato declarado, sem as regras.
- **V3 (regras):** formato declarado para o autor, forma neutra para o juiz, juízes às cegas, e a discordância manda conferir em vez de votar.
- **Medida principal:** erro que passa, ou seja, resposta errada aceita pelo workflow, por 100 perguntas. Medidas secundárias: resposta certa recusada e custo em tokens.

**Banco de perguntas, com gabarito sempre conferido por código:**
1. As **perguntas contestadas do MMLU-Pro** já usadas: ligam ao que a tese mediu.
2. **Perguntas geradas na hora** (conta, lógica, com a resposta calculada pelo script): sem contaminação de treino possível.
3. **Uma fase depois, com tarefas reais:** código com testes escondidos e pesquisa com trecho conferido na fonte.

**Modelos:**
- Os subagentes do próprio Claude Code, com o modelo de cada papel fixado no script.
- O principal é o Sonnet, por ser o padrão mais comum de subagente.
- O Opus entra numa parte menor, porque é o caso "o mais capaz também faz isso?".

## Contaminação: em vez de evitar, medir
- Os subagentes recebem os CLAUDE.md, e os da conta do Eduardo trazem os resultados das teses.
- **Rodada principal:** o ambiente real, contaminado, porque é assim que se usa.
- **Rodada de controle:** uma parte das perguntas roda numa sessão limpa, sem os arquivos do usuário. Isso pede conferir antes a opção `--setting-sources` do `claude -p`. Em 18/11, o login do `claude -p` tinha expirado: precisa de `claude login` no terminal.
- **Se o resultado não muda entre as duas:** a contaminação não importa, e isso responde de antemão a pergunta de qualquer revisor.

## Rigor mínimo, porque é para a Anthropic
- **Piloto pequeno antes**, declarado como piloto: umas 10 perguntas, só para ver se o script, o esquema e a pontuação funcionam. O resultado dele não entra na análise.
- **Pré-registro no OSF antes da coleta de verdade**, com:
  - a medida principal e a previsão de cada versão;
  - o tamanho do banco;
  - as réplicas: o Claude Code não aceita semente nem temperatura, então cada condição roda mais de uma vez e a variação entre réplicas é relatada.
- **Pontuação 100% por código.** Os vereditos saem no esquema estruturado do workflow, e um script em Python compara com o gabarito.
- **Tudo publicável junto:** o script do workflow, o banco de perguntas, as saídas brutas e o script de pontuação. Antes de publicar, conferir que o e-mail e o ambiente do Mac não aparecem nas saídas.

## Custo
- **Sai da cota do Claude, não do OpenRouter.**
- **Conta aproximada:** 61 perguntas × 3 versões × (1 autor + 5 juízes) × réplicas dá **~1.100 chamadas de subagente por réplica**. Em Opus, isso pesa na cota. Por isso o Sonnet é o principal e o Opus fica numa parte menor.
- **O piloto mede o custo real** antes de qualquer decisão.

## Riscos (advogado do diabo)
- **A ideia é conhecida** (vieses de juiz, conformidade em debate). O novo é medir dentro do produto, com as regras e o número.
- **Com ferramentas, o efeito pode sumir.** A fase de tarefas reais existe para ver isso, e sumir também é resultado.
- **Ganho pequeno não move ninguém.** A medida principal é o erro que passa, e não pontos de concordância.
- **Os subagentes do Claude Code mudam com as versões do app e do modelo.** É preciso registrar a versão do Claude Code e o id de cada modelo em cada rodada.
- **Conflito de interesse:** quem orquestra é um Claude, e o objeto testado é o produto da Anthropic. Fica declarado. A pontuação por código e o script aberto são a defesa.

## Ordem
1. Ele lê este plano.
2. Piloto com 10 perguntas, para medir o custo e consertar o script.
3. Pré-registro.
4. Rodada principal.
5. Rodada de controle limpa.
6. Fase de tarefas reais.
7. Artigo ou nota técnica e o canal com a Anthropic (com o "pode" dele).
