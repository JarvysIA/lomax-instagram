"""Checagem de 22/11 (ideia de formato: "os estágios de mandar orçamento", visto num perfil de referência em 19/11).
Recriado do zero, com texto próprio. Só recurso confirmado: retorno automático com o seu texto, em horário comercial, que para quando o cliente responde."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from c23 import frame, render_pngs
N = 7
def stage(n, emoji, title, line, i):
    return (f"l14_c3_{i}", frame(f"""<div class=hd style='top:250px'><div class=k>ESTÁGIO {n} DE 5</div><br>
<div style='font-size:150px;line-height:1'>{emoji}</div>
<div class=big style='font-size:110px;color:#fff;margin-top:30px'>{title}</div>
<div class=ls style='margin-top:50px;font-size:44px'>{line}</div></div>""", i, N, note=False))
S = [
 ("l14_c3_1", frame("""<div class=hd style='top:260px'><div class=k>EM QUAL VOCÊ ESTÁ?</div><br>
<div class=big style='font-size:112px;color:#fff'>Os 5 estágios<br>depois de mandar<br><span class=pl style='font-size:112px'>um orçamento.</span></div>
<div class=ls style='margin-top:70px'>Arrasta. 👉</div></div>""", 1, N, note=False)),
 stage(1, "😎", "Confiança.", "\"Esse fecha. Mandei tudo certinho.\"", 2),
 stage(2, "👀", "O visto.", "Visualizou às 15h12. Não respondeu.", 3),
 stage(3, "🤔", "A dúvida.", "\"Mando outra mensagem? Vai parecer desespero...\"", 4),
 stage(4, "🫠", "O esquecimento.", "Chegaram outros 30 clientes. A conversa desceu na lista.", 5),
 stage(5, "💔", "A descoberta.", "Uma semana depois: \"já fechei com outro\".", 6),
 ("l14_c3_7", frame("""<div class=hd style='top:230px'><div class=k>NO LOMAX</div><br>
<div class=big style='font-size:96px;color:#fff'>O estágio 3<br><span class=pl style='font-size:96px'>é automático.</span></div>
<div class=ls style='margin-top:60px;font-size:42px'>Quem recebeu o orçamento e não respondeu ganha o retorno automático, com o seu texto, em horário comercial. Respondeu? Os próximos param sozinhos.</div>
<div class=ls style='margin-top:40px;color:#fff;font-weight:700'>Teste 30 dias grátis, sem cartão.</div>
<div style='margin-top:50px'><span style='display:inline-block;background:#0E8DFE;color:#fff;border-radius:999px;padding:24px 56px;font-size:44px;font-weight:800'>Link na bio</span></div></div>""", 7, N, note=False)),
]
if __name__ == "__main__":
    out = "/home/claude/lomax-instagram/2026-11/lote14"
    render_pngs(S, out); print(len(S))
