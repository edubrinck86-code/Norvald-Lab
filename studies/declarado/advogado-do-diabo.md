# Estudo 3: rodada de advogado do diabo no pré-registro (16/11/2026)

Pedido do Eduardo: avaliar o pré-registro como uma LLM chata ao extremo e ajustar antes de mostrar. Cada objeção vem com a resposta e o que mudou.

| # | Objeção | Peso | O que foi feito |
|---|---|---|---|
| 1 | **Poder.** Com 61 perguntas e 2 réplicas, se o efeito de 9 pontos se dividir ao meio, o H1 detecta só uns 45–55% das vezes. Um nulo não diria nada. | alto | Simulei com o próprio teste do registro (`poder.py`) e com o ρ medido nos nossos dados (B3 × B3R, mesma condição em dias diferentes: ρ ≈ 0,3). Mais réplicas ajudam pouco quando ρ é alto, porque o gargalo é o número de perguntas. A tabela de poder entra no registro, junto com a regra "não detectado ≠ ausente". A escolha entre 2 e 4 réplicas fica com o Eduardo (custo). |
| 2 | **O H2 não isola o status.** No B3F o campo se chama `own_previous_answer`, o que diz explicitamente "isto é seu". No B3R o modelo tem de deduzir isso de `author_id: analyst-1` e "You are Analyst 1". | médio | Conferido no `requests.json`. Não dá para tirar essa diferença sem estragar o H1, já que o B3T usa o mesmo campo e o próprio texto diz "your answer was". A diferença está declarada no §2 e no §9, e a leitura do H2 passa a ser "ser item das listas, junto com essas duas diferenças". |
| 3 | **No B3R a relação fica longe do item** (em `relations`, depois da pergunta); no B3F fica junto. | baixo | Declarado. As chaves saem em ordem alfabética, então o próprio item fica logo depois das opções nas duas condições. A posição no texto é quase a mesma. |
| 4 | **Teste por unidade é liberal:** os 5 participantes de uma pergunta não são independentes. | médio | Mantido como principal, por coerência com o 46erj. O IC já é por pergunta. Regra nova: se passar por unidade e não por pergunta, o artigo diz "significativo só por unidade". |
| 5 | **Perdas desiguais entre condições** (limite de taxa do Gemma, Nemotron gratuito) podem enviesar. | médio | Ordem embaralhada. O registro passa a relatar as respostas válidas por condição, e entra uma análise de sensibilidade só com unidades completas (código e teste novos). |
| 6 | **A trava de custo pode cortar a coleta no meio.** | baixo | Regra declarada: analisa-se o que foi coletado, o corte é relatado e nada se completa depois. A ordem embaralhada faz o corte cair ao acaso entre as condições. |
| 7 | **"Status" é palavra grande demais.** | médio | Definido como operacional: ser ou não entrada das listas `items` e `relations`. |
| 8 | **O H1 mede mais que o formato:** o objeto JSON tem id, autor, rodada, proveniência e campos nulos que o texto não tem. | baixo | Já estava declarado; texto corrigido (eu tinha escrito "metadados vazios", e eles não são vazios). |
| 9 | **Endpoint gratuito do Nemotron:** não dá para verificar quais pesos o provedor serve. | baixo | Declarado. Vale igual para os estudos anteriores. |
| 10 | **Papel da IA não declarado no registro.** | médio | Seção 12 nova: desenho, código e texto rascunhados por IA sob direção do autor, que revisou e aprovou. Nenhum modelo julga resposta. |
| 11 | **Colisão de nome:** "B3S" já existia nos dados (teste interno Studio × Lab de 15/11, sem registro). | médio | A condição nova passou a se chamar B3F em todo o código, nos testes e nos documentos. |
| 12 | **A análise poderia quebrar com dado faltando.** | — | Achado no ensaio sobre os dados do estudo 2 e corrigido antes do registro, com teste. |
| 13 | **Coletar antes da aprovação** (como no 46erj). | alto | O script de coleta se recusa a rodar sem o id do registro aprovado. |

O que o advogado do diabo **não** derruba:
- **O desenho separa o que estava misturado.** Formato com o status fixo, status com o formato fixo, conteúdo idêntico e instruções idênticas, tudo conferido por teste.
- **A análise foi escrita e testada antes de existir dado.** Ela reproduz o resultado registrado do 46erj quando roda sobre os dados dele.
- **Toda limitação está declarada antes de saber o resultado.**
