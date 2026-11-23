# Jogo de dedução — decisões (23/11/2026)

Leitura pendente — proprietário.

Nasceu do gerador de casos do aluno Sherlock (studies/alzheimer). O Eduardo dá o norte e testa; eu escrevo casos e código.

## Decisões dele
- Telas em páginas, 2D. Nada de 3D nem animação pesada.
- Investigar é ler: o jogador extrai suspeitos, pistas e detalhes do texto. Nada vem pronto.
- O texto só traz fatos observados. Inferência é do jogador (ele pegou "quem abriu sabia a combinação" e "vale pesquisar no arquivo").
- O caderno é só do jogador: anotar, comentar. O jogo não lê nem corrige.
- O jogo termina na acusação ("Concluir investigação"). A pergunta final é sempre a acusação.
- A solução vem como argumento lógico: as exigências, depois a eliminação de cada um com a prova e o documento. Se ele errou, começa pelo acusado.
- Iscas: só verdadeiras, com explicação dentro do caso. A explicação não aparece na solução; fica para quem descobrir.
- Objetos falsos ou de ruído podem e devem existir.
- Pista "vivida" (o Rex ladra para você) junto da lida (a cozinheira, a vizinha) é boa.
- Estética: vitoriano, Londres, com ar de Poe. Texto em português.
- Sem gestão de tempo nem estresse. Sem dado, sem sorteio, sem carta ao acaso.
- Tabuleiro grande e bem feito: mapa de Londres para todos os casos; a casa abre ao chegar no endereço; pistas como cartas guardadas.
- Imagens podem ser produzidas pelo Huginn (pede o "pode" dele).

## Rumo (23/11)
- Para diversão, não renda. Um jogador ou a família reunida.
- 30 casos, do fácil ao difícil, com 3 muito difíceis (estes escritos à mão). Sugestão: 10 fáceis, 10 médios, 7 difíceis, 3 muito difíceis.
- Cada caso com até 5 versões (150 partidas). Cada versão troca os fatos decisivos e as iscas, não só o culpado.
- Gerador faz o esqueleto, o Huginn escreve a prosa, eu confiro (só fato, prova para toda conclusão, sem atalho, isca explicada, solução única).
- Publicação: site (Cloudflare, subdomínio), quando ele der o "pode". Lojas de app ficam para depois.
- Primeiro passo quando ele quiser: as 5 versões do Brandt.

## Aceito das referências
- Lista de endereços e jornal do dia completo (Consulting Detective): descobrir aonde ir lendo.
- Comparação no fim com o inspetor (lugares e pesquisas), sem castigo.
- Mostrar objeto a uma pessoa e perguntar (Chronicles of Crime).
- Cortar pista que deixa pular etapa; planejar o fim primeiro; testar com quem não conhece o caso (Golden Idol).

## Recusado
- Resposta por lacunas (parece caça-palavras).
- Relatório escrito ou perguntas ao delegado.
- Estresse nos depoimentos (entrega o mentiroso).
- Limite de horas, fichas de habilidade, dias.

## Arquivos
- caso-brandt.html: v1 em páginas.
- caso-brandt-mapa.html: v2 com planta.
- londres.html: v3, Londres 1888, dois casos (Brandt e o da pensão). O caso da pensão é teste dele: não dar dicas.

## Feito na v4 (23/11)
- Atalho do Abel cortado; limite de horas removido; comparação com o inspetor no fim.
- Tabuleiro de Londres, diretório (endereço só aparece se o jogador achar o nome no texto), jornal completo com matérias de ruído, mesa de provas.

## Passo 1, base fechada (23/11)
- Primeiro teste clicando no navegador, não só render no node: Brandt de ponta a ponta (mapa, casa, cômodos, objetos, perguntas, anotar, gaveta, diretório, viagem, acusação errada).
- Consertado: declaração UTF-8 e viewport (faltavam no arquivo; o artefato esconde, o site mostraria); mapa e planta expostos a leitor de tela (role=group); Whitechapel cortado.
- Teclado testado só no pino do mapa (foco + Enter); o resto do teclado não foi percorrido.
- Fica para a estética: abas quebram em duas linhas no celular.

## Pendente
- Imagens pelo Huginn: 2 cortes de casa e 11 retratos, estilo único, expressão neutra (esperando o "pode").

## Revisor DeepSeek (23/11, aprovado por ele)
- Todo caso novo passa pelo DeepSeek V4.1 Flash antes de chegar ao Eduardo: dossiê completo, pede exigências, eliminações e iscas. Custa ~US$ 0,01 por rodada.
- O que ele hesitar ou ler de dois jeitos é buraco nosso. Primeira rodada no Brandt achou dois: a eliminação do Edmund dependia da palavra da Martha (agora: gaveta sem marca de gazua e livro do Morris com uma só chave, sem cópia) e "Mr. B." ambíguo (agora "Mr. Otto Brandt").
- Os traços de raciocínio ficam em studies/alzheimer/tracos-deepseek/ para o Sherlock (decisão dele). O caso da pensão não vai ao DeepSeek até ele jogar.

## Passo 2, motor (decisões de 23/11)
- O jogo sorteia a versão quando o caso abre; o número da versão aparece só na solução.
- Esqueleto mais amplo, com 5 estilos para não repetir o molde: Acesso, Tempo, Meio, Documento, Identidade. Os difíceis cruzam estilos.
- Acesso fica só em casos escritos à mão, como o Brandt: o gerador desse estilo foi barrado pelo filtro da plataforma (2 vezes).
- O motor começa pelo Tempo (horários, álibis, registros neutros). Uma tentativa nesta conversa também foi barrada; retomar num chat novo, com contexto limpo.
- Régua do Eduardo: técnica nomeada pode entrar (um arrombador que usa gazuas); o passo a passo real, não.
- Novo: mostrar qualquer carta da gaveta a qualquer pessoa (inspirado em Chronicles of Crime).
- Todo caso gerado passa pelo verificador (solução única, toda eliminação com fonte neutra) e pelo DeepSeek antes de chegar ao Eduardo.

## Passo 2 feito: motor do Tempo (23/11)
- motor/tempo.py gera o caso "A vitrine da biblioteca" a partir de uma semente: janela pelo livro da casa, cada suspeito declara onde estava, registros neutros (porteiro de clube, camarote de teatro, visitantes de hotel, corridas de cabriolé, telégrafo) confirmam ou derrubam; só um fica sem álibi e estava no jantar. Iscas verdadeiras (lama, vidraça, cautela de penhor) com explicação; objetos de ruído.
- motor/verificar.py lê o texto (não só o modelo): solução única, eliminação por fonte neutra, lugares alcançáveis, sem atalho. Testado com defeitos plantados.
- 5 versões (sementes 11, 22, 33, 44, 55): todas passam; DeepSeek acertou 5 de 5 e achou as iscas. Traços em studies/alzheimer/tracos-deepseek/vitrine-*.
- No jogo: versão sorteada ao abrir, número só na solução; mostrar qualquer carta da gaveta a qualquer pessoa. Testado clicando.
- Limites: v4 e v5 têm o mesmo culpado (Ivo) por acaso das sementes; carta mostrada sem tema dá resposta genérica.
