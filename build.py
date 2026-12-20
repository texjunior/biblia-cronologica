# Gera plan.json: plano cronológico de 365 dias com leituras equilibradas.
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "dl" / "bible.json"
if not SRC.exists():  # contagem de versículos por capítulo (github.com/bkuhl/bible-verse-counts-per-chapter)
    import urllib.request
    SRC.parent.mkdir(exist_ok=True)
    urllib.request.urlretrieve("https://raw.githubusercontent.com/bkuhl/bible-verse-counts-per-chapter/master/bible.json", SRC)
counts = json.load(open(SRC, encoding="utf-8"))

# chave do parser, nome pt, abreviação exibida, código USFM (bible.com) -- na ordem do dataset
BOOKS = [
 ("Gn","Gênesis","Gn","GEN"),("Ex","Êxodo","Êx","EXO"),("Lv","Levítico","Lv","LEV"),("Nm","Números","Nm","NUM"),
 ("Dt","Deuteronômio","Dt","DEU"),("Js","Josué","Js","JOS"),("Jz","Juízes","Jz","JDG"),("Rt","Rute","Rt","RUT"),
 ("1Sm","1 Samuel","1Sm","1SA"),("2Sm","2 Samuel","2Sm","2SA"),("1Rs","1 Reis","1Rs","1KI"),("2Rs","2 Reis","2Rs","2KI"),
 ("1Cr","1 Crônicas","1Cr","1CH"),("2Cr","2 Crônicas","2Cr","2CH"),("Ed","Esdras","Ed","EZR"),("Ne","Neemias","Ne","NEH"),
 ("Et","Ester","Et","EST"),("Job","Jó","Jó","JOB"),("Sl","Salmos","Sl","PSA"),("Pv","Provérbios","Pv","PRO"),
 ("Ec","Eclesiastes","Ec","ECC"),("Ct","Cânticos","Ct","SNG"),("Is","Isaías","Is","ISA"),("Jr","Jeremias","Jr","JER"),
 ("Lm","Lamentações","Lm","LAM"),("Ez","Ezequiel","Ez","EZK"),("Dn","Daniel","Dn","DAN"),("Os","Oseias","Os","HOS"),
 ("Jl","Joel","Jl","JOL"),("Am","Amós","Am","AMO"),("Ob","Obadias","Ob","OBA"),("Jn","Jonas","Jn","JON"),
 ("Mq","Miqueias","Mq","MIC"),("Na","Naum","Na","NAM"),("Hc","Habacuque","Hc","HAB"),("Sf","Sofonias","Sf","ZEP"),
 ("Ag","Ageu","Ag","HAG"),("Zc","Zacarias","Zc","ZEC"),("Ml","Malaquias","Ml","MAL"),
 ("Mt","Mateus","Mt","MAT"),("Mc","Marcos","Mc","MRK"),("Lc","Lucas","Lc","LUK"),("Jo","João","Jo","JHN"),
 ("At","Atos","At","ACT"),("Rm","Romanos","Rm","ROM"),("1Co","1 Coríntios","1Co","1CO"),("2Co","2 Coríntios","2Co","2CO"),
 ("Gl","Gálatas","Gl","GAL"),("Ef","Efésios","Ef","EPH"),("Fp","Filipenses","Fp","PHP"),("Cl","Colossenses","Cl","COL"),
 ("1Ts","1 Tessalonicenses","1Ts","1TH"),("2Ts","2 Tessalonicenses","2Ts","2TH"),("1Tm","1 Timóteo","1Tm","1TI"),
 ("2Tm","2 Timóteo","2Tm","2TI"),("Tt","Tito","Tt","TIT"),("Fm","Filemom","Fm","PHM"),("Hb","Hebreus","Hb","HEB"),
 ("Tg","Tiago","Tg","JAS"),("1Pe","1 Pedro","1Pe","1PE"),("2Pe","2 Pedro","2Pe","2PE"),("1Jo","1 João","1Jo","1JN"),
 ("2Jo","2 João","2Jo","2JN"),("3Jo","3 João","3Jo","3JN"),("Jd","Judas","Jd","JUD"),("Ap","Apocalipse","Ap","REV"),
]
assert len(BOOKS) == 66
KEY = {b[0]: i for i, b in enumerate(BOOKS)}
VERSES = [[int(c["verses"]) for c in b["chapters"]] for b in counts]

# bloco: período | contexto | data | referências
SPEC = """
P1|Criação e queda|Antes da história escrita|Gn 1-3
P1|Caim, Abel e as gerações até Noé|Antes da história escrita|Gn 4-5
P1|O dilúvio|Antes da história escrita|Gn 6-9
P1|As nações e a torre de Babel|Antes da história escrita|Gn 10-11
P2|Jó: o sofrimento do justo (ambiente patriarcal)|Época dos patriarcas (data incerta)|Job 1-42
P2|Abraão: chamado e aliança|c. 2091–2067 a.C.|Gn 12-20
P2|Isaque nasce; morte de Sara|c. 2066–2026 a.C.|Gn 21-24
P2|Jacó e Esaú|c. 2006–1900 a.C.|Gn 25-36
P2|José no Egito|c. 1898–1805 a.C.|Gn 37-50
P3|Escravidão no Egito e as pragas|c. 1526–1446 a.C.|Ex 1-11
P3|A Páscoa e a saída do Egito|c. 1446 a.C.|Ex 12-18
P3|No Sinai: a Lei e o tabernáculo|c. 1446–1445 a.C.|Ex 19-40
P3|Leis de santidade dadas no Sinai|c. 1445 a.C.|Lv 1-27
P3|Censo e partida do Sinai|c. 1445 a.C.|Nm 1-10
P3|Quarenta anos no deserto|c. 1445–1407 a.C.|Nm 11-21
P3|Nas planícies de Moabe|c. 1407 a.C.|Nm 22-36
P3|Discursos finais de Moisés|c. 1406 a.C.|Dt 1-34; Sl 90
P4|Conquista de Canaã|c. 1406–1399 a.C.|Js 1-12
P4|Divisão da terra entre as tribos|c. 1399–1375 a.C.|Js 13-24
P4|Os ciclos dos juízes|c. 1375–1075 a.C.|Jz 1-16
P4|"Cada um fazia o que achava certo"|Época dos juízes|Jz 17-21
P4|Rute, bisavó de Davi|Época dos juízes (c. 1100 a.C.)|Rt 1-4
P5|Samuel, o último juiz|c. 1105–1050 a.C.|1Sm 1-7
P5|Saul, o primeiro rei|c. 1050–1025 a.C.|1Sm 8-15
P5|Davi é ungido e vence Golias|c. 1025 a.C.|1Sm 16-17
P5|Davi na corte de Saul|c. 1020 a.C.|1Sm 18-20; Sl 11, 59
P5|Davi foge de Saul|c. 1018–1015 a.C.|1Sm 21-24; Sl 7, 27, 31, 34, 52, 56, 120, 140, 141, 142
P5|Davi no deserto e entre os filisteus|c. 1015–1011 a.C.|1Sm 25-27; Sl 17, 35, 54, 63
P5|A morte de Saul|c. 1010 a.C.|1Sm 28-31; Sl 18
P6|Genealogias: de Adão a Davi|Escrito após o exílio|1Cr 1-10
P6|Davi, rei em Hebrom|c. 1010–1003 a.C.|2Sm 1-4; Sl 6, 8, 9, 10, 14, 16, 19, 21
P6|Os valentes de Davi|c. 1003 a.C.|1Cr 11-12; Sl 44, 45, 49, 84, 85, 87
P6|Jerusalém, capital; a arca chega|c. 1003–1000 a.C.|2Sm 5-6; 1Cr 13-16; Sl 1, 2, 15, 22, 23, 24, 47, 68, 89, 96, 100, 101, 105, 132
P6|A aliança de Deus com Davi|c. 1000 a.C.|2Sm 7; 1Cr 17; Sl 25, 29, 33, 36, 39
P6|As vitórias de Davi|c. 1000–995 a.C.|2Sm 8-9; 1Cr 18; Sl 50, 53, 60, 75
P6|Guerra contra os amonitas|c. 995 a.C.|2Sm 10; 1Cr 19; Sl 20, 65, 66, 67, 69, 70
P6|Davi e Bate-Seba|c. 993 a.C.|2Sm 11-12; 1Cr 20; Sl 32, 51, 86, 122
P6|A revolta de Absalão|c. 985–980 a.C.|2Sm 13-15; Sl 3, 4, 12, 13, 28, 55
P6|Davi foge de Jerusalém|c. 980 a.C.|2Sm 16-18; Sl 26, 40, 58, 61, 62, 64
P6|Davi volta ao trono|c. 979 a.C.|2Sm 19-21; Sl 5, 38, 41, 42, 43
P6|O cântico de Davi|c. 975 a.C.|2Sm 22-23; Sl 57, 95, 97, 98, 99
P6|O censo e o lugar do templo|c. 975 a.C.|2Sm 24; 1Cr 21-22; Sl 30
P6|Salmos dos últimos anos de Davi|c. 975–970 a.C.|Sl 103, 104, 108, 109, 110, 138, 139, 143, 144, 145
P6|Davi organiza levitas e cantores|c. 971 a.C.|1Cr 23-26; Sl 131
P6|Salmos dos cantores de Davi (Asafe e os filhos de Corá)|Época de Davi e depois|Sl 73, 77, 78, 81, 82, 83, 88, 91, 92, 93
P6|As últimas palavras de Davi|c. 970 a.C.|1Cr 27-29
P7|Salomão sobe ao trono|c. 970 a.C.|1Rs 1-2; Sl 37, 71, 94
P7|O amor à Palavra|Época do reino unido|Sl 119
P7|A sabedoria de Salomão|c. 970–960 a.C.|1Rs 3-4; 2Cr 1; Sl 72
P7|Cântico dos Cânticos|c. 965 a.C.|Ct 1-8
P7|Provérbios|c. 960–700 a.C.|Pv 1-31
P7|A construção do templo|c. 966–959 a.C.|1Rs 5-6; 2Cr 2-3; 1Rs 7; 2Cr 4
P7|A dedicação do templo|c. 959 a.C.|1Rs 8; 2Cr 5-7; Sl 134, 136, 146, 147, 148, 149, 150
P7|Glória e declínio de Salomão|c. 959–931 a.C.|1Rs 9; 2Cr 8; 1Rs 10-11; 2Cr 9; Sl 127
P7|Eclesiastes: tudo é vaidade?|c. 935 a.C.|Ec 1-12
P8|O reino se divide: Roboão e Jeroboão|c. 931–913 a.C.|1Rs 12-14; 2Cr 10-12
P8|Abias, Asa; Onri e Acabe|c. 913–874 a.C.|1Rs 15-16; 2Cr 13-16
P8|Elias|c. 874–852 a.C.|1Rs 17-19
P8|Acabe e Josafá|c. 872–853 a.C.|1Rs 20-22; 2Cr 17-20
P8|Eliseu|c. 852–841 a.C.|2Rs 1-8; 2Cr 21
P8|Jeú e Atalia|c. 841–835 a.C.|2Rs 9-11; 2Cr 22-23
P8|Joás|c. 835–796 a.C.|2Rs 12-13; 2Cr 24
P8|Joel: o dia do Senhor|Data incerta (talvez c. 835 a.C.)|Jl 1-3
P8|Amazias e Jeroboão II|c. 796–767 a.C.|2Rs 14; 2Cr 25
P8|Jonas em Nínive|c. 780–760 a.C.|Jn 1-4
P8|Uzias; Amós profetiza contra Israel|c. 792–750 a.C.|2Cr 26; Am 1-9
P8|Os últimos reis de Israel; Oseias|c. 755–722 a.C.|2Rs 15; Os 1-14
P8|Acaz; o chamado de Isaías|c. 740–715 a.C.|2Rs 16; 2Cr 27-28; Is 1-12
P8|Miqueias|c. 735–700 a.C.|Mq 1-7
P8|A queda de Samaria|722 a.C.|2Rs 17; Sl 80
P9|Ezequias e a reforma|c. 715–701 a.C.|2Rs 18; 2Cr 29-31
P9|Isaías: oráculos sobre as nações|c. 715–701 a.C.|Is 13-35
P9|Senaqueribe cerca Jerusalém|701 a.C.|2Rs 19-20; 2Cr 32; Is 36-39; Sl 46, 48, 76
P9|Isaías: consolo e o Servo do Senhor|Horizonte do exílio e do retorno|Is 40-66
P9|Manassés e Amom|c. 697–640 a.C.|2Rs 21; 2Cr 33
P9|Naum: a queda de Nínive anunciada|c. 650–612 a.C.|Na 1-3
P9|Josias e o livro da Lei|c. 640–609 a.C.|2Rs 22-23; 2Cr 34-35
P9|Sofonias|c. 630 a.C.|Sf 1-3
P9|Jeremias nos dias de Josias|c. 627–609 a.C.|Jr 1-12
P9|Jeoaquim e Joaquim|609–597 a.C.|2Rs 24
P9|Habacuque|c. 605 a.C.|Hc 1-3
P9|Jeremias nos dias de Jeoaquim|609–598 a.C.|Jr 13-20; Jr 22-23; Jr 25-26; Jr 35-36; Jr 45-49
P10|Daniel na corte da Babilônia|605–c. 570 a.C.|Dn 1-4
P9|Jeremias nos dias de Zedequias|597–588 a.C.|Jr 21; Jr 24; Jr 27-34
P10|Ezequiel: visões antes da queda|593–587 a.C.|Ez 1-24
P9|O cerco final|588–586 a.C.|Jr 37-39
P9|A queda de Jerusalém|586 a.C.|2Rs 25; 2Cr 36
P10|Depois da queda|586–c. 580 a.C.|Jr 40-44; Jr 50-52
P10|O lamento pela cidade|586 a.C.|Lm 1-5; Ob 1; Sl 74, 79, 137
P10|Ezequiel: juízo das nações e o novo templo|586–571 a.C.|Ez 25-48; Sl 102, 106
P10|Daniel: a queda da Babilônia e as visões|553–536 a.C.|Dn 5-12
P11|O primeiro retorno|538–c. 520 a.C.|Ed 1-4
P11|Ageu e Zacarias animam a obra|520–518 a.C.|Ag 1-2; Zc 1-8
P11|Zacarias: o Rei que vem|Depois de 518 a.C.|Zc 9-14
P11|O templo é concluído|516 a.C.|Ed 5-6; Sl 107, 111, 112, 113, 114, 115, 116, 117, 118
P11|Ester, rainha na Pérsia|483–473 a.C.|Et 1-10
P11|Esdras volta a Jerusalém|458 a.C.|Ed 7-10; Sl 121, 123, 124, 125, 126, 128, 129, 130, 133, 135
P11|Neemias reconstrói os muros|445–c. 432 a.C.|Ne 1-13
P11|Malaquias, a última voz do AT|c. 430 a.C.|Ml 1-4
P13|Nascimento e infância de Jesus|c. 6–4 a.C.|Lc 1; Mt 1; Lc 2; Mt 2
P13|João Batista, batismo e tentação|c. 27 d.C.|Mt 3-4; Mc 1; Lc 3-4; Jo 1
P13|Primeiros sinais: Caná, Nicodemos, a samaritana|c. 27–28 d.C.|Jo 2-4
P13|O ministério na Galileia|c. 28 d.C.|Mc 2-3; Lc 5-6; Mt 5-7
P13|Milagres e parábolas|c. 28–29 d.C.|Mt 8-9; Lc 7-8; Mc 4-5; Mt 10-13
P13|Os Doze enviados; o pão da vida|c. 29 d.C.|Jo 5; Mc 6; Lc 9; Mt 14; Jo 6
P13|Fim do ministério na Galileia|c. 29 d.C.|Mt 15-18; Mc 7-9
P13|Jesus em Jerusalém: festas e conflitos|c. 29 d.C.|Jo 7-10
P13|A caminho de Jerusalém|c. 29–30 d.C.|Lc 10-19; Jo 11; Mt 19-20; Mc 10
P13|A última semana: entrada e ensino no templo|30 d.C.|Mt 21-25; Mc 11-13; Lc 20-21; Jo 12
P13|A última ceia|30 d.C.|Mt 26; Mc 14; Lc 22; Jo 13-17
P13|Prisão, julgamento e cruz|30 d.C.|Mt 27; Mc 15; Lc 23; Jo 18-19
P13|A ressurreição|30 d.C.|Mt 28; Mc 16; Lc 24; Jo 20-21
P14|Pentecostes e a igreja em Jerusalém|30–35 d.C.|At 1-7
P14|O evangelho se espalha; Saulo se converte|35–44 d.C.|At 8-12
P14|Tiago: fé que age|c. 45–49 d.C.|Tg 1-5
P15|Primeira viagem missionária|c. 46–48 d.C.|At 13-14; Gl 1-6
P15|O concílio de Jerusalém; segunda viagem|c. 49–51 d.C.|At 15-18; 1Ts 1-5; 2Ts 1-3
P15|Terceira viagem: Éfeso e Corinto|c. 52–57 d.C.|At 19; 1Co 1-16; 2Co 1-13; Rm 1-16
P15|Paulo preso: Jerusalém e Cesareia|c. 57–59 d.C.|At 20-26
P15|Viagem a Roma|c. 59–62 d.C.|At 27-28
P15|Cartas da prisão|c. 60–62 d.C.|Ef 1-6; Fp 1-4; Cl 1-4; Fm 1
P16|Cartas pastorais e de Pedro|c. 62–67 d.C.|1Tm 1-6; Tt 1-3; 1Pe 1-5
P16|Hebreus: Cristo, superior a tudo|c. 65–69 d.C.|Hb 1-13
P16|Últimas palavras de Paulo e Pedro|c. 66–68 d.C.|2Tm 1-4; 2Pe 1-3; Jd 1
P16|As cartas de João|c. 85–95 d.C.|1Jo 1-5; 2Jo 1; 3Jo 1
P16|Apocalipse|c. 95 d.C.|Ap 1-22
"""

# quebras proibidas: (livro, capítulo) -> não quebrar o dia depois deste capítulo
NOBREAK = {("Gn",1), ("Is",52), ("Sl",9), ("Sl",42), ("Jo",13), ("Jo",15), ("Jo",16), ("Mt",5), ("Mt",6)}

def parse_refs(refs):
    out = []
    for part in refs.split(";"):
        part = part.strip()
        m = re.match(r"(\d?[A-Za-z]+)\s+(.+)", part)
        bk, rest = m.group(1), m.group(2)
        for piece in rest.split(","):
            piece = piece.strip()
            if "-" in piece:
                a, b = map(int, piece.split("-"))
            else:
                a = b = int(piece)
            for c in range(a, b + 1):
                out.append((bk, c))
    return out

blocks, chapters = [], []
for line in SPEC.strip().splitlines():
    per, label, date, refs = [s.strip() for s in line.split("|")]
    bi = len(blocks)
    blocks.append({"p": per, "l": label, "d": date})
    for bk, c in parse_refs(refs):
        chapters.append((bk, c, bi))

# verificação de cobertura
seen = {}
for bk, c, _ in chapters:
    seen[(bk, c)] = seen.get((bk, c), 0) + 1
missing, dup = [], [k for k, v in seen.items() if v > 1]
for i, b in enumerate(BOOKS):
    for c in range(1, len(VERSES[i]) + 1):
        if (b[0], c) not in seen:
            missing.append((b[0], c))
bad = [k for k in seen if k[0] not in KEY or k[1] > len(VERSES[KEY[k[0]]])]
if missing or dup or bad:
    print("FALTANDO:", missing); print("DUPLICADOS:", dup); print("INVÁLIDOS:", bad); sys.exit(1)


v = [VERSES[KEY[bk]][c - 1] for bk, c, _ in chapters]
N = len(chapters)
pre = [0]
for x in v: pre.append(pre[-1] + x)
print(f"{N} capítulos, {pre[-1]} versículos")

def break_cost(i):
    """custo de terminar um dia depois do capítulo i"""
    bk, c, b = chapters[i]
    if i == N - 1: return 0
    if (bk, c) in NOBREAK: return 10**9
    nb, nc, nbl = chapters[i + 1]
    if nbl != b: return 0            # fim de bloco: pausa natural
    if nb != bk: return 150          # troca de livro dentro do bloco (narrativa -> salmos)
    return 60                        # quebra de capítulo numa mesma narrativa
bc = [break_cost(i) for i in range(N)]

def partition(K, maxch):
    T = pre[-1] / K
    INF = float("inf")
    dp = [[INF] * (N + 1) for _ in range(K + 1)]
    bp = [[0] * (N + 1) for _ in range(K + 1)]
    dp[0][0] = 0
    for k in range(1, K + 1):
        for j in range(k, N - (K - k) + 1):
            cj = bc[j - 1]
            if cj >= 10**9: continue
            best, arg = INF, 0
            for i in range(max(k - 1, j - maxch), j):
                if dp[k - 1][i] == INF: continue
                cost = dp[k - 1][i] + (pre[j] - pre[i] - T) ** 2 + cj
                if cost < best: best, arg = cost, i
            dp[k][j], bp[k][j] = best, arg
    assert dp[K][N] < INF
    cuts, j = [], N
    for k in range(K, 0, -1):
        i = bp[k][j]; cuts.append((i, j)); j = i
    cuts.reverse()
    days = []
    for a, b in cuts:
        segs = []  # [livro, capIni, capFim, bloco, versículos]
        for bk, c, bl in chapters[a:b]:
            bi = KEY[bk]
            if segs and segs[-1][0] == bi and segs[-1][2] == c - 1 and segs[-1][3] == bl:
                segs[-1][2] = c
            else:
                segs.append([bi, c, c, bl, 0])
            segs[-1][4] += VERSES[bi][c - 1]
        days.append([pre[b] - pre[a], segs])
    vs = sorted(d[0] for d in days)
    print(f"{K} dias (alvo {T:.0f}): min {vs[0]} mediana {vs[len(vs)//2]} max {vs[-1]}")
    for d in days:
        if d[0] > T * 1.55 or d[0] < T * 0.55:
            print("   ", d[0], [(BOOKS[s[0]][2], s[1], s[2]) for s in d[1]])
    return days

# leituras paralelas e complementares: título | o que cada texto acrescenta | referências
PARSPEC = """
Genealogias de Adão a Abraão|Crônicas resume em listas o que Gênesis narra; Lucas leva a genealogia de Jesus até Adão.|Gn 5; Gn 10-11; 1Cr 1; Lc 3
Os Dez Mandamentos|Êxodo traz a Lei dada no Sinai; Deuteronômio a repete 40 anos depois, com o sábado ligado à libertação do Egito.|Ex 20; Dt 5
As festas de Israel|Três livros falam das mesmas festas. Levítico dá as datas, Números lista as ofertas de cada festa e Deuteronômio fala da viagem a Jerusalém e da alegria de celebrar.|Ex 23; Lv 23; Nm 28-29; Dt 16
Os espias e a incredulidade|Números narra o fato; Deuteronômio mostra Moisés lembrando o episódio para a nova geração; Hebreus o aplica à igreja.|Nm 13-14; Dt 1; Hb 3-4
A morte de Saul|Samuel narra a batalha; Crônicas a conta em poucas linhas e diz o motivo: a infidelidade de Saul.|1Sm 31; 1Cr 10
Davi foge de Saul e os salmos dessa fuga|O título de cada um destes salmos diz em que momento da fuga Davi o escreveu. Leia primeiro o que aconteceu em 1 Samuel e depois a oração de Davi naquele momento.|1Sm 19; 1Sm 21-24; Sl 59; Sl 34; Sl 56; Sl 52; Sl 54; Sl 57; Sl 142
Davi, rei em Jerusalém|Samuel acompanha a vida pessoal de Davi; Crônicas destaca o apoio de todo o Israel e a lista dos valentes.|2Sm 5; 2Sm 23; 1Cr 11-12; 1Cr 14
A arca chega a Jerusalém|Crônicas acrescenta os levitas, os cantores e o salmo cantado naquele dia, que reúne trechos dos Salmos 96, 105 e 106.|2Sm 6; 1Cr 13; 1Cr 15-16; Sl 96; Sl 105; Sl 106; Sl 132
A promessa de Deus a Davi|Deus promete que um descendente de Davi reinará para sempre. O Salmo 89 lembra essa promessa e pergunta a Deus quando ela vai se cumprir.|2Sm 7; 1Cr 17; Sl 89
As vitórias de Davi|Relatos quase iguais das guerras; o Salmo 60 tem título que o liga a essa campanha, e o 108 reaproveita os Salmos 57 e 60.|2Sm 8; 2Sm 10; 1Cr 18-19; Sl 60; Sl 108; Sl 57
Davi e Bate-Seba|Crônicas omite o adultério e conta só a tomada de Rabá; os Salmos 51 e 32 mostram o arrependimento de Davi.|2Sm 11-12; 1Cr 20; Sl 51; Sl 32
Absalão e a fuga de Davi|O título do Salmo 3 diz que Davi o escreveu fugindo do filho Absalão. Nos salmos, você lê o que Davi sentia e orava durante a fuga.|2Sm 15-18; Sl 3; Sl 63
O cântico de livramento|O mesmo poema aparece duas vezes, com pequenas variações.|2Sm 22; Sl 18
Salmos repetidos|Os Salmos 14 e 53 são o mesmo salmo, um com o nome “Senhor” e outro com “Deus”; o Salmo 70 repete o final do 40.|Sl 14; Sl 53; Sl 40; Sl 70
O censo e o lugar do templo|Os dois livros contam que Davi contou o povo e foi castigado. 2 Samuel diz que Deus incitou Davi; 1 Crônicas diz que foi Satanás. Crônicas acrescenta que o lugar do altar virou o local do templo.|2Sm 24; 1Cr 21-22
Salomão pede sabedoria|Só 1 Reis conta o sonho de Salomão em Gibeom e o caso das duas mães que disputavam o bebê. 2 Crônicas conta o pedido de sabedoria de forma resumida.|1Rs 3; 2Cr 1
A construção do templo|Crônicas dá mais detalhes do culto e da arca; Reis inclui o palácio de Salomão.|1Rs 5-7; 2Cr 2-4
A dedicação do templo|A oração de Salomão aparece nos dois; Crônicas acrescenta o fogo que desce do céu.|1Rs 8; 2Cr 5-7
Glória e queda de Salomão|Reis narra a idolatria de Salomão no fim da vida; Crônicas a omite e encerra com sua glória.|1Rs 9-11; 2Cr 8-9
A divisão do reino|Reis acompanha os dois reinos; a partir daqui Crônicas fala só de Judá e da linhagem de Davi.|1Rs 12; 1Rs 14; 2Cr 10-12
Abias e Asa|Crônicas acrescenta o discurso de Abias, as reformas de Asa e o seu fim triste.|1Rs 15; 2Cr 13-16
Josafá e Acabe|A batalha de Ramote-Gileade aparece nos dois; só Crônicas conta a vitória de Josafá pelo louvor.|1Rs 22; 2Cr 17-20
Jeorão, Acazias e Atalia|Mesmos fatos; Crônicas acrescenta a carta de Elias a Jeorão.|2Rs 8; 2Rs 11; 2Cr 21-23
Joás|Reis destaca a reforma do templo; Crônicas mostra a apostasia de Joás depois da morte de Joiada.|2Rs 12; 2Cr 24
Os reis Amazias e Uzias e os profetas da época|Os profetas Jonas, Amós, Oseias e Isaías viveram no tempo destes reis. Os primeiros versículos de cada livro profético dizem sob qual rei o profeta falou.|2Rs 14-15; 2Cr 25-26; Jn 1; Am 1; Os 1; Is 6
Acaz e a guerra siro-efraimita|Reis e Crônicas narram a guerra; Isaías 7 mostra o profeta oferecendo um sinal ao rei: o Emanuel.|2Rs 16; 2Cr 28; Is 7
Ezequias e Senaqueribe|Três relatos do mesmo cerco: Reis o mais completo, Crônicas foca a reforma do culto, Isaías inclui o salmo de Ezequias curado.|2Rs 18-20; 2Cr 29-32; Is 36-39
Manassés|Só Crônicas conta que Manassés, levado preso, se arrependeu.|2Rs 21; 2Cr 33
Josias|Reis destaca o livro da Lei achado no templo; Crônicas, a grande Páscoa. Sofonias e Jeremias profetizam nesses dias.|2Rs 22-23; 2Cr 34-35; Sf 1; Jr 1
Os últimos reis de Judá|Daniel e Ezequiel foram levados para a Babilônia nas deportações contadas aqui. O começo dos livros deles se passa nesses mesmos anos.|2Rs 24; 2Cr 36; Dn 1; Ez 1
A queda de Jerusalém|Jeremias 52 repete 2 Reis 25 quase palavra por palavra. Jeremias 39 conta o que o próprio profeta viveu no dia da queda. Lamentações e o Salmo 137 são os cantos de luto pela cidade.|2Rs 25; Jr 39; Jr 52; Lm 1; Sl 137
O decreto de Ciro|Crônicas termina exatamente onde Esdras começa; Isaías já tinha chamado Ciro pelo nome.|2Cr 36; Ed 1; Is 44-45
A reconstrução do templo|Esdras cita Ageu e Zacarias como os profetas que animaram a obra parada.|Ed 5-6; Ag 1-2; Zc 1
O nascimento de Jesus|Mateus segue José e os magos e cita profecias; Lucas segue Maria, os pastores e o templo.|Mt 1-2; Lc 1-2
João Batista, batismo e tentação|Os quatro mostram João preparando o caminho; Mateus e Lucas detalham as três tentações; João dá o testemunho do Batista sobre o Cordeiro.|Mt 3-4; Mc 1; Lc 3-4; Jo 1
O Sermão do Monte e o da planície|Mateus reúne o ensino num grande sermão; Lucas tem uma versão mais curta e espalha outras partes ao longo da viagem.|Mt 5-7; Lc 6; Lc 11-12
O paralítico e o chamado de Mateus|Três evangelhos contam a cura do paralítico baixado pelo telhado, o chamado do cobrador de impostos (Mateus, também chamado Levi) e a pergunta sobre o jejum.|Mt 9; Mc 2; Lc 5
O senhor do sábado|As espigas no sábado e o homem da mão atrofiada.|Mt 12; Mc 2-3; Lc 6
Os Doze escolhidos e enviados|Mateus reúne as instruções num discurso; Marcos e Lucas as dão em duas etapas.|Mt 10; Mc 3; Mc 6; Lc 6; Lc 9
As parábolas do reino|O semeador nos três; Mateus reúne sete parábolas; Marcos traz a da semente que cresce sozinha.|Mt 13; Mc 4; Lc 8
A tempestade, o endemoninhado e a filha de Jairo|Marcos dá mais detalhes. Mateus fala em dois endemoninhados; Marcos e Lucas falam de um só.|Mt 8-9; Mc 4-5; Lc 8
A multiplicação dos pães|É o único milagre, além da ressurreição, contado nos quatro evangelhos. João continua com o ensino de Jesus sobre o pão da vida.|Mt 14; Mc 6; Lc 9; Jo 6
Jesus anda sobre o mar|Só Mateus conta Pedro andando sobre as águas.|Mt 14; Mc 6; Jo 6
A tradição e a mulher cananeia|Mateus e Marcos; Marcos explica os costumes judaicos para leitores não judeus.|Mt 15; Mc 7
A confissão de Pedro e a transfiguração|Só Mateus traz “sobre esta pedra edificarei a minha igreja”. 2 Pedro lembra a transfiguração como testemunha ocular.|Mt 16-17; Mc 8-9; Lc 9; 2Pe 1
Quem é o maior|Mateus reúne um discurso sobre a vida na comunidade e o perdão.|Mt 18; Mc 9; Lc 9
Divórcio, crianças e o jovem rico|Lucas situa estes episódios na viagem a Jerusalém.|Mt 19; Mc 10; Lc 18
O cego de Jericó e Zaqueu|Marcos dá o nome, Bartimeu; Mateus fala em dois cegos; Lucas acrescenta Zaqueu.|Mt 20; Mc 10; Lc 18-19
A entrada em Jerusalém|Os quatro evangelhos; João lembra que os discípulos só entenderam depois.|Mt 21; Mc 11; Lc 19; Jo 12
A purificação do templo|Mateus, Marcos e Lucas contam o episódio na última semana de Jesus; João conta no começo do ministério. Pode ter acontecido duas vezes, ou João organizou o livro por assunto e não por data.|Mt 21; Mc 11; Lc 19; Jo 2
Debates no templo|Impostos a César, a ressurreição, o maior mandamento e o filho de Davi.|Mt 21-22; Mc 11-12; Lc 20
Os ais contra os fariseus|Mateus traz o discurso completo; Lucas o situa num jantar.|Mt 23; Mc 12; Lc 11; Lc 20
O sermão profético|A destruição do templo e a volta de Cristo; só Mateus traz as parábolas das virgens, dos talentos e o juízo das nações.|Mt 24-25; Mc 13; Lc 17; Lc 21
A unção em Betânia|Mateus e Marcos a põem antes da ceia; João dá os nomes de Maria e Judas.|Mt 26; Mc 14; Jo 12
A última ceia|Mateus, Marcos e Lucas contam o pão e o cálice. João não conta essa parte: conta o lava-pés e as últimas palavras de Jesus aos discípulos. Paulo repete as palavras da ceia em 1 Coríntios.|Mt 26; Mc 14; Lc 22; Jo 13-17; 1Co 11
Getsêmani, prisão e julgamento|Só Lucas fala do suor como gotas de sangue e do envio a Herodes; João traz o diálogo com Pilatos sobre a verdade.|Mt 26-27; Mc 14-15; Lc 22-23; Jo 18-19
A crucificação|Cada evangelho registra frases diferentes de Jesus na cruz; juntando os quatro, são sete. O Salmo 22 e Isaías 53 falam de detalhes que aparecem nesses relatos.|Mt 27; Mc 15; Lc 23; Jo 19; Sl 22; Is 53
A ressurreição|Cada evangelho registra aparições diferentes; Paulo lista as testemunhas; Atos narra a ascensão que Lucas resume.|Mt 28; Mc 16; Lc 24; Jo 20-21; 1Co 15; At 1
A conversão de Paulo|Atos conta a conversão três vezes; em Gálatas, o próprio Paulo conta o que fez depois.|At 9; At 22; At 26; Gl 1-2
O concílio de Jerusalém|Gálatas 2 provavelmente narra a mesma questão vista por Paulo.|At 15; Gl 2
Paulo em Tessalônica e Corinto|Atos conta como as igrejas de Tessalônica e Corinto começaram. As cartas mostram o que Paulo escreveu a essas mesmas igrejas pouco depois.|At 17-18; 1Ts 1-2; 1Co 1-2
A coleta para os pobres de Jerusalém|Nas cartas, Paulo pede uma oferta para os cristãos pobres de Jerusalém. Atos conta a viagem em que ele levou essa oferta.|At 19-20; 1Co 16; 2Co 8-9; Rm 15
Paulo preso em Roma|Atos 28 resume em dois versículos os dois anos de prisão em Roma. As cartas aos Efésios, Filipenses, Colossenses e Filemom foram escritas nesse tempo.|At 28; Ef 3; Fp 1; Cl 4; Fm 1
Os falsos mestres|Judas e 2 Pedro 2 usam os mesmos exemplos e imagens.|2Pe 2; Jd 1
Cristo, sacerdote e rei|Hebreus cita os Salmos 2 e 110 e a promessa de nova aliança em Jeremias 31 para mostrar que falam de Jesus.|Hb 1; Hb 5-8; Sl 2; Sl 110; Jr 31
"""

def parse_ranges(refs):
    """'Gn 1-2; Pv 8.22-31; Is 52.13-53.12; Jo 1.1-14, 17.24' -> [livro, cap1, cap2, v1, v2] (v=0: capítulo inteiro)"""
    out = []
    for part in refs.split(";"):
        m = re.match(r"\s*(\d?[A-Za-z]+)\s+(.+)", part)
        bk, rest = m.group(1), m.group(2)
        bi = KEY[bk]
        for piece in rest.split(","):
            x, _, y = piece.strip().partition("-")
            if "." in x:
                c1, v1 = map(int, x.split("."))
                if not y: c2, v2 = c1, v1
                elif "." in y: c2, v2 = map(int, y.split("."))
                else: c2, v2 = c1, int(y)
                assert v1 <= VERSES[bi][c1 - 1] and v2 <= VERSES[bi][c2 - 1], (bk, piece)
            else:
                c1 = int(x); c2 = int(y) if y else c1; v1 = v2 = 0
            assert c2 <= len(VERSES[bi]), (bk, c2)
            out.append([bi, c1, c2, v1, v2])
    return out

# textos complementares: falam do mesmo tema em outra época (criação, profecia e cumprimento)
TEMSPEC = """
Antes da criação: o Deus eterno|Textos que falam do que existia antes do mundo: Deus eterno, a Sabedoria que estava com ele, o Verbo (Jesus) e o plano de salvação feito antes da criação.|Gn 1.1-2; Sl 90.1-2; Pv 8.22-31; Jo 1.1-5, 17.5, 17.24; Ef 1.3-6; 2Tm 1.9-10; Tt 1.2; 1Pe 1.18-21; Ap 13.8
A criação cantada e lembrada|Salmos e profetas que louvam a Deus pela criação contada em Gênesis 1.|Gn 1; Sl 8; Sl 19.1-6; Sl 33.6-9; Sl 104; Sl 136.1-9; Sl 148; Job 38; Is 40.21-31; Is 45.18; Ne 9.6; At 17.24-28
Cristo, o Criador|O Novo Testamento revela que tudo foi criado por meio do Filho, que sustenta todas as coisas.|Gn 1; Jo 1.1-14; Cl 1.15-20; Hb 1.1-3; 1Co 8.6; Ap 4.11
A primeira promessa do Salvador|Logo depois da queda, Deus promete que a descendência da mulher esmagaria a serpente: a primeira promessa do evangelho.|Gn 3.14-15; Gl 4.4-5; Hb 2.14-15; Rm 16.20; Ap 12.9-11
A nova criação|A Bíblia começa com a criação do céu e da terra e termina com a promessa de novos céus e nova terra.|Gn 2-3; Is 65.17-25; Rm 8.18-25; 2Co 5.17; 2Pe 3.10-13; Ap 21-22
Abraão oferece Isaque|Abraão quase sacrifica o filho e Deus provê um carneiro no lugar. O Novo Testamento compara com Deus que deu o próprio Filho.|Gn 22; Jo 3.16; Rm 8.32; Hb 11.17-19
Melquisedeque, rei e sacerdote|Melquisedeque, rei e sacerdote que abençoou Abraão, volta a aparecer no Salmo 110 e em Hebreus, comparado a Jesus.|Gn 14.17-24; Sl 110; Hb 7
O cordeiro da Páscoa|O sangue do cordeiro livrou Israel no Egito; o Novo Testamento chama Jesus de Cordeiro de Deus e nossa Páscoa.|Ex 12; Jo 1.29-36; Jo 19.31-36; 1Co 5.7; 1Pe 1.18-19
A serpente de bronze|Jesus usa o episódio do deserto para explicar a Nicodemos sua própria cruz.|Nm 21.4-9; Jo 3.14-15
O profeta como Moisés|Moisés promete um profeta que Deus levantaria; Pedro e Estêvão dizem que é Jesus.|Dt 18.15-19; At 3.22-26; At 7.37
O Rei ungido (Salmo 2)|O salmo da coroação é citado no batismo, em Atos e em Hebreus: o Filho que recebe as nações.|Sl 2; Mt 3.17; At 4.25-28; At 13.33; Hb 1.5; Ap 19.15
Não verá a corrupção (Salmo 16)|Pedro, no Pentecostes, e Paulo, em Antioquia, leem o Salmo 16 como profecia da ressurreição.|Sl 16; At 2.24-32; At 13.34-37
O salmo da cruz (Salmo 22)|Jesus citou este salmo na cruz (“Deus meu, por que me desamparaste?”), e os evangelhos mostram outros detalhes dele se cumprindo.|Sl 22; Mt 27.35-46; Jo 19.23-24; Hb 2.11-12
Eis-me aqui (Salmo 40)|Hebreus põe as palavras do salmo na boca de Cristo ao vir ao mundo.|Sl 40.6-8; Hb 10.5-10
O trono eterno (Salmo 45)|O salmo das bodas do rei é aplicado ao Filho, cujo trono dura para sempre.|Sl 45.6-7; Hb 1.8-9
O zelo da tua casa (Salmo 69)|Citado na purificação do templo, na cruz (o vinagre) e por Paulo.|Sl 69.9, 69.21; Jo 2.13-17; Rm 15.3; Mt 27.34; At 1.20
O amigo que traiu (Salmo 41)|Jesus cita o salmo para falar da traição de Judas.|Sl 41.9; Jo 13.18-30
Senhor e sacerdote (Salmo 110)|O salmo mais citado no Novo Testamento: Jesus o usa para mostrar que o Messias é Senhor de Davi.|Sl 110; Mt 22.41-46; At 2.34-36; Hb 5.5-10
A pedra rejeitada (Salmo 118)|O salmo cantado na entrada em Jerusalém e citado por Jesus e por Pedro.|Sl 118.19-29; Mt 21.9, 21.42; At 4.11; 1Pe 2.4-8
O Emanuel|A promessa a Acaz e o menino nascido da virgem em Mateus.|Is 7.10-16; Mt 1.18-25
O menino que nasce para nós|O Príncipe da Paz de Isaías e o rebento de Jessé; Mateus vê o cumprimento na Galileia.|Is 9.1-7; Is 11.1-10; Mt 4.12-17
O Servo sofredor|O quarto cântico do Servo, explicado por Filipe ao eunuco e citado por Pedro.|Is 52.13-53.12; At 8.30-35; 1Pe 2.21-25; Mc 15.27-28
O ano aceitável do Senhor|Jesus lê Isaías 61 na sinagoga de Nazaré e diz: hoje se cumpriu.|Is 61.1-3; Lc 4.16-21
A nova aliança|A promessa de Jeremias se cumpre na ceia e é explicada em Hebreus.|Jr 31.31-34; Lc 22.20; Hb 8.6-13
O ramo de Davi e o pastor|Ezequiel e Jeremias prometem um pastor da linhagem de Davi; Jesus diz: eu sou o bom pastor.|Jr 23.5-6; Ez 34.11-24; Jo 10.11-16
O Filho do Homem|A visão de Daniel é o título que Jesus mais usou para si, inclusive diante do sumo sacerdote.|Dn 7.13-14; Mt 26.63-64; Ap 1.12-18
O sinal de Jonas|Jesus compara os três dias de Jonas no peixe à sua morte e ressurreição.|Jn 1.17-2.10; Mt 12.38-41
Belém e o Rei que vem humilde|Miqueias aponta Belém; Zacarias, o rei montado num jumentinho; Mateus mostra os dois cumpridos.|Mq 5.2-5; Mt 2.1-6; Zc 9.9-10; Mt 21.1-11
O traspassado|Zacarias fala daquele a quem traspassaram; João o cita na cruz e no Apocalipse.|Zc 12.10; Jo 19.34-37; Ap 1.7
O mensageiro e Elias|Malaquias anuncia o mensageiro que prepara o caminho; Jesus diz que é João Batista.|Ml 3.1, 4.5-6; Mt 11.7-15; Lc 1.13-17
O Espírito derramado|A profecia de Joel é o texto do sermão de Pedro no Pentecostes.|Jl 2.28-32; At 2.14-21
"""

# leituras do calendário: id | título | nota | referências  (as datas são calculadas no app)
SEASONSPEC = """
anonovo|Ano novo|Recomeçar contando os dias e confiando nas misericórdias que se renovam.|Sl 90; Lm 3.22-26; Is 43.18-19; Fp 3.12-14; Ap 21.1-5
epifania|Epifania: os magos|Os magos do Oriente e a luz que alcança as nações.|Mt 2.1-12; Is 60.1-6
ramos|Domingo de Ramos|Jesus entra em Jerusalém como o rei humilde anunciado por Zacarias.|Mt 21.1-11; Zc 9.9-10; Sl 118.19-29; Lc 19.28-44
quinta|Quinta-feira santa|A última ceia, o lava-pés e o cordeiro da Páscoa.|Jo 13.1-17; 1Co 11.23-26; Ex 12.1-14; Lc 22.7-20
sexta|Sexta-feira da Paixão|O Servo sofredor e o salmo que Jesus orou na cruz.|Is 52.13-53.12; Sl 22; Jo 19.16-42
sabado|Sábado de aleluia|O corpo no túmulo e os guardas à porta.|Mt 27.57-66; Lc 23.50-56
pascoa|Páscoa da ressurreição|O túmulo vazio, os encontros com o Ressuscitado e o significado da ressurreição.|Mt 28; Lc 24.1-35; Jo 20; 1Co 15.1-28; Sl 118.13-24
ascensao|Ascensão|Jesus sobe ao céu e promete o Espírito.|At 1.1-11; Lc 24.44-53; Ef 1.15-23
pentecostes|Pentecostes|O Espírito prometido é derramado sobre a igreja.|At 2; Jl 2.28-32; Jo 14.15-27; Ez 37.1-14
reforma|Dia da Reforma (31 de outubro)|Lutero e a redescoberta da justificação pela fé.|Rm 1.16-17; Hc 2.1-4; Gl 2.15-21; Sl 46
biblia|Dia da Bíblia (2º domingo de dezembro)|O valor da Palavra de Deus.|Sl 19.7-14; Sl 119.97-112; 2Tm 3.14-17; Hb 4.12-13; Is 55.10-11
advento1|Advento: esperança|Primeira semana do Advento: a espera pelo Messias prometido.|Is 2.1-5; Is 40.1-11; Rm 13.11-14; Mt 24.36-44
advento2|Advento: paz|Segunda semana do Advento: o Príncipe da Paz e o rebento de Jessé.|Is 9.1-7; Is 11.1-10; Mt 3.1-12
advento3|Advento: alegria|Terceira semana do Advento: o deserto que floresce e o cântico de Maria.|Is 35; Lc 1.39-56; Sf 3.14-20
advento4|Advento: amor|Quarta semana do Advento: o anúncio a Maria e a José.|Mq 5.2-5; Lc 1.26-38; Mt 1.18-25
natal|Natal|O Verbo se fez carne: o nascimento de Jesus.|Lc 2.1-20; Is 9.6-7; Jo 1.1-14; Gl 4.4-7; Mt 1.18-25
pessach|Páscoa judaica (Pessach)|A festa da libertação do Egito, que Jesus celebrou na última ceia.|Ex 12; Lv 23.4-8; Lc 22.7-20; 1Co 5.7-8
shavuot|Festa das Semanas (Shavuot)|A festa da colheita, cinquenta dias depois da Páscoa; os judeus leem Rute nesse dia, e foi nela que veio o Pentecostes.|Lv 23.15-22; Dt 16.9-12; Rt 1-4; At 2.1-13
trombetas|Festa das Trombetas (Rosh Hashaná)|O ano novo judaico, anunciado ao som da trombeta.|Lv 23.23-25; Nm 29.1-6; Ne 8.1-12; 1Ts 4.13-18
expiacao|Dia da Expiação (Yom Kippur)|O dia mais solene de Israel e o que ele aponta em Cristo, nosso sumo sacerdote.|Lv 16; Hb 9.11-28; Is 58.1-12; Sl 32
tabernaculos|Festa dos Tabernáculos (Sucot)|Israel mora em tendas lembrando o deserto; nessa festa Jesus oferece a água viva.|Lv 23.33-43; Ne 8.13-18; Jo 7.1-39; Zc 14.16-21
hanuca|Hanucá: festa da Dedicação|A festa que lembra a purificação do templo pelos Macabeus; Jesus estava em Jerusalém nela.|Jo 10.22-39; Sl 30; 1Rs 8.54-66
purim|Purim|A festa que celebra o livramento narrado em Ester.|Et 4; Et 9.18-32
"""

pars = []
for line in PARSPEC.strip().splitlines():
    t, note, refs = [x.strip() for x in line.split("|")]
    pars.append([t, note, [r[:3] + [0, 0] for r in parse_ranges(refs)], "P"])
for line in TEMSPEC.strip().splitlines():
    t, note, refs = [x.strip() for x in line.split("|")]
    pars.append([t, note, parse_ranges(refs), "C"])
seasons = {}
for line in SEASONSPEC.strip().splitlines():
    k, t, note, refs = [x.strip() for x in line.split("|")]
    seasons[k] = [t, note, parse_ranges(refs)]

out = {
    "books": [[b[1], b[2], b[3], len(VERSES[i])] for i, b in enumerate(BOOKS)],
    "verses": VERSES,
    "blocks": blocks,
    "plans": {"7": partition(365, 14), "5": partition(260, 18)},
    "pars": pars,
    "seasons": seasons,
}
js = json.dumps(out, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
(ROOT / "plan.json").write_text(js, encoding="utf-8")
tpl = (ROOT / "app.html").read_text(encoding="utf-8")

def page(offline, pwa):
    h = tpl.replace("__PLAN__", js).replace("__OFFLINE__", "true" if offline else "false").replace("__PWA__", "true" if pwa else "false")
    if pwa:
        h = h.replace("__VPFIT__", ", viewport-fit=cover").replace("__PWA_HEAD__", PWA_HEAD).replace("__PWA_SCRIPT__", PWA_SCRIPT)
    else:
        h = h.replace("__VPFIT__", "").replace("__PWA_HEAD__\n", "").replace("__PWA_SCRIPT__\n", "")
    return h

PWA_HEAD = """<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#1f3b8f">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Bíblia">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<link rel="icon" type="image/png" href="icons/favicon-48.png">"""

PWA_SCRIPT = """<script>
{
 if("serviceWorker" in navigator) addEventListener("load",()=>navigator.serviceWorker.register("sw.js").catch(()=>{}));
 let ev=null; const b=document.getElementById("install"), m=document.getElementById("instmsg");
 const standalone=matchMedia("(display-mode: standalone)").matches||navigator.standalone;
 if(standalone) m.textContent="Você está usando o app instalado.";
 addEventListener("beforeinstallprompt",e=>{ e.preventDefault(); ev=e; b.hidden=false; m.textContent="Este navegador pode instalar o app: toque em Instalar agora."; });
 b.onclick=async()=>{ if(!ev) return; ev.prompt(); const r=await ev.userChoice; if(r.outcome==="accepted"){ b.hidden=true; m.textContent="App instalado. Procure o ícone Bíblia na tela inicial ou no menu."; } ev=null; };
 addEventListener("appinstalled",()=>{ b.hidden=true; });
}
</script>"""

(ROOT / "index.html").write_text(page(False, False), encoding="utf-8")

# site para o GitHub Pages (pasta docs/)
import hashlib, subprocess
docs = ROOT / "docs"
(docs / "icons").mkdir(parents=True, exist_ok=True)
site = page(True, True)
(docs / "index.html").write_text(site, encoding="utf-8")
ver = hashlib.sha1(site.encode("utf-8")).hexdigest()[:10]
(docs / "sw.js").write_text((ROOT / "sw.template.js").read_text(encoding="utf-8").replace("__VERSION__", ver), encoding="utf-8")
(docs / "manifest.webmanifest").write_text(json.dumps({
    "name": "Bíblia em ordem cronológica", "short_name": "Bíblia",
    "description": "Plano de leitura da Bíblia em ordem cronológica em um ano, com contexto histórico e leituras paralelas.",
    "lang": "pt-BR", "start_url": "./", "scope": "./", "display": "standalone", "orientation": "any",
    "background_color": "#1f3b8f", "theme_color": "#1f3b8f",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]
}, ensure_ascii=False, indent=1), encoding="utf-8")
if not (docs / "icons" / "icon-512.png").exists():
    subprocess.run([sys.executable, str(ROOT / "make_icons.py"), str(docs / "icons")], check=True)
(docs / ".nojekyll").write_text("", encoding="utf-8")
print("ok", len(js), "bytes de dados; site em docs/ (versão", ver + ")")

# ---- textos bíblicos para leitura offline (eBible.org) ----
VERSIONS = [
    ("blivre", "porbr2018", "Bíblia Livre"),
    ("bpm", "porbrbsl", "Bíblia Portuguesa Mundial"),
    ("nbv", "poronbv", "Nova Bíblia Viva"),
]
ALIAS = {"SOL": "SNG", "EZE": "EZK", "JOE": "JOL", "NAH": "NAM", "MAR": "MRK", "JOH": "JHN", "PHI": "PHP", "JAM": "JAS", "1JO": "1JN", "2JO": "2JN", "3JO": "3JN"}
USFM = {b[3]: i for i, b in enumerate(BOOKS)}
import zipfile, urllib.request
eb = ROOT / "dl" / "ebible"
for key, eid, name in VERSIONS:
    z = eb / f"{eid}_vpl.zip"
    if not z.exists():
        eb.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(f"https://ebible.org/Scriptures/{eid}_vpl.zip", headers={"User-Agent": "Mozilla/5.0"})
        z.write_bytes(urllib.request.urlopen(req).read())
    text = zipfile.ZipFile(z).read(f"{eid}_vpl.txt").decode("utf-8-sig")
    books = [dict() for _ in BOOKS]
    for line in text.splitlines():
        m = re.match(r"(\w{3}) (\d+):(\d+) (.*)", line)
        if not m: continue
        code = ALIAS.get(m.group(1), m.group(1))
        if code not in USFM: continue  # deuterocanônicos ficam de fora
        t = m.group(4).replace("}", "")
        t = re.sub(r"\s+([\]),.;:!?”])", r"\1", t)           # espaço antes de pontuação
        t = re.sub(r"\[\s*([^\]]*?)\s*\]", r"[\1]", t)        # [palavra acrescentada]
        t = re.sub(r"\s{2,}", " ", t).strip()
        ch = books[USFM[code]].setdefault(int(m.group(2)), {})
        v = int(m.group(3))
        ch[v] = (ch[v] + " " + t) if v in ch else t
    out = docs / "biblia" / key
    out.mkdir(parents=True, exist_ok=True)
    for i, bk in enumerate(books):
        chs = [[bk.get(c, {}).get(v, "") for v in range(1, max(bk.get(c, {0: 0})) + 1)] for c in range(1, max(bk) + 1)]
        (out / f"{i}.json").write_text(json.dumps(chs, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(name, sum(len(v) for bk in books for v in bk.values()), "versículos;", sum(1 for bk in books for ch in bk.values() for k in range(1, max(ch)+1) if k not in ch), "faltando")

# ---- Almeida 1911 (domínio público), a partir de github.com/RomuloCSR/biblia-digital-almeida-1911-linux ----
src = ROOT / "dl" / "arc1911" / "src"
if not src.exists():
    subprocess.run(["git", "clone", "-q", "--depth", "1", "https://github.com/RomuloCSR/biblia-digital-almeida-1911-linux.git", str(src)], check=True)
out = docs / "biblia" / "arc1911"
out.mkdir(parents=True, exist_ok=True)
nv = 0
for d in sorted(p for p in src.iterdir() if re.match(r"\d\d-", p.name)):
    bi = USFM[d.name[3:]]
    chs = []
    for c in range(1, len(VERSES[bi]) + 1):
        t = (d / f"{c:02d}.md").read_text(encoding="utf-8") if (d / f"{c:02d}.md").exists() else (d / f"{c:03d}.md").read_text(encoding="utf-8")
        vs = {}
        for n, v in re.findall(r"^\*\*(\d+)\*\* (.*)$", t, re.M):
            v = re.sub(r"\s*\[\^[^\]]+\]", "", v)                 # remove marcas de nota
            v = re.sub(r"\[\*[^\]]*\?\]", "", v)                   # anotação de dúvida do digitador
            v = re.sub(r"\*([^*]+)\*", r"[\1]", v)                 # itálico (palavra acrescentada)
            vs[int(n)] = re.sub(r"\s{2,}", " ", v).strip()
        chs.append([vs.get(k, "") for k in range(1, max(vs) + 1)])
        nv += len(vs)
    (out / f"{bi}.json").write_text(json.dumps(chs, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
print("Almeida 1911", nv, "versículos")
