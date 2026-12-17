"""Lote 17 (17/12): feed e stories com TELAS REAIS das gravações do lote 4 do Code (2026-11/videos-sistema/lote4;
empresas de teste, dados fictícios). Helpers copiados de ../lote16/c26.py (quadros tirados dos vídeos com ffmpeg para /home/claude/l17/fr).
Carrosséis l17_c1 (Reclamações, parte 5) e l17_c2 (À noite, quem responde?), posts únicos l17_s1..s12, stories ls_73..ls_80."""
import sys, os
F = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(F, "lote5"))
from base import render_pngs, page, BLUE, NAVY, ROOT
from PIL import Image
FR = "/home/claude/l17/fr/"; CR = "/home/claude/l17/crops/"; os.makedirs(CR, exist_ok=True)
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

CTA = "<div style='margin-top:60px'><span style='display:inline-block;background:#0E8DFE;color:#fff;border-radius:999px;padding:24px 56px;font-size:44px;font-weight:800'>Link na bio</span></div>"
def txt(name, k, big, ls, n=None, N=None, cta=True, top=280):
    return (name, frame(f"<div class=hd style='top:{top}px'><div class=k>{k}</div><br><div class=big style='font-size:100px;color:#fff'>{big}</div><div class=ls style='margin-top:60px'>{ls}</div>" + (CTA if cta else "") + "</div>", n, N, note=False))

C = dict(
 reveillon=crop("reveillon", "reveillon", 120, 2100), petshop=crop("petshop", "petshop", 120, 2100),
 pausada=crop("pausada", "pausada", 700, 2300), volta=crop("volta", "volta", 700, 2300),
 cancelada=crop("cancelada", "cancelada", 120, 1550), painel=crop("painel", "painel", 160, 1300),
 usuarios=crop("usuarios", "usuarios", 150, 2100), historico=crop("historico", "historico", 100, 2250),
 semana=crop("semana", "semana", 300, 2300), fora=crop("fora", "fora", 100, 1150))

FEED = []
N = 5
FEED += [
 ("l17_c1_1", frame("""<div class=hd style='top:250px'><div class=k>RECLAMAÇÕES · PARTE 5</div><br>
 <div class=big style='font-size:108px;color:#fff'>O que o cliente<br>reclama.</div><br><span class='h1' style='font-size:92px'><span class=pl>E o que o Lomax faz.</span></span>
 <div class=ls style='margin-top:70px'>Frases que aparecem em avaliações de sistemas de atendimento.<br>Arrasta. 👉</div></div>""", 1, N, note=False)),
 post("l17_c1_2", "\"O sistema zerou", "meus contatos.\"", C["historico"], "quem sai perde o acesso, as conversas ficam", 2, N),
 txt("l17_c1_3", "RECLAMAÇÃO: \"A COBRANÇA FOI SURPRESA\"", "Mensalidade<br><span class=pl style='font-size:84px'>fixa.</span>",
     "Sem cobrança por mensagem e sem taxa de implantação.<br>R$ 99,90 por mês com 2 usuários.<br>R$ 49,90 por usuário extra.", 3, N, cta=False),
 post("l17_c1_4", "\"Só me responderam", "no outro dia.\"", C["petshop"], "21h40: o agente de IA mandou o orçamento", 4, N),
 ("l17_c1_5", frame("""<div class=hd style='top:300px'><div class=big style='font-size:96px;color:#fff'>Não acredite.<br><span class=pl style='font-size:96px'>Teste.</span></div>
 <div class=ls style='margin-top:70px'>30 dias grátis, sem cartão,<br>com o agente de IA incluso.<br>Sem fidelidade.</div>""" + CTA + "</div>", 5, N, note=False)),
]
N = 4
FEED += [
 ("l17_c2_1", frame("""<div class=hd style='top:250px'><div class=k>GRAVAÇÕES REAIS DO SISTEMA</div><br>
 <div class=big style='font-size:112px;color:#fff'>À noite,<br>quem responde?</div><br><span class='h1'><span class=pl>Dois jeitos.</span></span>
 <div class=ls style='margin-top:70px'>Com o agente de IA ou com a mensagem fixa.<br>Arrasta. 👉</div></div>""", 1, N, note=False)),
 post("l17_c2_2", "Com o agente de IA:", "o orçamento na hora.", C["petshop"], "1 · pet shop fechado, 21h40", 2, N),
 post("l17_c2_3", "Sem o agente:", "a mensagem fixa.", C["fora"], "2 · loja fechada, 23h10", 3, N),
 ("l17_c2_4", frame("""<div class=hd style='top:280px'><div class=big style='font-size:92px;color:#fff'>Os dois<br><span class=pl style='font-size:92px'>na nuvem.</span></div>
 <div class=ls style='margin-top:70px'>A mensagem de fora do horário vem no plano de R$&nbsp;99,90.<br>O agente de IA: R$ 69,90 por mês com 3.000 respostas.<br>No teste de 30 dias, os dois vêm inclusos.</div>""" + CTA + "</div>", 4, N, note=False)),
]
CHECK = "".join(f"<div class=li><div class=ic style='background:#0E8DFE;color:#fff'>{i}</div><div>{t}</div></div>" for i, t in enumerate([
 "Mensagens rápidas com <b>/</b> pros preços de sempre", "Tabela de preços do agente de IA <b>atualizada</b>",
 "Mensagem de <b>fora do horário</b> escrita", "Cada atendente com o <b>próprio login</b>", "Horários na agenda com <b>confirmação na véspera</b>"], 1))
FEED += [
 post("l17_s1_reveillon", "\"Tem vaga pro Réveillon?\"", "02h40. Respondido.", C["reveillon"]),
 txt("l17_s2_depois_reveillon", "FIM DE ANO", "Organizar depois<br><span class=pl style='font-size:84px'>do Réveillon?</span>",
     "O movimento é agora.<br>Começa o teste hoje: 30 dias grátis, sem cartão,<br>com o agente de IA incluso."),
 post("l17_s3_fora", "23h10. Sem IA?", "Mensagem fixa.", C["fora"]),
 post("l17_s4_petshop", "Banho e tosa às 21h40?", "Orçamento enviado.", C["petshop"]),
 ("l17_s5_checklist", frame(f"<div class=hd style='top:150px'><div class=k>MANDA PRA QUEM ATENDE O WHATSAPP AÍ</div><br><div class=big style='font-size:76px;color:#fff'>5 coisas prontas<br><span class=pl style='font-size:76px'>antes do fim de ano.</span></div><div style='margin:30px 40px 0'>{CHECK}</div></div>", note=False)),
 post("l17_s6_pausada", "A equipe respondeu.", "A IA pausou.", C["pausada"]),
 post("l17_s7_volta", "Devolveu pra IA?", "Ela responde de novo.", C["volta"]),
 post("l17_s8_semana", "Quer remarcar?", "Você sabe na véspera.", C["semana"]),
 txt("l17_s9_natal", "LOMAX CRM", "Feliz<br><span class=pl style='font-size:96px'>Natal.</span>",
     "Obrigado por acompanhar o Lomax em 2026.<br>Boas festas pra você e pra sua equipe.", cta=False),
 post("l17_s10_cancelada", "Cliente respondeu antes?", "A mensagem não saiu.", C["cancelada"]),
 post("l17_s11_painel", "Quem atendeu mais?", "Tá no Painel.", C["painel"]),
 post("l17_s12_vaga", "Saiu uma, entrou outra.", "Sem custo a mais.", C["usuarios"]),
]
ST = [
 story("ls_73_madrugada", "A IA responde de madrugada?", "Responde.", "Com a tabela de preços da sua empresa. De manhã, a equipe continua a conversa.", C["reveillon"]),
 story("ls_74_pausa", "A IA atrapalha a atendente?", "Não.", "Quando alguém da equipe responde, a IA pausa naquela conversa.", C["pausada"]),
 story("ls_75_historico", "A funcionária saiu. Perde as conversas?", "Não.", "Ela perde o acesso. As conversas e o histórico ficam na empresa.", C["historico"]),
 story("ls_76_por_atendente", "Dá pra ver quem atendeu mais?", "Dá.", "No Painel, uma linha por atendente: clientes, agendados, concluídos e perdidos.", C["painel"]),
 story("ls_77_fora", "Sem o agente de IA, quem responde à noite?", "A mensagem fixa.", "Você escreve uma vez, e ela sai sozinha fora do horário.", C["fora"]),
 story("ls_78_vaga", "Trocar a pessoa da vaga custa?", "Não.", "A vaga é da empresa: desativa quem saiu e cadastra a pessoa nova no lugar.", C["usuarios"]),
 story("ls_79_preco_ia", "Quanto custa o agente de IA?", "R$ 69,90", "Por mês, com 3.000 respostas. Precisou de mais? 1.000 respostas por R$ 19,90.", C["petshop"]),
 story("ls_80_cancelada", "O cliente respondeu. A programada sai?", "Não.", "Se o cliente responder antes do horário, ela é cancelada sozinha.", C["cancelada"]),
]
if __name__ == "__main__":
    render_pngs(FEED, "/home/claude/lomax-instagram/2026-12/lote17")
    render_pngs(ST, "/home/claude/lomax-instagram/2026-12/stories10", w=1080, h=1920)
    print(len(FEED), len(ST))
