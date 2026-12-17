"""Lote 17 (base: lote16/reels16.py, que é o lote15/reels15.py com o layout "phonebot"; gravações do lote 4 em 2026-11/videos-sistema/lote4): Reels "uso real" a partir das gravações do Code.
Cada Reel: segmentos da gravação alinhados à narração (tempo da narração -> ponto da gravação; congela o último quadro se faltar),
títulos em PNG transparente por cima, card final de 3 s, trilha baixa por baixo, -14 LUFS."""
import sys, os, subprocess, json
sys.path.insert(0,'/home/claude/lomax-instagram/ferramentas/lote5')
from base import font_faces, ROOT
from playwright.sync_api import sync_playwright
V='/home/claude/lomax-instagram/2026-11/videos-sistema/'
A='/home/claude/l17/aud/'
OUT='/home/claude/lomax-instagram/2026-12/lote17/'
TMP='/home/claude/l17/tmp/'
LEAD=0.3; TAIL=0.6; END=3.0
CSS=font_faces()+"""*{margin:0;padding:0;box-sizing:border-box}html,body{width:1080px;height:1920px;background:transparent;font-family:Barlow}
.t{position:absolute;left:50px;right:50px;top:58px;text-align:center;color:#fff;font-weight:900;font-style:italic;font-size:86px;line-height:1.02;letter-spacing:-2px;text-shadow:0 4px 18px rgba(0,0,0,.35)}
.p{display:inline-block;background:#0E8DFE;border-radius:22px;padding:2px 26px 12px;transform:rotate(-1.5deg);margin-top:8px}
.tag{position:absolute;left:0;right:0;bottom:22px;text-align:center;color:#8fa6c4;font-size:28px;font-weight:600;letter-spacing:.5px}
.end{position:absolute;inset:0;background:#0A192C;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;padding:0 60px}
.end .a{font-weight:900;font-style:italic;font-size:92px;line-height:1.04;letter-spacing:-2px}
.end .b{font-size:44px;margin-top:44px;color:#c9d6e8;line-height:1.35}
.end .c{margin-top:60px;background:#0E8DFE;border-radius:999px;padding:26px 64px;font-size:50px;font-weight:800}
.end img{height:70px;margin-top:90px}
"""
def h(body): return f"<!doctype html><html><head><meta charset=utf-8><style>{CSS}</style></head><body>{body}</body></html>"
def title(a,b): return h(f"<div class=t>{a}<br><span class=p>{b}</span></div>")
def tag(): return h("<div class=tag>Gravação real do Lomax · empresa de teste, dados fictícios</div>")
def end(a,b,c,d): return h(f"<div class=end><div class=a>{a}<br><span style='color:#0E8DFE'>{b}</span></div><div class=b>{c}</div><div class=c>{d}</div><img src='file://{ROOT}/logo_on_dark.png'></div>")
def render(items,out):
    os.makedirs(out,exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920})
        for n,html in items:
            fp=os.path.abspath(f'{out}/{n}.html'); open(fp,'w').write(html); pg.goto('file://'+fp); pg.wait_for_timeout(300); pg.evaluate("document.fonts.ready")
            pg.screenshot(path=f"{out}/{n}.png",omit_background=True)
        b.close()
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))

def mask(w,h,r,path):
    from PIL import Image, ImageDraw
    im=Image.new('L',(w,h),0); ImageDraw.Draw(im).rounded_rectangle([0,0,w-1,h-1],r,fill=255); im.save(path)

def build(c):
    n=c['name']; d=f"{TMP}{n}/"; os.makedirs(d,exist_ok=True)
    nar=A+c['audio']; nd=dur(nar); vend=LEAD+nd+TAIL; total=vend+END
    items=[(f"t{i}",title(a,b)) for i,(t0,t1,a,b) in enumerate(c['titles'])]+[("tag",tag()),("end",end(*c['end']))]
    render(items,d)
    src=c['src'] if c['src'].startswith('/') else V+c['src']; segs=c['segs']; layout=c.get('layout','phone')
    if layout=='phone':
        W,H,X,Y=800,1532,140,316; pre=f"crop=1170:2240:0:0,scale={W}:{H},setsar=1"; mask(W,H,44,d+'mask.png')
    elif layout=='phonebot':  # celular, parte de baixo (mostra a barra "Assinando como")
        W,H,X,Y=800,1532,140,316; pre=f"crop=1170:2240:0:292,scale={W}:{H},setsar=1"; mask(W,H,44,d+'mask.png')
    elif layout=='desk9':  # computador: funil em cima, janela da conversa embaixo
        W,H,X,Y=840,1499,120,330
        pre=f"split[l][r];[l]crop=608:420:272:180,scale=840:580,pad=840:588:0:0:color=0x0A192C[l2];[r]crop=520:564:1364:76,scale=840:911[r2];[l2][r2]vstack,setsar=1"; mask(W,H,28,d+'mask.png')
    else:  # computador em tela dividida: as duas colunas de conversa lado a lado
        W,H,X,Y=840,1560,120,304
        pre=f"split[l][r];[l]crop=544:500:416:0,scale=840:772,pad=840:788:0:0:color=0x0A192C[l2];[r]crop=544:500:1376:0,scale=840:772[r2];[l2][r2]vstack,setsar=1"; mask(W,H,28,d+'mask.png')
    fc=[f"[0:v]tpad=stop_mode=clone:stop_duration=15,fps=30,{pre},split={len(segs)}"+''.join(f"[s{i}]" for i in range(len(segs)))]
    for i,(tn,ts) in enumerate(segs):
        t_start=0 if i==0 else LEAD+tn; t_end=vend if i==len(segs)-1 else LEAD+segs[i+1][0]
        ln=t_end-t_start; s0=ts-(LEAD if i==0 else 0)
        fc.append(f"[s{i}]trim=start={max(0,s0):.3f}:duration={ln:.3f},setpts=PTS-STARTPTS[g{i}]")
    fc.append(''.join(f"[g{i}]" for i in range(len(segs)))+f"concat=n={len(segs)}:v=1:a=0,format=rgba[cat]")
    fc.append(f"[cat][1:v]alphamerge[rnd]")
    fc.append(f"color=c=0x0A192C:s=1080x1920:r=30:d={vend:.3f}[bg];[bg][rnd]overlay={X}:{Y}:shortest=1[b0]")
    k=0; inputs=['-i',src,'-loop','1','-i',d+'mask.png']; idx=2
    last='b0'
    inputs+=['-i',d+'tag.png']; fc.append(f"[{last}][{idx}:v]overlay=0:0[k{k}]"); last=f"k{k}"; k+=1; idx+=1
    for i,(t0,t1,a,b) in enumerate(c['titles']):
        e0=0 if t0==0 else LEAD+t0; e1=vend if t1 is None else LEAD+t1
        inputs+=['-i',f"{d}t{i}.png"]; fc.append(f"[{last}][{idx}:v]overlay=0:0:enable='between(t,{e0:.3f},{e1:.3f})'[k{k}]"); last=f"k{k}"; k+=1; idx+=1
    inputs+=['-loop','1','-t',f'{END}','-i',d+'end.png']; ei=idx; idx+=1
    fc.append(f"[{last}]format=yuv420p[main];[{ei}:v]fps=30,format=yuv420p,trim=0:{END},setpts=PTS-STARTPTS[endc];[main][endc]concat=n=2:v=1:a=0[vout]")
    inputs+=['-i',nar,'-i',A+'music.mp3']; ni=idx; mi=idx+1
    fc.append(f"[{ni}:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad,atrim=0:{total:.3f},aformat=channel_layouts=stereo[vo]")
    fc.append(f"[{mi}:a]atrim=0:{total:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,volume='if(lt(t,{vend:.3f}),0.13,0.42)':eval=frame,afade=t=out:st={total-1.2:.3f}:d=1.2[mu]")
    fc.append(f"[vo][mu]amix=inputs=2:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[aout]")
    os.makedirs(OUT,exist_ok=True)
    cmd=['ffmpeg','-v','error','-y',*inputs,'-filter_complex',';'.join(fc),'-map','[vout]','-map','[aout]','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-t',f'{total:.3f}','-movflags','+faststart',OUT+n+'.mp4']
    subprocess.run(cmd,check=True); return OUT+n+'.mp4', total

TAG_END_IA='30 dias grátis, com o agente incluso'
TEND='Teste 30 dias grátis, sem cartão'
R=[
 dict(name='l17_r1_reveillon',src='lote4/08_pousada_reveillon.mp4',audio='r1.mp3',
  segs=[(0,3.2),(1.8,4.3),(3.6,6.0),(7.9,11.5)],
  titles=[(0,3.6,'"Tem vaga pro','Réveillon?"'),(3.6,6.2,'02h40.','Recepção fechada.'),(6.2,11.9,'A IA responde','com a tabela.'),(11.9,None,'De manhã, a equipe','confirma a reserva.')],
  end=('Réveillon chegando?','Ninguém no vácuo.','Agente de IA atende de madrugada, com a sua tabela<br>'+TAG_END_IA,'Link na bio')),
 dict(name='l17_r2_pet_shop',src='lote4/04_ia_pet_shop.mp4',audio='r2.mp3',
  segs=[(0,3.1),(1.8,4.4),(3.4,6.1),(6.1,11.6)],
  titles=[(0,3.4,'21h40. Quanto é','o banho e tosa?'),(3.4,6.1,'Pet shop','fechado.'),(6.1,9.0,'A IA responde','sozinha.'),(9.0,None,'Preço por porte,','pagamento e táxi dog.')],
  end=('Fechou a loja?','A IA orça.','Orçamento no modelo da sua empresa, fora do horário<br>'+TAG_END_IA,'Link na bio')),
 dict(name='l17_r3_ia_pausada',src='lote4/01_ia_pausada.mp4',audio='r3.mp3',layout='phonebot',
  segs=[(0,3.4),(3.68,5.5),(5.8,9.6),(8.0,11.9),(10.0,16.5)],
  titles=[(0,2.9,'A IA responde por cima','da atendente?'),(2.9,5.8,'A atendente','respondeu.'),(5.8,8.0,'A IA saiu','da frente.'),(8.0,10.0,'Devolver','para a IA.'),(10.0,None,'E ela volta','a responder.')],
  end=('A equipe respondeu?','A IA pausa.','Volta para a IA com um toque<br>'+TAG_END_IA,'Link na bio')),
 dict(name='l17_r4_programada_cancelada',src='lote4/02_programada_cancelada.mp4',audio='r4.mp3',
  segs=[(0,5.3),(2.4,10.3),(4.28,13.6)],
  titles=[(0,2.4,'Programou pra','amanhã às 9h?'),(2.4,4.28,'O cliente respondeu','antes.'),(4.28,6.16,'Cancelada','sozinha.'),(6.16,None,'Ninguém cobra','quem já respondeu.')],
  end=('Cliente respondeu?','Ela não sai.','Mensagem programada que se cancela sozinha<br>'+TEND,'Link na bio')),
 dict(name='l17_r5_painel',src='lote4/03_painel_por_atendente.mp4',audio='r5.mp3',
  segs=[(0,11.0),(2.64,3.4),(5.48,8.0),(8.04,10.6),(11.44,15.5)],
  titles=[(0,2.64,'Quem atendeu mais','essa semana?'),(2.64,5.48,'Painel.','7 dias.'),(5.48,8.04,'Uma linha','por atendente.'),(8.04,11.44,'Agendou, concluiu,','perdeu.'),(11.44,None,'E quem tá','esperando agora.')],
  end=('Cada atendente','numa linha.','Painel com a tabela "Por atendente"<br>'+TEND,'Link na bio')),
 dict(name='l17_r6_funcionaria_saiu',src='lote4/05_trocar_pessoa_da_vaga.mp4',audio='r6.mp3',
  segs=[(0,19.9),(3.6,3.7),(5.72,9.0),(7.6,13.6),(9.36,17.6)],
  titles=[(0,3.6,'"A funcionária saiu e','levou os clientes."'),(3.6,5.72,'Desativa','o acesso.'),(5.72,9.36,'Pessoa nova,','mesma vaga.'),(9.36,None,'As conversas','ficam na empresa.')],
  end=('A pessoa sai.','O cliente fica.','Troca a pessoa da vaga sem custo a mais<br>'+TEND,'Link na bio')),
 dict(name='l17_r7_agenda_semana',src='lote4/06_agenda_semana.mp4',audio='r7.mp3',
  segs=[(0,3.4),(2.0,5.4),(4.4,12.0),(6.36,17.0),(9.68,20.0)],
  titles=[(0,2.0,'Quem vem amanhã','já confirmou?'),(2.0,4.4,'A semana','inteira.'),(4.4,6.36,'Um selo','em cada horário.'),(6.36,9.68,'Confirmado. Aguardando.','Quer remarcar.'),(9.68,None,'Confirmação','na véspera.')],
  end=('Quem confirmou?','Tá na agenda.','Agenda da semana + confirmação na véspera<br>'+TEND,'Link na bio')),
]
if __name__=='__main__':
    only=sys.argv[1:]
    for c in R:
        if only and c['name'] not in only: continue
        f,t=build(c); print(f, round(t,2))
