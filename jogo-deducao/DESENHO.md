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

## Estética, direção aprovada (23/11, para a etapa final)
- Capa: gravura do Doré da cidade ao luar, em sépia e escurecida, atrás do título (prévia em `previa-estetica.html`). Aprovada.
- Tabuleiro: redesenhar o SVG no estilo do mapa de 1888 (`referencias/mapa-1888`): letras espaçadas e inclinadas nos bairros, ruas finas, Tâmisa sépia. Não usar o mapa como foto, porque os pinos somem.
- Cores: manter a paleta atual (papel, sépia, couro). Sem o vermelho e o azul do mapa original. Linhas de trem em couro com tracinhos (cheia ou tracejada); os pinos em vinho (#7a2433, contraste 7,8:1 no papel; sobre as linhas sépia cai para 2,1:1, por isso a borda de papel), com borda de papel: dá para distinguir sem destoar da sépia.
- Casa: fachada em gravura, desenho original só escurecido e em sépia (`referencias/casa-sepia.jpg`, prancha de *Villa and Cottage Architecture*, 1868, domínio público). Pontos vinho nos cômodos, com o nome do cômodo e de quem está lá. Janelas acesas onde há gente. Aprovada ("perfeito", 23/11). Pendente: rótulos no celular (só os pontos, com uma lista embaixo); uma fachada por caso (Huginn); o texto de cada cômodo diz com o que ele se liga, porque a fachada não mostra a disposição.
- Mapa (decisão de 23/11, substitui a do SVG redesenhado): o mapa real do *Bacon's Pocket Atlas of London* (1894, domínio público), com as cores originais, inclusive a moldura e as 4 gravuras de canto (`referencias/bacon-1894-cores.jpg`). Pinos vinho por cima, com rótulos claros e sombra escura. Cuidado: as ferrovias do original são vermelho-escuro, perto do tom dos pinos; conferir se o pino continua achável. Esse mapa cobre só o centro; o atlas tem o mapa-índice de Londres inteira (página n13) e as folhas por região (n15 em diante), no mesmo estilo, para Kensington e o resto.
- Cômodos (23/11, decisão minha, a conferir): clicar no ponto da fachada abre a cena do cômodo, com a gravura de fundo, objetos em vinho e o painel da pessoa (retrato oval, nome, cargo, conversa, assuntos, mostrar carta, "o que há aqui"). Falas e objetos saem do jogo (`dados-previa-brandt.js`, gerado de `londres.html`); nada inventado. Gravuras: escritório, sala e vestíbulo do Edis (1881); cocheira: fundos de "Private Stables for Towns" (Giraud, 1891), com a escada ao quarto do cocheiro; rua usa a fachada. Cozinha sem gravura (as achadas têm gente na cena). Cães do desenho apagados na sala e no vestíbulo, para não confundir a pista do Rex. Textos do Brandt ajustados às gravuras (sala, vestíbulo, rua, escritório); nenhum objeto-pista mudou.
- Escritório gerado e aprovado (23/11, "pra mim tá perfeito"): `referencias/escritorio-gerado.jpg` (Gemini Flash + 2 edições no Pro, em sépia; original e versões em `referencias/gerada/`). Escritório de homem rico; a escrivaninha é do Brandt e a gaveta trancada é a da direita, onde Miss Vale guarda os papéis dele (texto do caso ajustado: cômodo, objetos, fala da Martha, livro do Morris, eliminação do Edmund). Lição: o Flash erra lógica de espaço (dobradiça, lado da gaveta, cofre na chaminé); descrever a disposição parede por parede e corrigir no Pro. Custo do escritório: US$ 0,90.
- Cenas geradas no Gemini dele (23/11), com meus retoques locais, todas em sépia: sala (fumaça do charuto tirada; texto da cortina virou "sob um cortinado de veludo", aprovado), vestíbulo, cozinha (fechadura trocada por ferrolho, para não quebrar a eliminação do Abel), cocheira (cavalos tirados da janela de cima). Rua usa a fachada do Gemini (muro, portão, canteiro); a casa fica com a gravura de 1868. Mapa: o de 1894, escolha dele. Rua gerada à parte fica opcional.
- Jogo montado com a estética (23/11): capa do Doré, mapa do centro (Bacon 1894, escolha dele), fachada com pontos, cenas em gravura, retratos do Rijksmuseum. Para caber no mapa do centro, o Brandt foi de Kensington para Mayfair: Morris em Mount Street, Dr. Sykes em Shepherd Market; o Banco Whitcombe fica na borda leste (Lombard Street está logo fora). DeepSeek rodado de novo: Martha, sem buraco. Comparação de modelos menores: Qwen 3.8 27B acerta; Granite 4.2 8B cai na isca da botina do Abel.
- Versões 2 a 5 do Brandt (23/11): escritas à mão em versoes-brandt/ (versoes.py gera a partir da v1), mesmas cenas e objetos; DeepSeek acertou 4 de 4 (comparar-ds-v*-brandt.json). Ainda fora do jogo: entram depois que ele terminar a v1. Ele não leu o texto, a pedido dele.
