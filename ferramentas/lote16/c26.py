"""Lote 16 (10/12): feed e stories com TELAS REAIS das gravações do lote 3 do Code (2026-11/videos-sistema/lote3;
empresas de teste, dados fictícios). Helpers copiados de ../lote14/c23.py (os quadros saem dos vídeos com ffmpeg para /home/claude/l16/fr).
Carrosséis l16_c1 (Reclamações, parte 4) e l16_c2 (o Lomax inteiro no celular), posts únicos l16_s1..s12, stories ls_65..ls_72."""
import sys, os
F = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(F, "lote5"))
from base import render_pngs, page, BLUE, NAVY, ROOT
from PIL import Image
FR = "/home/claude/l16/fr/"; CR = "/home/claude/l16/crops/"; os.makedirs(CR, exist_ok=True)
NOTE = "Tela real do Lomax · empresa de teste, dados fictícios"

def crop(name, src, y0, y1, x0=0, x1=1170):
    p = f"{CR}{name}.png"; Image.open(FR + src + ".png").crop((x0, y0, x1, y1)).save(p); return p

CSS = f"""
.s{{padding:0}}
.hd{{position:absolute;left:80px;right:80px;top:84px;text-align:center}}
.k{{display:inline-block;font-weight:800;font-size:30px;letter-spacing:2px;color:{BLUE};margin-bottom:18px;text-transform:uppercase}}
.h1{{font-weight:900;font-style:italic;font-size:80px;letter-spacing:-2px;line-height:1.02;color:#fff}}
.pl{{display:inline-block;background:{BLUE};border-radius:20px;padding:0 24px 10px;transform:rotate(-1.5deg);margin-top:8px}}
.shot{{position:absolute;left:50%;transform:translateX(-50%);border-radius:30px;overflow:hidden;box-shadow:0 30px 70px rgba(0,0,0,.45);border:6px solid #1d3352;background:#fff}}
.shot img{{display:block;width:100%}}
.lab{{position:absolute;left:0;right:0;text-align:center;font-weight:800;font-size:30px;color:#c9d6e8}}
.lg{{position:absolute;left:80px;bottom:46px;height:44px}}
.nt{{position:absolute;right:80px;bottom:52px;font-size:20px;color:#7d8fa8}}
.cn{{position:absolute;right:80px;top:40px;font-size:24px;font-weight:600;color:#7d8fa8}}
.big{{font-weight:900;font-style:italic;letter-spacing:-2px;line-height:1.02}}
.ls{{font-size:38px;line-height:1.4;color:#d7e0ec}}
.li{{display:flex;gap:22px;align-items:flex-start;margin-top:44px;font-size:46px;line-height:1.3;color:#fff;text-align:left}}
.li b{{color:{BLUE}}}
.ic{{flex:none;width:58px;height:58px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-weight:900;font-size:34px}}
"""
def frame(inner, n=None, N=None, note=True):
    c = f"<div class=cn>{n}/{N}</div>" if n else ""
    return page(f"<div class='s dark'>{inner}{c}<img class=lg src='file://{ROOT}/logo_on_dark.png'>" + (f"<div class=nt>{NOTE}</div>" if note else "") + "</div>", CSS)

def head(a, b, k=""):
    kk = f"<div class=k>{k}</div><br>" if k else ""
    return f"<div class=hd>{kk}<div class=h1>{a}<br><span class=pl>{b}</span></div></div>"

def shot(path, top, maxw=900, maxh=None, srcw=None, srch=None):
    im = Image.open(path); w, h = im.size
    if maxh is None: maxh = 1250 - top
    s = min(maxw / w, maxh / h); W = int(w * s)
    return f"<div class=shot style='top:{top}px;width:{W}px'><img src='file://{path}'></div>"

def post(name, a, b, img, k="", n=None, N=None, top=None):
    t = top or (370 if k else 320)
    return (name, frame(head(a, b, k) + shot(img, t), n, N))

def stack(name, a, b, imgs, labels):
    # dois prints um embaixo do outro, com rótulo
    top = 320; inner = head(a, b); y = top; avail = 1250 - top - 50 * len(imgs)
    sizes = [Image.open(p).size for p in imgs]; tot = sum(h for w, h in sizes)
    s = min(760 / 1170, avail / tot)
    for p, l, (w, h) in zip(imgs, labels, sizes):
        inner += f"<div class=lab style='top:{y}px'>{l}</div>"; y += 46
        inner += f"<div class=shot style='top:{y}px;width:{int(w*s)}px;border-radius:22px'><img src='file://{p}'></div>"; y += int(h * s) + 16
    return (name, frame(inner))

# ---------- stories ----------
SCSS = CSS + """
html,body{width:1080px;height:1920px}.s{height:1920px}
.q{font-weight:900;font-style:italic;font-size:92px;letter-spacing:-2px;line-height:1.02;color:#fff;text-align:center}
.ans{display:inline-block;font-weight:900;font-style:italic;font-size:170px;letter-spacing:-5px;color:#0E8DFE;line-height:1}
.ld{font-size:42px;line-height:1.35;text-align:center;color:#d7e0ec}
.tg{display:inline-block;background:#0E8DFE;color:#fff;font-size:28px;letter-spacing:3px;padding:12px 26px;border-radius:14px;font-weight:800}
.lgS{position:absolute;left:0;right:0;bottom:260px;text-align:center}.lgS img{height:58px}
.ntS{position:absolute;left:0;right:0;bottom:220px;text-align:center;font-size:21px;color:#7d8fa8}
"""
def story(name, q, a, txt, img=None, imgh=420):
    sh = ""
    if img:
        im = Image.open(img); w, h = im.size; s = min(760 / w, imgh / h)
        sh = f"<div class=shot style='top:1080px;width:{int(w*s)}px'><img src='file://{img}'></div>"
    top_ans = 640 if img else 820; top_txt = 860 if img else 1090
    body = f"""<div style='position:absolute;left:84px;right:84px;top:250px;text-align:center'><span class=tg>DÚVIDA FREQUENTE</span><div class=q style='margin-top:46px'>{q}</div></div>
    <div style='position:absolute;left:0;right:0;top:{top_ans}px;text-align:center'><span class=ans style='font-size:{170 if len(a)<=9 else 128}px'>{a}</span></div>
    <div class=ld style='position:absolute;left:110px;right:110px;top:{top_txt}px'>{txt}</div>{sh}
    <div class=lgS><img src='file://{ROOT}/logo_on_dark.png'></div>""" + (f"<div class=ntS>{NOTE}</div>" if img else "")
    return (name, f"<!doctype html><html><head><meta charset='utf-8'><style>{page('', SCSS).split('<style>')[1].split('</style>')[0]}</style></head><body><div class='s dark'>{body}</div></body></html>")


C = dict(
 domingo=crop("domingo", "domingo", 100, 1900), agenda=crop("agenda", "agenda", 0, 1000), agendado=crop("agendado", "agendado", 140, 1350),
 painel=crop("painel", "painel", 120, 1500), larissa=crop("larissa", "larissa", 130, 2280), assinando=crop("assinando", "assinando", 120, 2532),
 conta=crop("conta", "conta", 0, 2150), conectado=crop("conectado", "conectado", 1050, 2500), primeira=crop("primeira", "primeira", 0, 800),
 planilha=crop("planilha", "planilha", 870, 2245), ia_preco=crop("ia_preco", "ia_preco", 100, 1700), leticia=crop("leticia", "leticia", 0, 1400),
 sonia=crop("sonia", "sonia", 0, 1400), vazio=crop("vazio", "vazio", 0, 1000), programada=crop("programada", "programada", 190, 1970), saiu=crop("saiu", "saiu", 100, 1450))
CTA = "<div style='margin-top:60px'><span style='display:inline-block;background:#0E8DFE;color:#fff;border-radius:999px;padding:24px 56px;font-size:44px;font-weight:800'>Link na bio</span></div>"
def txt(name, k, big, ls, n=None, N=None, cta=True, top=280):
    return (name, frame(f"<div class=hd style='top:{top}px'><div class=k>{k}</div><br><div class=big style='font-size:100px;color:#fff'>{big}</div><div class=ls style='margin-top:60px'>{ls}</div>" + (CTA if cta else "") + "</div>", n, N, note=False))

FEED = []
# ---------- carrossel 1: Reclamações, parte 4 ----------
N = 5
FEED += [
 ("l16_c1_1", frame("""<div class=hd style='top:250px'><div class=k>RECLAMAÇÕES · PARTE 4</div><br>
 <div class=big style='font-size:108px;color:#fff'>O que o cliente<br>reclama.</div><br><span class='h1' style='font-size:92px'><span class=pl>E o que o Lomax faz.</span></span>
 <div class=ls style='margin-top:70px'>Frases que aparecem em avaliações de sistemas de atendimento.<br>Arrasta. 👉</div></div>""", 1, N, note=False)),
 post("l16_c1_2", "\"Só me responderam", "na segunda.\"", C["domingo"], "o agente de IA responde no domingo", 2, N),
 post("l16_c1_3", "\"A implantação", "não terminou.\"", C["conta"], "cadastro pelo celular, sem cartão", 3, N),
 post("l16_c1_4", "\"Prometeram IA", "e não entregaram.\"", C["ia_preco"], "a IA responde com a sua tabela de preços", 4, N),
 ("l16_c1_5", frame("""<div class=hd style='top:300px'><div class=big style='font-size:96px;color:#fff'>Não acredite.<br><span class=pl style='font-size:96px'>Teste.</span></div>
 <div class=ls style='margin-top:70px'>30 dias grátis, sem cartão,<br>com o agente de IA incluso.<br>Sem fidelidade e sem taxa de implantação.</div>""" + CTA + "</div>", 5, N, note=False)),
]
# ---------- carrossel 2: o Lomax inteiro no celular ----------
N = 8
FEED += [
 ("l16_c2_1", frame("""<div class=hd style='top:250px'><div class=k>GRAVAÇÕES REAIS DO SISTEMA</div><br>
 <div class=big style='font-size:112px;color:#fff'>O Lomax inteiro<br>no celular.</div><br><span class='h1'><span class=pl>Sem computador.</span></span>
 <div class=ls style='margin-top:70px'>6 telas, do cadastro aos números do dia.<br>Arrasta. 👉</div></div>""", 1, N, note=False)),
 post("l16_c2_2", "Conecta o WhatsApp", "pelo código.", C["conectado"], "1 · conexão", 2, N),
 post("l16_c2_3", "A conversa chega", "e já vira card.", C["primeira"], "2 · conversas", 3, N),
 post("l16_c2_4", "Marca o horário", "pelo card.", C["agendado"], "3 · agenda", 4, N),
 post("l16_c2_5", "Programa a mensagem", "pra sair às 15h.", C["programada"], "4 · mensagem programada", 5, N),
 post("l16_c2_6", "Cadastra a atendente", "com login próprio.", C["larissa"], "5 · equipe", 6, N),
 post("l16_c2_7", "Abre o Painel", "e vê o dia de ontem.", C["painel"], "6 · números", 7, N),
 ("l16_c2_8", frame("""<div class=hd style='top:300px'><div class=big style='font-size:96px;color:#fff'>Tudo isso<br><span class=pl style='font-size:96px'>no bolso.</span></div>
 <div class=ls style='margin-top:70px'>E no computador também, com login,<br>sem instalar nada.<br>Teste 30 dias grátis, sem cartão.</div>""" + CTA + "</div>", 8, N, note=False)),
]
# ---------- posts únicos ----------
FEED += [
 post("l16_s1_domingo", "Domingo. Loja fechada.", "A IA respondeu.", C["domingo"]),
 post("l16_s2_agenda", "Marcou pelo card?", "Tá na agenda.", C["agenda"]),
 post("l16_s3_programada", "Escreve agora.", "Sai às 15h.", C["programada"]),
 post("l16_s4_painel", "Antes de abrir,", "os números de ontem.", C["painel"]),
 post("l16_s5_login", "Atendente nova?", "Login próprio.", C["larissa"]),
 post("l16_s6_financeiro", "O financeiro vê", "só o financeiro.", C["sonia"]),
 post("l16_s7_planilha", "Mudou o preço?", "Sobe a planilha.", C["planilha"]),
 post("l16_s8_preco_novo", "Preço novo na planilha.", "Resposta nova da IA.", C["ia_preco"]),
 post("l16_s9_conectado", "Cadastrou agora?", "Conecta pelo celular.", C["conectado"]),
 post("l16_s10_saiu", "15:00 em ponto.", "Saiu sozinha.", C["saiu"]),
 post("l16_s13_vendas_vazio", "Funil de vendas", "pro financeiro: 0 cards.", C["vazio"]),
 post("l16_s14_assinando", "Quem respondeu?", "Tá assinado.", C["assinando"]),
 post("l16_s15_agendado", "Agendou?", "O card foi junto.", C["agendado"]),
 txt("l16_s11_duas_pessoas", "RECLAMAÇÃO: \"CARO PRA QUEM TEM 2 PESSOAS\"", "R$ 99,90<br><span class=pl style='font-size:84px'>com 2 usuários.</span>",
     "Mais gente na equipe? R$ 49,90 por usuário extra.<br>Pix ou boleto, sem fidelidade.<br>Os primeiros 30 dias são grátis, sem cartão."),
 txt("l16_s12_tudo_incluso", "TESTE GRÁTIS", "30 dias.<br><span class=pl style='font-size:96px'>Com tudo incluso.</span>",
     "CRM, equipe e agente de IA, sem cartão.<br>Depois, se fizer sentido: R$ 99,90 o CRM com 2 usuários,<br>ou R$ 169,80 com o agente de IA (3.000 respostas)."),
]
ST = [
 story("ls_65_programar", "Dá pra programar mensagem?", "Dá.", "No card da conversa: escreve, escolhe a data e a hora, e ela sai sozinha.", C["saiu"]),
 story("ls_66_agenda", "Marcou pelo card. Aparece na agenda?", "Aparece.", "E a confirmação sai sozinha na véspera.", C["agenda"]),
 story("ls_67_senha", "Passa a senha pra equipe?", "Não precisa.", "Cada pessoa entra com o próprio login, e o que ela manda sai com o nome dela.", C["larissa"]),
 story("ls_68_financeiro", "O financeiro vê as vendas?", "Se você quiser.", "Tudo liberado ou separado por funil e equipe. Você escolhe.", C["sonia"]),
 story("ls_69_planilha", "Como a IA sabe os meus preços?", "Pela planilha.", "Você importa a tabela de preços e confere o que muda antes de gravar.", C["planilha"]),
 story("ls_70_cartao", "Precisa de cartão pra testar?", "Não.", "30 dias grátis, sem cartão, com tudo incluso: CRM, equipe e agente de IA."),
 story("ls_71_extra", "Quanto custa um usuário a mais?", "R$ 49,90", "Por mês. O plano já vem com 2 usuários por R$ 99,90."),
 story("ls_72_painel", "Dá pra ver os números do dia?", "Dá.", "No Painel: clientes novos, agendados, concluídos e perdidos.", C["painel"]),
]

if __name__ == "__main__":
    render_pngs(FEED, "/home/claude/lomax-instagram/2026-12/lote16")
    render_pngs(ST, "/home/claude/lomax-instagram/2026-12/stories9", w=1080, h=1920)
    print(len(FEED), len(ST))
