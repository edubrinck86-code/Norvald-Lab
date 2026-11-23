"""Motor do estilo Tempo: gera, a partir de uma semente, um caso no formato de CASOS (londres.html).

Crime: um objeto de valor some de uma vitrine entre duas anotações do livro da casa (a janela).
Exigências do culpado: (1) não tem álibi para a janela inteira; (2) estava no jantar, único momento
em que o anfitrião contou que o objeto estava na casa. Cada álibi é confirmado ou derrubado por um
registro neutro (livro de porteiro, bilheteria, livro de visitantes, livro de cocheiro, telégrafo).
O modelo lógico vai junto (`_modelo`) para o verificador conferir texto contra lógica.
"""
import json, random, sys

def de(o): return ("da " if o.startswith("a ") else "do ") + o.split(" ", 1)[1]

def hm(m): return f"{m//60:02d}:{m%60:02d}"

OBJETOS = [("a miniatura de esmalte", "miniatura", "Uma miniatura de esmalte, retrato da avó do anfitrião, com moldura de pérolas"),
           ("o broche de safiras", "broche", "Um broche de safiras do Ceilão, herança de família"),
           ("o relógio Breguet", "relogio", "Um relógio de bolso Breguet, de ouro, com repetição de minutos"),
           ("a caixa de rapé com brasão", "rape", "Uma caixa de rapé de prata dourada com o brasão de um duque"),
           ("o camafeu florentino", "camafeu", "Um camafeu florentino de sardônica, do século XVI")]
ANFITRIOES = [("Sir Reginald Ashcombe", "Cadogan Square, 9"), ("Mr. Lionel Fairfax", "Eaton Place, 22"),
              ("Colonel Hugh Merriman", "Grosvenor Street, 15"), ("Mr. Ambrose Pell", "Portman Square, 3")]
# (id, nome, cargo, silhueta)
GENTE = [("Clara", "Miss Clara Wynn", "sobrinha do anfitrião", ["coque", "gola"]),
         ("Basil", "Mr. Basil Thorpe", "sócio do anfitrião", ["cartola", "bigode", "gravata"]),
         ("Ivo", "Mr. Ivo Dunmore", "secretário da casa", ["coco", "oculos"]),
         ("Hale", "Dr. Owen Hale", "médico da família", ["cartola", "oculos", "barba"]),
         ("Rupert", "Captain Rupert Sloane", "amigo do clube", ["cartola", "bigode"]),
         ("Agatha", "Mrs. Agatha Lowe", "irmã da falecida esposa", ["viuva", "rendas"]),
         ("Felix", "Mr. Felix Crowe", "pintor do retrato da família", ["bone", "barba", "lenco"]),
         ("Edith", "Miss Edith Marsh", "governanta dos sobrinhos", ["touca", "gola"])]

# Lugares de registro. Cada um: nome, chaves do diretório, endereço, x, y, texto, pessoa-funcionário,
# objeto (título, função que escreve o registro com o intervalo de presença) e a frase do álibi.
REGISTROS = {
 "clube": dict(nome="Clube Athenaeum", k=["athenaeum", "clube"], end="Athenaeum Club · Pall Mall, 107", x=455, y=360,
   texto="Um saguão de colunas e silêncio de biblioteca. O porteiro guarda o livro de entradas sobre o balcão.",
   func=("Porter", "Mr. Jenkins", "porteiro do Athenaeum", ["bone", "bigode"]),
   obj="O livro do porteiro", reg=lambda n, a, b: f"Na noite de ontem, à mão do porteiro: {n}: presente das {a} às {b}. Sem outra saída anotada.",
   diz=lambda a, b: f"Fui do jantar para o Athenaeum, o clube, em Pall Mall. Fiquei lá jogando whist até as {b}."),
 "teatro": dict(nome="Teatro Lyceum", k=["lyceum", "teatro"], end="Lyceum Theatre · Wellington Street, Strand", x=520, y=330,
   texto="O saguão vermelho e dourado ainda cheira a gás. Na bilheteria, o caixa folheia o livro de camarotes.",
   func=("Caixa", "Mr. Tobias Reed", "caixa da bilheteria do Lyceum", ["coco", "oculos"]),
   obj="O livro de camarotes", reg=lambda n, a, b: f"Ontem, Fausto. Camarote 6, em nome de {n}. O lanterninha marca à margem: {n}: presente das {a} às {b}. O porteiro da entrada do teatro anota quem sai durante a récita: nenhuma outra saída nesse nome.",
   diz=lambda a, b: f"Fui ao Lyceum, o teatro, ver o Fausto. Tinha camarote. Saí quando acabou, perto das {b}."),
 "hotel": dict(nome="Langham Hotel", k=["langham", "hotel"], end="Langham Hotel · Portland Place, 1c", x=430, y=230,
   texto="Um saguão de espelhos, palmeiras em vasos e carregadores de libré. O recepcionista mantém o livro de visitantes.",
   func=("Recep", "Mr. Cyril Booth", "recepcionista do Langham", ["gravata", "bigode"]),
   obj="O livro de visitantes", reg=lambda n, a, b: f"Ontem à noite. Visitante para o apartamento 14 (Mr. e Mrs. Delacroix, de Paris): {n}: presente das {a} às {b}, assinado na entrada e na saída. O hotel tem uma só porta para a rua, a da recepção.",
   diz=lambda a, b: f"Fui visitar uns amigos de Paris hospedados no Langham, o hotel de Portland Place. Fiquei até as {b}."),
 "cocheiro": dict(nome="Ponto de cabriolés", k=["ponto", "cabriol", "cocheiro"], end="Ponto de cabriolés de Sloane Square · livro do capataz", x=250, y=380,
   texto="Uma fila de cabriolés sob a garoa e um abrigo de madeira onde o capataz anota as corridas contratadas por hora.",
   func=("Capataz", "Mr. Ned Barrow", "capataz do ponto de Sloane Square", ["bone", "barba", "lenco"]),
   obj="O livro de corridas", reg=lambda n, a, b: f"Ontem. Corrida por hora, cabriolé 31, contratada em nome de {n}, ao Hospital St. George e de volta. O cocheiro esperou à porta do hospital e trouxe o mesmo passageiro. Anexo, o bilhete do porteiro do hospital, com entrada e saída: {n}: presente das {a} às {b}, entre o cabriolé e a enfermaria.",
   diz=lambda a, b: f"Contratei um cabriolé por hora no ponto de Sloane Square e fui ao Hospital St. George ver um doente. Voltei pelas {b}."),
 "telegrafo": dict(nome="Telégrafo de Charing Cross", k=["telégrafo", "telegrafo", "charing"], end="Posto central de telégrafo · Charing Cross", x=500, y=395,
   texto="Um salão de balcões numerados e o tique-taque dos aparelhos. O chefe de turno guarda o livro de serviço noturno.",
   func=("Chefe", "Mr. Silas Moon", "chefe do turno da noite", ["coco", "bigode"]),
   obj="O livro de serviço noturno", reg=lambda n, a, b: f"Ontem. Telegrama urgente para Bombaim; o remetente aguardou a resposta no balcão 3, à vista do chefe de turno: {n}: presente das {a} às {b}, sem deixar o salão.",
   diz=lambda a, b: f"Passei a noite no telégrafo de Charing Cross, esperando resposta de Bombaim. Saí às {b}."),
}

ISCAS = [
 dict(id="lama", sala="fumar", obj=("O tapete", "Pegadas de lama seca, de botina grande, do jardim até a lareira."),
      expl=("Cook", "lama", "A lama? Foi o jardineiro, que trouxe lenha para a lareira do salão de fumar às sete, antes do jantar. Eu mesma mandei.")),
 dict(id="vidro", sala="jardim", obj=("A vidraça", "Um vidro quebrado na porta do jardim de inverno. Os cacos estão do lado de dentro."),
      expl=("Mordomo", "vidro", "O vidro? A criada quebrou com a escada às sete e dez, antes do jantar. Está no livro da casa, e o vidraceiro vem amanhã.")),
 dict(id="penhor", sala="vest", obj=("Uma cautela no cabideiro", "Uma cautela de penhor no bolso de um sobretudo: \"Attenborough, penhorista, Fleet Street, 193\"."),
      expl=None),  # explicada pelo livro do penhorista (lugar próprio)
]
RUIDO = [("Um corvo empalhado", "Sobre a estante, um corvo com plaqueta de latão: presente de um cliente de Baltimore, 1849."),
         ("O relógio de pêndulo", "Parado às três e vinte. A corda acabou: a chave está no gancho, coberta de pó."),
         ("Um globo terrestre", "Um globo de 1860. A Índia está gasta de tanto dedo."),
         ("O piano", "Fechado. Sobre ele, a partitura de uma valsa de Strauss."),
         ("Um gato cinzento", "Dorme numa almofada e não se digna a abrir os olhos."),
         ("Um vaso chinês", "Azul e branco, com uma rachadura antiga, colada com cuidado.")]

def gerar(seed):
    R = random.Random(seed)
    obj, tema, obj_desc = R.choice(OBJETOS)
    host, endereco = R.choice(ANFITRIOES)
    sus = R.sample(GENTE, 5)
    ids = [s[0] for s in sus]
    culpado, A, B, C, E = ids  # culpado, A e B jantaram com álibi confirmado; C não jantou e não tem álibi; E não jantou e tem álibi
    tipos = R.sample(list(REGISTROS), 4)  # culpado, A, B, E
    ini = R.choice([20*60+30, 20*60+45, 21*60])
    fim = ini + R.choice([90, 105, 120])
    pessoas, lugares, modelo = {}, [], {"janela": [ini, fim], "culpado": culpado, "suspeitos": {}}
    hostid = "Host"
    pessoas[hostid] = dict(nome=host, cargo="o dono da casa", sil={"a": ["cartola", "bigode", "gravata"]},
        abre=f"Em quarenta anos, nunca entrou ladrão nesta casa. E logo {obj}!",
        falas={"noite": f"Jantamos às sete e meia; os convidados saíram às oito em ponto. Eu fui deitar cedo, com a enxaqueca.",
               "jantar": f"Fui eu mesmo buscar {obj} no Banco Coutts, às quatro, sozinho, e só falei dela na sobremesa, para fazer surpresa. Não escrevi a ninguém nem contei aos criados; a única anotação é a da agenda, que anda no meu colete.",
               "agenda": "A agenda não sai do meu colete. Pode ler.",
               tema: f"{obj_desc}. Mostrei na sobremesa e depois mandei pô-la na vitrine da biblioteca."})
    pessoas["Mordomo"] = dict(nome="Mr. Gideon Platt", cargo="mordomo, há vinte anos na casa", sil={"a": ["gravata", "oculos"]},
        abre="Está tudo no livro da casa, senhor. Anoto cada ronda desde 1868.",
        falas={"noite": f"Fiz a ronda das {hm(ini)} e a das {hm(fim)}, como manda o livro. A porta do jardim fica aberta até as onze, por ordem do patrão, para o ar da estufa.",
               "agenda": "O patrão leva a agenda no bolso do colete, dia e noite. Nunca a vi largada pela casa.",
               "jantar": "Servi à mesa. Eram quatro, contando o patrão: os nomes estão no cartão de lugares, que ficou na sala de jantar."})
    pessoas["Cook"] = dict(nome="Mrs. Nora Begg", cargo="cozinheira", sil={"a": ["touca", "avental"]},
        abre="Não saí da cozinha a noite inteira, senhor, com a louça do jantar.",
        falas={"noite": "Lavei a louça até tarde. Daqui não se vê a biblioteca.", "jantar": "Jantar para quatro. Sopa de tartaruga, linguado e pudim."})
    regobjs = {}
    def lugar_reg(sid, tipo, confirma):
        rg = REGISTROS[tipo]
        nome = dict(sus_by[sid])["nome"]
        viagem = R.choice([15, 20, 25])
        # 23/11: o DeepSeek pegou um convidado registrado às 20:05 longe da casa, com o jantar terminando às 20:00
        # e 25 min de viagem. A chegada ao registro não pode vir antes de 20:00 + viagem.
        cedo = 20 * 60 + viagem
        if confirma:
            a = max(cedo, ini - R.choice([0, 5, 10])); b = fim + R.choice([25, 40, 55, 70])
            dito = rg["diz"](hm(a), hm(b))
        else:
            a = max(cedo, ini - R.choice([0, 5, 10])); b = ini + R.choice([15, 20, 25, 30])
            dito = rg["diz"](hm(a), hm(fim + R.choice([45, 60, 75])))
        fid = rg["func"][0] + tipo
        pessoas[fid] = dict(nome=rg["func"][1], cargo=rg["func"][2], sil={"a": rg["func"][3]},
            abre="Tudo o que passa por aqui fica no livro, senhor.",
            falas={"noite": "Ontem à noite? Está no livro. Eu só anoto; não confio na memória."})
        lugares.append(dict(id=tipo, nome=rg["nome"], x=rg["x"], y=rg["y"], k=rg["k"], end=rg["end"], pessoa=fid, texto=rg["texto"] + f" Na porta, a tabela dos cabriolés: daqui a {endereco.split(',')[0]}, {viagem} minutos.",
                            objetos=[[rg["obj"], rg["reg"](nome, hm(a), hm(b))]]))
        regobjs[sid] = (tipo, hm(a), hm(b))
        return dito
    sus_by = {s[0]: {"nome": s[1], "cargo": s[2], "sil": s[3]} for s in sus}
    sus_by = {k: list(v.items()) for k, v in sus_by.items()}
    N = lambda sid: dict(sus_by[sid])["nome"]
    for sid, papel in zip(ids, ["culpado", "A", "B", "C", "E"]):
        d = dict(sus_by[sid]); jantou = papel in ("culpado", "A", "B")
        # 23/11: o DeepSeek leu "sozinho" dito por mulher como pista escondida. Concordância vira isca falsa.
        fem = d["nome"].startswith(("Miss", "Mrs"))
        o_a = "a" if fem else "o"
        if papel == "C":
            noite = R.choice([f"Fiquei em casa, em Flood Street, lendo. Sozinh{o_a}; a criada tem folga às segundas.",
                              "Fiquei nos meus aposentos em Jermyn Street. Ninguém me viu, se é o que quer saber."])
            alibi = "nenhum"
        else:
            tipo = tipos[["culpado", "A", "B", "E"].index(papel)]
            noite = lugar_reg(sid, tipo, papel != "culpado")
            alibi = "derruba" if papel == "culpado" else "confirma"
        jf = (f"Jantei com {host}, sim; saí às oito, com os outros. Na sobremesa ele nos mostrou {obj}." if jantou
              else R.choice([f"Não fui convidad{o_a} ontem. Só soube do jantar hoje, pelo inspetor.", f"Ontem não jantei aqui. Estava indispost{o_a}, e mandei um bilhete pela manhã."]))
        tf = (f"Vi na sobremesa, como todos à mesa. Uma peça linda." if jantou else f"Nem sabia que {obj} estava fora do banco. Ele nunca a tira de lá.")
        cargo = d["cargo"]
        pessoas[sid] = dict(nome=d["nome"], cargo=cargo, sil={"a": d["sil"]},
                            abre=R.choice(["O inspetor mandou chamar todos nós. Espero que seja rápido.", "Que coisa terrível. Pergunte o que quiser.",
                                           "Já disse tudo ao inspetor, mas repito, se for preciso.", "Isto é um insulto, mas vou responder."]),
                            falas={"noite": noite, "jantar": jf, tema: tf})
        modelo["suspeitos"][sid] = {"jantou": jantou, "alibi": alibi, "registro": regobjs.get(sid)}
    # quem fica em que cômodo (só os suspeitos e criados; o anfitrião na biblioteca)
    salas = ["visitas", "escritorio", "fumar", "jardim", "hospedes"]
    R.shuffle(salas)
    onde = dict(zip(salas, ids))
    diners = [N(x) for x in (culpado, A, B)]; R.shuffle(diners)
    iscas = R.sample(ISCAS, 2)
    ruido = R.sample(RUIDO, 4)
    COM = {
     "rua": dict(nome=endereco.split(",")[0], x=20, y=20, w=820, h=74, texto=f"Uma praça de casas altas, de tijolo vermelho e grades pretas. O lampião em frente ao número {endereco.split(', ')[1]} ainda está aceso.", objetos=[["O portão", "Destrancado. Dá para o jardim, que contorna a casa até a porta do jardim de inverno."]]),
     "vest": dict(nome="Vestíbulo", x=20, y=110, w=200, h=170, pessoa="Mordomo", texto="Piso xadrez, um cabideiro e a escada de mogno.", objetos=[]),
     "visitas": dict(nome="Sala de visitas", x=230, y=110, w=200, h=170, texto="Poltronas de chintz e o retrato da falecida esposa do anfitrião.", objetos=[]),
     "biblioteca": dict(nome="Biblioteca", x=440, y=110, w=200, h=170, pessoa=hostid, texto="Estantes até o teto, uma lareira apagada e, entre as janelas, uma vitrine de vidro com porta de correr, sem fechadura.",
        objetos=[["A vitrine", f"A porta de correr está fechada. Na almofada de veludo, a marca de onde estava {obj}. Nenhum vidro quebrado."],
                 ["O livro da casa", f"Na letra do mordomo, ontem: \"{hm(ini)}: ronda; {obj} na vitrine. {hm(fim)}: ronda; a vitrine vazia, dei o alarme.\""],
                 ["A agenda do anfitrião", f"Ele a tira do bolso do colete para você ler. Ontem: \"Coutts, às 4, buscar {obj.split(' ',1)[1]}. Não dizer a ninguém antes da sobremesa.\" É a única anotação sobre a joia."]]),
     "escritorio": dict(nome="Escritório", x=650, y=110, w=190, h=170, texto="Uma escrivaninha arrumada, pilhas de cartas e um tinteiro seco.", objetos=[]),
     "jantar": dict(nome="Sala de jantar", x=20, y=290, w=200, h=170, pessoa="Cook", texto="A mesa ainda está posta para quatro, com as migalhas do pudim.",
        objetos=[["O cartão de lugares", f"Na letra do anfitrião: \"Segunda-feira. Cabeceira: eu. À direita: {diners[0]}. À esquerda: {diners[1]}. Em frente: {diners[2]}.\""]]),
     "fumar": dict(nome="Salão de fumar", x=230, y=290, w=200, h=170, texto="Poltronas de couro e cheiro de tabaco velho.", objetos=[]),
     "jardim": dict(nome="Jardim de inverno", x=440, y=290, w=200, h=170, texto="Samambaias, palmeiras e uma porta de vidro para o jardim, por onde se chega à praça.", objetos=[]),
     "hospedes": dict(nome="Sala de bilhar", x=650, y=290, w=190, h=170, texto="Uma mesa de bilhar coberta com um pano verde e os tacos na parede.", objetos=[]),
    }
    for sala, sid in onde.items(): COM[sala]["pessoa"] = sid
    for isca in iscas:
        o = list(isca["obj"]) + [isca["id"]]
        COM[isca["sala"]]["objetos"].append(o)
        if isca["expl"]:
            pid, t, x = isca["expl"]; pessoas[pid]["falas"][t] = x
        else:
            dono = R.choice([C, E, A])
            COM["vest"]["objetos"][-1][1] += f" O sobretudo é de {N(dono)}."
            pessoas[dono]["falas"]["penhor"] = "A cautela? É do meu relógio de prata. Coisa antiga, e não é da conta de ninguém."
            lugares.append(dict(id="penhor", nome="Attenborough", x=600, y=300, k=["attenborough", "penhor"], end="Attenborough, penhorista · Fleet Street, 193", pessoa=None,
                texto="Um balcão alto, grades nas janelas e prateleiras de relógios e castiçais com etiqueta.",
                objetos=[["O livro de penhores", f"Agosto passado: um relógio de prata, de bolso, em nome de {N(dono)}. Desde então, nada novo nesse nome."]]))
            modelo["isca_penhor"] = dono
    vagas = ["visitas", "escritorio", "fumar", "jardim", "hospedes", "rua"]
    for (t, x), sala in zip(ruido, R.sample(vagas, 4)): COM[sala]["objetos"].append([t, x])
    for c in COM.values():
        if not c["objetos"]: c["objetos"].append(["A janela", "Dá para a praça, embaçada da garoa."])
    comodos = [dict(id=k, **v) for k, v in COM.items()]
    for c in comodos: c.setdefault("pessoa", None)
    lugares = [dict(id="casa", nome=endereco, x=300, y=330, casa=True), dict(id="yard", nome="Scotland Yard", x=540, y=430, yard=True),
               dict(id="banco", nome="Banco Coutts", x=560, y=360, k=["coutts", "banco"], end="Coutts & Co., banqueiros · Strand, 59", pessoa=None,
                    texto="Um salão de mármore. O caixa-chefe consulta o livro do cofre.",
                    objetos=[["O livro do cofre", f"Ontem, às 16:05: {obj} retirada do cofre pelo próprio {host}, em mão."]])] + lugares
    arquivo = [dict(k=[x.lower() for x in N(s).replace(".", "").split()[1:]], t="Ficha", x=f"{N(s)}, {dict(sus_by[s])['cargo']}. Sem antecedentes.") for s in ids]
    arquivo.append(dict(k=["seguro", "apólice", "apolice", tema, "penhor"], t="Apólice de seguro e casas de penhor", x=f"{obj_desc[0].upper()+obj_desc[1:]}, segurada em 1.500 libras. Nenhuma peça parecida foi oferecida nas casas de penhor de Londres até esta data."))
    Ncul = N(culpado); tc, ta, tb = regobjs[culpado]
    jornal = {"cab": "The Evening Courier", "data": "Londres · Terça-feira, 20 de novembro de 1888 · Um pêni", "materias": [
        {"p": 1, "t": f"Furto em {endereco.split(',')[0]}", "x": f"{obj[0].upper()+obj[1:]}, joia de família de {host}, desapareceu ontem à noite da vitrine da biblioteca, depois de um jantar íntimo. A Scotland Yard examina a hipótese de um gatuno vindo pelo jardim."},
        {"t": "Neblina no Tâmisa", "x": "Dois vapores encalharam ontem perto de Greenwich. Ninguém se feriu."},
        {"t": "Lyceum: Fausto em cartaz", "x": "Mr. Irving segue com o Fausto toda noite às oito. Camarotes na bilheteria de Wellington Street."},
        {"a": 1, "t": "Coutts & Co.", "x": "Guarda de valores e joias de família · Strand, 59"},
        {"t": "Bombaim", "x": "O preço do algodão indiano caiu pela terceira semana. Os telegramas de Bombaim chegam com atraso."},
        {"a": 1, "t": "Água de Colônia Farina", "x": "A legítima, de Colônia · dois xelins o frasco"}]}
    E_exig = [f"Esteve livre entre as {hm(ini)} e as {hm(fim)}: o livro da casa registra {obj} na vitrine na ronda das {hm(ini)} e a vitrine vazia na das {hm(fim)}. A vitrine não tem fechadura, e a porta do jardim ficou aberta até as onze.",
              f"Sabia que {obj} estava na casa naquela noite: o anfitrião a buscou no banco às quatro, sozinho, e só a mostrou na sobremesa, como diz a agenda. Quem jantou está no cartão de lugares."]
    elimina = {}
    def fonte_reg(s): t, a, b = regobjs[s]; return REGISTROS[t]["nome"] + ": " + REGISTROS[t]["obj"].lower()
    for s in ids:
        m = modelo["suspeitos"][s]
        if s == culpado:
            elimina[s] = dict(m=f"Estava no cartão de lugares e viu {obj} na sobremesa. Disse que ficou fora a noite toda, mas o registro marca a presença só das {ta} às {tb}: saiu no meio da janela, e o resto dela fica sem ninguém que o confirme.", f=f"{fonte_reg(s)} · Sala de jantar: o cartão de lugares · Biblioteca: o livro da casa · {Ncul}")
        elif m["alibi"] == "confirma":
            t, a, b = regobjs[s]
            jt = "Jantou e viu a peça, mas" if m["jantou"] else "Nem estava no jantar, e além disso"
            elimina[s] = dict(m=f"{jt} o registro marca presença longe da casa das {a} às {b}, a janela inteira das {hm(ini)} às {hm(fim)}. O registro é de um funcionário que não tem nada com o caso.", f=f"{fonte_reg(s)}" + (" · Sala de jantar: o cartão de lugares" if not m["jantou"] else ""))
        else:
            elimina[s] = dict(m=f"Não tem álibi: diz que passou a noite em casa, sem testemunha. Mas não estava no cartão de lugares, e o anfitrião só falou {de(obj)} na sobremesa. Não tinha como saber que ela estava fora do banco.", f="Sala de jantar: o cartão de lugares · Biblioteca: a agenda do anfitrião · " + host)
    ROT = {"agenda": "A agenda", "jantar": "O jantar", tema: obj[0].upper()+obj[1:], "vidro": "A vidraça", "penhor": "A cautela"}
    caso = dict(titulo="A vitrine da biblioteca", sub=f"{endereco.split(',')[0]}, terça-feira, 20 de novembro de 1888", nivel="Terceiro caso",
        resumo="Uma joia de família some de uma vitrine entre duas rondas do mordomo.", jornal=jornal,
        intro=f"O inspetor Thorne mandou reunir em {endereco} todos os que estiveram perto da joia. Percorra a casa e ouça cada um. Para conferir o que disserem, procure os endereços no diretório. Na Scotland Yard, o arquivista busca os registros que você pedir.",
        inspetor={"lugares": 4, "pesquisas": 0}, pessoas=pessoas, assuntosBase=["noite", "jantar", "agenda", tema], rotulos=ROT,
        comodos=comodos, lugares=lugares, arquivo=arquivo, suspeitos=sorted(ids), culpado=culpado,
        exigencias=E_exig, elimina=elimina, _modelo=modelo, _seed=seed)
    return caso

if __name__ == "__main__":
    seeds = [int(x) for x in sys.argv[1:]] or [1, 2, 3, 4, 5]
    print(json.dumps([gerar(s) for s in seeds], ensure_ascii=False, indent=1))
