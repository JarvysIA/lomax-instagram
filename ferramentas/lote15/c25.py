"""Lote 15 (26/11): feed e stories com TELAS REAIS das gravações do Code (empresas de teste, dados fictícios).
Carrosséis l15_c1 (Reclamações, parte 3) e l15_c2 (antes de buscar lead novo, olhe os que já chegaram),
posts únicos l15_s1..s3, stories ls_58..ls_64. Usa os helpers de ../lote14/c23.py."""
import sys, os
F = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(F, "lote14")); sys.path.insert(0, os.path.join(F, "lote5"))
import c23
from c23 import frame, head, post, story, crop, C, CR, FR
from base import render_pngs
from PIL import Image

def cropw(name, src, box):
    p = f"{CR}{name}.png"; Image.open(FR + src + ".png").crop(box).save(p); return p

C2 = dict(
 lead=crop("lead", "lead_funil", 130, 1930),
 desk=None,
)
def _desk():
    im = Image.open(FR + "desk.png"); L = im.crop((272, 170, 572, 660)); R = im.crop((1364, 76, 1884, 660))
    out = Image.new("RGB", (300 + 16 + 520, 584), (241, 245, 250)); out.paste(L, (0, 0)); out.paste(R, (316, 0))
    p = f"{CR}desk2.png"; out.save(p); return p
C2["desk"] = _desk()
CTA = "<div style='margin-top:60px'><span style='display:inline-block;background:#0E8DFE;color:#fff;border-radius:999px;padding:24px 56px;font-size:44px;font-weight:800'>Link na bio</span></div>"

FEED = []
# ---------- carrossel 1: Reclamações, parte 3 ----------
N = 6
FEED += [
 ("l15_c1_1", frame("""<div class=hd style='top:250px'><div class=k>RECLAMAÇÕES · PARTE 3</div><br>
 <div class=big style='font-size:108px;color:#fff'>O que o cliente<br>reclama.</div><br><span class='h1' style='font-size:92px'><span class=pl>E o que o Lomax faz.</span></span>
 <div class=ls style='margin-top:70px'>Frases que aparecem em avaliações de sistemas de atendimento.<br>Arrasta. 👉</div></div>""", 1, N, note=False)),
 post("l15_c1_2", "\"Só me responderam", "no outro dia.\"", C["madr"], "o agente de IA responde fora do horário", 2, N),
 post("l15_c1_3", "\"Tive que explicar", "tudo de novo.\"", C["transf"], "a transferência leva recado e histórico", 3, N),
 post("l15_c1_4", "\"A extensão derrubou", "meu WhatsApp Web.\"", C2["desk"], "o Lomax é sistema na nuvem, não extensão", 4, N),
 post("l15_c1_5", "\"Me cadastrei e", "não consegui conectar.\"", C["codigo"], "conecta pelo celular, com um código", 5, N),
 ("l15_c1_6", frame("""<div class=hd style='top:300px'><div class=big style='font-size:96px;color:#fff'>Antes de contratar,<br><span class=pl style='font-size:96px'>teste.</span></div>
 <div class=ls style='margin-top:70px'>30 dias grátis, sem cartão,<br>com o agente de IA incluso.<br>Sem fidelidade e sem taxa de implantação.</div>""" + CTA + "</div>", 6, N, note=False)),
]
# ---------- carrossel 2: olhe primeiro os leads que já chegaram ----------
N = 6
FEED += [
 ("l15_c2_1", frame("""<div class=hd style='top:250px'><div class=k>ANTES DE PAGAR MAIS ANÚNCIO</div><br>
 <div class=big style='font-size:100px;color:#fff'>Olhe primeiro<br>quem já chegou.</div>
 <div class=ls style='margin-top:70px'>4 clientes que já estão no seu WhatsApp<br>e costumam ser esquecidos.<br>Arrasta. 👉</div></div>""", 1, N, note=False)),
 post("l15_c2_2", "Quem pediu orçamento", "e sumiu.", C["retorno"], "1 · retorno automático, até 5 vezes", 2, N),
 post("l15_c2_3", "Quem escreveu", "fora do horário.", C["madr"], "2 · o agente de IA responde", 3, N),
 post("l15_c2_4", "Quem veio", "do anúncio.", C["ficha"], "3 · o card mostra de qual anúncio", 4, N),
 post("l15_c2_5", "Quem marcou", "e pode faltar.", C["conf"], "4 · confirmação na véspera", 5, N),
 ("l15_c2_6", frame("""<div class=hd style='top:300px'><div class=big style='font-size:96px;color:#fff'>Lead novo custa.<br><span class=pl style='font-size:96px'>Lead esquecido também.</span></div>
 <div class=ls style='margin-top:70px'>O Lomax lembra desses 4 por você.<br>Teste 30 dias grátis, sem cartão.</div>""" + CTA + "</div>", 6, N, note=False)),
]
# ---------- posts únicos ----------
FEED += [
 post("l15_s1_silencio", "Não perdeu no preço.", "Perdeu no silêncio.", C["loja"]),
 post("l15_s2_computador", "Funil de um lado.", "Conversa do outro.", C2["desk"], "no computador, sem extensão"),
 post("l15_s3_lead_dono", "Lead do anúncio?", "Já chega com dono.", C2["lead"]),
]
# ---------- stories ----------
ST = [
 story("ls_58_instalar", "Precisa instalar algo no computador?", "Não.", "O Lomax abre no navegador, com login. É sistema na nuvem, não extensão."),
 story("ls_59_celular", "Dá pra usar só no celular?", "Dá.", "O WhatsApp conecta pelo celular, com um código, e o CRM funciona por ali.", C["codigo"]),
 story("ls_60_historico", "Transferiu a conversa. Perde o histórico?", "Não.", "Quem recebe vê o histórico inteiro e o recado de quem passou.", crop("st_transf", "transf", 120, 1300)),
 story("ls_61_tabela", "A IA serve pra clínica? E pra loja?", "Serve.", "Ela responde com a tabela de cada empresa: consulta, vestido, troca de óleo.", crop("st_loja", "loja", 380, 1850)),
 story("ls_62_audio_longo", "Áudio de 1 minuto?", "Vira texto.", "Com o agente de IA, o áudio aparece escrito embaixo do player.", crop("st_audio_longo", "audio_longo", 330, 1500)),
 story("ls_63_dono", "Lead do anúncio fica sem dono?", "Já tem dono.", "Com a distribuição automática, ele já cai no funil com um responsável.", crop("st_lead", "lead_funil", 700, 1930)),
 story("ls_64_preco_ia", "Quanto custa o Lomax com a IA?", "R$ 169,80", "Por mês, com 2 usuários e 3.000 respostas do agente. Teste 30 dias grátis, sem cartão."),
]

if __name__ == "__main__":
    render_pngs(FEED, "/home/claude/lomax-instagram/2026-11/lote15")
    render_pngs(ST, "/home/claude/lomax-instagram/2026-11/stories8", w=1080, h=1920)
    print(len(FEED), len(ST))
