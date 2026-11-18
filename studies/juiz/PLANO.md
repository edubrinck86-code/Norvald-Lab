# Teses na prática: o que chega ao juiz (plano, 18/11/2026)

Leitura pendente — proprietário. Só entre nós por enquanto; sem pré-registro (teste de campo).

## A ideia (do Eduardo)
Workflows multiagentes com juízes (Anthropic, OpenAI, Google, e eu mesmo com 2–3 verificadores) não estão errados, mas podem ter perdido potencial e aumentado a chance de erro, pelos efeitos que as teses 1 a 3 mediram. Se o teste mostrar isso em trabalho real, a ideia vai à Anthropic.

## O que se mede
A **forma** como a informação chega ao juiz (eu, integrando o que os agentes entregam), na mesma tarefa. Não se mede raciocínio, memória nem confiança × acerto (tese 4).

## As regras
Diretas (diagnóstico medido nas teses — são as que vão à Anthropic):
1. Juiz às cegas: não vê voto, placar nem conclusão de outros (tese 2, condições E/EP).
2. Forma neutra para o juiz: mesmas afirmações sem confiança, autor ou embalagem (tese 3, 46erj: o declarado pesa mais). Forma completa para quem produz.
3. Maioria não decide: discordância dispara conferência na fonte; unanimidade não dispensa (tese 2, ρ/N_eff).

Hipóteses (inferência minha; só viram dele se o teste confirmar):
4. Independência pela informação: juízes com recortes diferentes da entrada.
5. Pedir para derrubar, não para confirmar (a partir da tese 1).
6. Derivar antes de comparar (ancoragem; mais da literatura).

## Desenho
Mesma tarefa real em três versões:
- V1 workflow normal (juízes veem tudo, maioria decide — o padrão do guia de workflows do Claude Code);
- V2 formato da tese entregue cru ao juiz;
- V3 formato da tese com as regras na entrada do juiz.
Tipos: código, pesquisa, revisão/avaliação (onde não há teste automático o efeito deve aparecer mais). ~10 tarefas por tipo.

Medidas (sem juiz de IA): erro que chega ao Eduardo; resultado final (teste passa, afirmação com trecho na fonte); quanto de cada entrega foi aproveitado; o que sobrevive (git, plano, texto final) em 7 e 30 dias; custo e tempo.

## Antes de rodar
- Escrever as previsões de cada versão (uma folha, não OSF).
- Conferir o que os subagentes recebem (CLAUDE.md e diário trazem os resultados das teses: contaminação).
- Roda na cota do Claude; sem OpenRouter salvo se entrar outra família.

## Riscos (advogado do diabo, 18/11)
- A ideia em si é conhecida (vieses de juiz, conformidade em debate); o novo é o número.
- Com ferramentas o efeito pode sumir — isso também é resultado.
- Ganho pequeno não move ninguém: medir em erro que chega ao usuário.
- Em código o teste já decide; o campo é pesquisa e avaliação.

## Se provar
Frase: "o padrão de verificação por maioria superestima a confiança porque os votos não são independentes; três mudanças na entrada do juiz reduzem os erros que passam, medido em tarefas reais; código e dados abertos". Caminho: publicar primeiro (TMLR + repositório), depois canal técnico (issue reproduzível no Claude Code ou pesquisador da área). Texto dele; nada sai sem o "pode".
