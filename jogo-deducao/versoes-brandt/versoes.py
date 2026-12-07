import json,copy
v1=json.load(open('brandt-v1.json'))
def obj(b,cid,i,txt):
    for c in b['comodos']+b['lugares']:
        if c['id']==cid: c['objetos'][i][1]=txt; return
    raise KeyError(cid)
def lug(b,lid): return next(l for l in b['lugares'] if l['id']==lid)
def com(b,cid): return next(c for c in b['comodos'] if c['id']==cid)
def arq(b,chave,x):
    for a in b['arquivo']:
        if chave in a['k']: a['x']=x; return
    raise KeyError(chave)
P=lambda b,p:b['pessoas'][p]
OUT={}

# ---------- v2: Edmund ----------
b=copy.deepcopy(v1); F=lambda p:P(b,p)['falas']
P(b,'Martha')['abre']="Cheguei às oito, como todos os dias; a Mrs. Pratt já tinha aberto a casa e encontrado isto. Estou tentando pôr ordem nos papéis de Mr. Brandt."
F('Martha')['chave']="Da frente, não. Mrs. Pratt abre a casa às seis e meia, e eu chego às oito. Nunca precisei de chave."
F('Martha')['cofre']="Fui eu que anotei a combinação nova, a pedido de Mr. Brandt. Está no caderno da gaveta."
F('Martha')['gaveta']="A gaveta dos papéis? Fica trancada; tenho uma chave. A outra, ao que sei, é de Mr. Brandt."
F('Edmund')['chave']="Tenho a chave da frente. Meu tio mandou fazer as cópias em fevereiro, no Morris, o serralheiro."
F('Edmund')['cofre']="Combinação? Nunca soube nem da antiga. Meu tio não me conta essas coisas."
F('Edmund')['gaveta']="A gaveta da secretária? Nunca mexi ali."
F('Hilda')['chave']="Tenho uma, sim. O patrão mandou fazer em fevereiro, para eu abrir a casa cedo, antes da Miss Vale."
F('Morris')['chave']="Duas cópias da chave da frente, em 20 de fevereiro, a pedido de Mr. Brandt: uma para o sobrinho, uma para a cozinheira. Da cocheira e do portão, nada novo."
F('Morris')['gaveta']="A gaveta da direita? Troquei a fechadura em 1881, duas chaves, entregues a Mr. Brandt. E em janeiro deste ano o sobrinho dele veio aqui com uma delas e pediu uma cópia, dizendo que era a pedido do tio. Fiz."
obj(b,'morris',0,"20 de fevereiro. Mr. O. Brandt, Acacia Road, 41: duas cópias da chave da frente, entregues a Mr. E. Brandt e Mrs. H. Pratt. Mais abaixo, de 1881: fechadura nova na gaveta da direita da escrivaninha do escritório, duas chaves, entregues em mão. E de 9 de janeiro deste ano: cópia da chave da mesma gaveta, a pedido de Mr. E. Brandt, que trouxe o original.")
P(b,'Norris')['falas']={"testamento":"O envelope guardava o novo testamento de Mr. Brandt, assinado em fevereiro. Por ordem dele, só eu e a secretária sabíamos do documento.","dinheiro":"No testamento anterior, Miss Vale recebia mil libras. No novo, nada. Mr. Brandt ia contar a ela na volta."}
F('Hilda')['lama']="A lama foi o Abel. Abri o ferrolho dos fundos às sete e ele entrou para o chá, como todo dia."
b['elimina']={
 "Martha":{"m":"Sabia a combinação, porque ela mesma a anotou, e perdia as mil libras do testamento. Mas não tem chave da frente: o serralheiro fez só duas cópias, para Mr. Edmund e Mrs. Pratt, e ela chega às oito, quando a casa já está aberta.","f":"Morris & Filho · Miss Vale · Mrs. Pratt"},
 "Hilda":{"m":"Tem a chave, mas Rex não a conhece: foi contratada em janeiro, e o cachorro ladra para criados novos durante meses. Mrs. Hartley, acordada a noite toda, não ouviu latido.","f":"Dr. Sykes · Yard: ficha · Mrs. Pratt · Mrs. Hartley"},
 "Abel":{"m":"Não tem a chave da frente: as cópias foram só duas, para Mr. Edmund e Mrs. Pratt. A lama e as botinas 42 são dele, das sete da manhã.","f":"Morris & Filho · Mrs. Pratt · Abel"},
 "Edmund":{"m":"Tem a chave da frente, e Rex o conhece desde filhote. A combinação estava no caderno da gaveta trancada, sem marca de gazua; ele mandou copiar a chave dessa gaveta em janeiro e disse que nunca mexeu ali. Devia 300 libras ao Whitcombe.","f":"Morris & Filho · Escritório: o caderno · Mr. Edmund · Banco Whitcombe · Dr. Sykes"}}
b['culpado']="Edmund"; OUT['v2']=b

# ---------- v3: Hilda ----------
b=copy.deepcopy(v1); F=lambda p:P(b,p)['falas']
P(b,'Martha')['cargo']="secretária, contratada em janeiro"
P(b,'Hilda')['cargo']="cozinheira, há doze anos na casa"
arq(b,'martha',"Miss Martha Vale, 31 anos, solteira, mora em Carmel Street. Contratada em 8 de janeiro deste ano, por anúncio no Times.")
arq(b,'hilda',"Mrs. Hilda Pratt, 48 anos, viúva. Cozinheira da casa desde 1876.")
F('Martha')['chave']="Não tenho a da frente. Chego às oito e a Mrs. Pratt já abriu."
F('Martha')['cachorro']="Rex? Ladra para mim todas as manhãs. Estou aqui só desde janeiro."
F('Martha')['cofre']="Anotei a combinação nova no caderno, a pedido de Mr. Brandt. Mais ninguém viu."
F('Martha')['gaveta']="A chave da gaveta? Não levo para casa. Deixo à noite no gancho da cozinha, junto com as outras, como o patrão mandou."
F('Hilda')['chave']="Tenho a da frente, claro. O patrão mandou fazer em fevereiro."
F('Hilda')['cachorro']="Rex come da minha mão desde filhote. Doze anos nesta casa, senhor."
F('Hilda')['gaveta']="Os ganchos da cozinha? Ficam as chaves da adega, da despensa, essas coisas. Não reparo nelas."
F('Hilda')['cofre']="Nunca vi aquele cofre aberto antes de hoje. Nem sei o que tinha dentro."
F('Edmund')['cachorro']="Esse bicho ladra para mim desde que voltei de Bombaim, em dezembro. Nunca tinha me visto."
F('Edmund')['noite']="Segunda não vim; jantei no clube e dormi em casa. Estive aqui no domingo."
F('Edmund')['charuto']="É meu, de domingo. Meu tio detesta, por isso fumo na sala."
F('Edmund')['guarda-chuva']="Esqueci no domingo, com a pressa."
F('Hilda')['noite']="Segunda não teve jantar, com o patrão viajando. Arrumei a cozinha e saí às nove, pela frente. Tranquei com a minha chave."
F('Hilda')['luva']="É minha. Perdi segunda à noite, saindo com aquela chuva."
F('Sykes')['cachorro']="Rex aceita sem ladrar quem convive na casa há mais de um ano. Com estranhos, criados novos e parentes que ele nunca viu, ladra até se acostumar, o que leva meses."
arq(b,'edmund',"Mr. Edmund Brandt, 29 anos, sobrinho e único parente vivo de Mr. Otto Brandt. Chegou de Bombaim em dezembro, depois de oito anos fora. Sem antecedentes.")
F('Martha')['caderno']="É onde anoto os recados de Mr. Brandt. A combinação nova também está ali."
com(b,'cozinha')['texto']="O fogão a carvão ainda está quente. Junto dele, uma fileira de ganchos com chaves pequenas. A porta dos fundos dá para o quintal e para a cocheira."
F('Morris')['chave']="Duas cópias da chave da frente, em 20 de fevereiro, a pedido de Mr. Brandt: uma para o sobrinho, uma para a cozinheira. Da cocheira e do portão, nada novo."
obj(b,'morris',0,"20 de fevereiro. Mr. O. Brandt, Acacia Road, 41: duas cópias da chave da frente, entregues a Mr. E. Brandt e Mrs. H. Pratt. Mais abaixo, de 1881: fechadura nova na gaveta da direita da escrivaninha do escritório, uma só chave, entregue em mão; cópia, nenhuma.")
P(b,'Norris')['falas']={"testamento":"O envelope guardava o novo testamento de Mr. Brandt, assinado em fevereiro. Só eu e ele sabíamos.","dinheiro":"No novo, Mr. Brandt deixa tudo ao sobrinho. A cozinheira, que no anterior recebia duzentas libras, não recebe nada. Ela não sabia."}
b['elimina']={
 "Martha":{"m":"Sabia a combinação, mas não tem chave da frente, e Rex ladra para ela todas as manhãs: está na casa só desde janeiro.","f":"Morris & Filho · Dr. Sykes · Yard: ficha · Miss Vale"},
 "Edmund":{"m":"Tem a chave e uma dívida, mas Rex não o conhece: voltou de Bombaim em dezembro, e o cachorro ladra para ele. Mrs. Hartley não ouviu latido.","f":"Yard: ficha · Dr. Sykes · Mrs. Hartley · Mr. Edmund"},
 "Abel":{"m":"Não tem a chave da frente: as cópias foram para Mr. Edmund e Mrs. Pratt. A lama e as botinas são dele, das sete.","f":"Morris & Filho · Mrs. Pratt · Abel"},
 "Hilda":{"m":"Tem a chave da frente, e Rex a conhece há doze anos. A chave da gaveta do caderno passa a noite nos ganchos da cozinha, que é dela.","f":"Morris & Filho · Yard: ficha · Miss Vale · Cozinha"}}
b['culpado']="Hilda"; OUT['v3']=b

# ---------- v4: Abel ----------
b=copy.deepcopy(v1); F=lambda p:P(b,p)['falas']
P(b,'Martha')['abre']="Voltei de Brighton no primeiro trem, quando chegou o telegrama do inspetor. Estou tentando pôr ordem nos papéis de Mr. Brandt."
F('Martha')['noite']="Estava em Brighton com Mr. Brandt, no Grand Hotel, desde segunda à tarde. Ele precisava ditar cartas."
F('Martha')['cofre']="Anotei a combinação nova no caderno e numa folha que lacrei para Mr. Norris, por ordem do patrão. Quem levou o envelope foi o Abel, no dia 2."
F('Martha')['gaveta']="A chave da gaveta? Levei comigo para Brighton. Está aqui no meu bolso."
F('Martha')['chave']="Da frente, não. A Mrs. Pratt abre a casa cedo, e eu chego às oito."
F('Abel')['chave']="Tenho a da frente desde fevereiro, para entrar com as malas do patrão. E a da cocheira e do portão."
F('Abel')['cofre']="Isso é assunto do patrão. Eu só levo e trago."
obj(b,'escritorio',2,"Na letra de Miss Vale: \"1º de março. Combinação do cofre trocada a pedido de Mr. Otto Brandt. Anotada aqui e numa folha lacrada para Mr. Norris.\"")
F('Abel')['envelope']="Levei um envelope ao advogado no dia 2, sim. Fechado, como me deram."
F('Morris')['chave']="Três cópias da chave da frente, em 20 de fevereiro, a pedido de Mr. Brandt: uma para o sobrinho, uma para a cozinheira, uma para o cocheiro."
obj(b,'morris',0,"20 de fevereiro. Mr. O. Brandt, Acacia Road, 41: três cópias da chave da frente, entregues a Mr. E. Brandt, Mrs. H. Pratt e Abel Rook. Mais abaixo, de 1881: fechadura nova na gaveta da direita da escrivaninha do escritório, uma só chave, entregue em mão; cópia, nenhuma.")
F('Morris')['gaveta']="A gaveta da direita? Troquei a fechadura em 1881. Uma chave só, e cópia nunca fiz."
P(b,'Norris')['falas']={"testamento":"O testamento novo, Mr. Brandt guardou no cofre. Comigo ficou outra coisa: a combinação, num envelope lacrado.","envelope":"O cocheiro me trouxe o envelope no dia 2. O lacre chegou partido e colado de novo; anotei no registro e avisei Mr. Brandt por carta."}
obj(b,'norris',0,"2 de março. Recebido de Acacia Road, pelo cocheiro: envelope de Miss Vale com a combinação do cofre. Lacre partido e recolado. Comunicado ao cliente.")
lug(b,'norris')['objetos'][0][0]="O registro de recebimentos"; lug(b,'norris')['objetos'][0][2]="envelope"
obj(b,'brighton',0,"CONFIRMAMOS MR OTTO BRANDT E MISS MARTHA VALE HOSPEDADOS DESDE TARDE DE SEGUNDA 12 PT NENHUM DEIXOU O HOTEL ANTES DO TREM DAS SETE DE HOJE PT GRAND HOTEL")
lug(b,'brighton')['objetos'][0].append("noite") if len(lug(b,'brighton')['objetos'][0])==2 else None
F('Abel')['lama']="A lama é minha, sim. Fui tomar chá na cozinha às sete, como sempre."
b['elimina']={
 "Martha":{"m":"Sabia a combinação e tem a chave da gaveta, mas passou a noite em Brighton, no Grand Hotel, com Mr. Brandt. O hotel confirma.","f":"Telegrama do Grand Hotel · Miss Vale"},
 "Edmund":{"m":"Tem a chave e Rex o conhece, mas a combinação estava no caderno da gaveta trancada, sem marca de gazua, e a única chave foi para Brighton no bolso de Miss Vale. A outra cópia escrita estava com o advogado.","f":"Escritório: o caderno e a gaveta · Morris & Filho · Miss Vale · Mr. Norris"},
 "Hilda":{"m":"Tem a chave, mas Rex não a conhece: foi contratada em janeiro. Mrs. Hartley não ouviu latido.","f":"Dr. Sykes · Yard: ficha · Mrs. Hartley"},
 "Abel":{"m":"Tem a chave da frente desde fevereiro, e Rex come da mão dele. Foi ele quem levou ao advogado o envelope com a combinação, e o lacre chegou partido e recolado. Disse que o entregou fechado, como recebeu.","f":"Morris & Filho · Mr. Norris · Miss Vale · Abel"}}
b['culpado']="Abel"; OUT['v4']=b

# ---------- v5: Martha, por outro caminho ----------
b=copy.deepcopy(v1); F=lambda p:P(b,p)['falas']
P(b,'Edmund')['abre']="Voltei de Brighton agora de manhã, com o telegrama. Espero que não estejam pensando o que eu acho que estão pensando."
F('Edmund')['noite']="Jantei aqui no domingo e fui para Brighton na segunda à tarde, com meu tio. Dormimos no Grand Hotel."
F('Edmund')['charuto']="É meu, de domingo. Meu tio detesta, por isso fumo na sala."
F('Edmund')['guarda-chuva']="Esqueci no domingo. Choveu a semana toda."
F('Hilda')['noite']="Servi o jantar do patrão no domingo; segunda ele já tinha ido. Saí às nove, pela frente, e tranquei com a minha chave."
obj(b,'brighton',0,"CONFIRMAMOS MR OTTO BRANDT E SOBRINHO MR EDMUND BRANDT HOSPEDADOS DESDE TARDE DE SEGUNDA 12 PT NENHUM DEIXOU O HOTEL ANTES DO TREM DAS SETE DE HOJE PT GRAND HOTEL")
F('Martha')['gaveta']="A gaveta dos papéis? A chave fica comigo, sempre. Mr. Brandt nunca a usa."
F('Martha')['cofre']="De cofre eu não sei nada. Isso é assunto de Mr. Brandt."
F('Morris')['gaveta']="A gaveta da direita? Troquei a fechadura em 1881. Uma chave só. Em fevereiro Miss Vale veio aqui saber se eu podia fazer a fechadura do cofre. Disse que cofre não é comigo."
P(b,'Norris')['falas']={"testamento":"O envelope guardava o novo testamento de Mr. Brandt, assinado em fevereiro. Quem datilografou foi a secretária.","dinheiro":"No anterior, Miss Vale recebia mil libras. No novo, nada."}
lug(b,'whitcombe')['objetos'][0][1]="Empréstimo de 300 libras em atraso desde dezembro. O gerente anota: \"quitado ontem, segunda, às dez da manhã, por Mr. E. Brandt, em notas\"."
b['elimina']={
 "Edmund":{"m":"Tem a chave e Rex o conhece, mas passou a noite em Brighton com o tio; o hotel confirma. O charuto e o guarda-chuva são de domingo. A dívida foi paga na manhã de segunda, antes do roubo.","f":"Telegrama do Grand Hotel · Mr. Edmund · Mrs. Pratt · Banco Whitcombe"},
 "Hilda":{"m":"Tem a chave, mas Rex não a conhece: contratada em janeiro. Mrs. Hartley não ouviu latido.","f":"Dr. Sykes · Yard: ficha · Mrs. Hartley"},
 "Abel":{"m":"Não tem a chave da frente. A lama e as botinas são das sete.","f":"Morris & Filho · Mrs. Pratt · Abel"},
 "Martha":{"m":"Tem a chave da frente, Rex a conhece há três anos, e a combinação estava no caderno, com a letra dela, na gaveta cuja única chave é dela. Disse que de cofre não sabia nada. Perdia mil libras no testamento que ela mesma datilografou.","f":"Morris & Filho · Escritório: o caderno · Mr. Norris · Miss Vale"}}
b['culpado']="Martha"; OUT['v5']=b

for k,v in OUT.items(): json.dump(v,open(f'brandt-{k}.json','w'),ensure_ascii=False,indent=1)
print("ok",list(OUT))
