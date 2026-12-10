"""Lote 16 (base: lote15/reels15.py; gravações do lote 3 em 2026-11/videos-sistema/lote3): Reels "uso real" a partir das gravações do Code (2026-11/videos-sistema).
Cada Reel: segmentos da gravação alinhados à narração (tempo da narração -> ponto da gravação; congela o último quadro se faltar),
títulos em PNG transparente por cima, card final de 3 s, trilha baixa por baixo, -14 LUFS."""
import sys, os, subprocess, json
sys.path.insert(0,'/home/claude/lomax-instagram/ferramentas/lote5')
from base import font_faces, ROOT
from playwright.sync_api import sync_playwright
V='/home/claude/lomax-instagram/2026-11/videos-sistema/'
A='/home/claude/l16/aud/'
OUT='/home/claude/lomax-instagram/2026-12/lote16/'
TMP='/home/claude/l16/tmp/'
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
 dict(name='l16_r1_domingo',src='lote3/01_ia_domingo.mp4',audio='r1.mp3',
  segs=[(0,3.2),(7.8,11.9)],
  titles=[(0,2.2,'"Só me responderam','na segunda."'),(2.2,7.8,'Domingo.','Loja fechada.'),(7.8,None,'A IA respondeu','com a tabela da loja.')],
  end=('Domingo também','tem resposta.','Agente de IA do Lomax<br>'+TAG_END_IA,'Link na bio')),
 dict(name='l16_r2_implantacao',src='/home/claude/l16/tmp/05_cadastro_completo.mp4',audio='r3.mp3',
  segs=[(0,3.2),(3.1,9.4),(4.96,16.8),(7.6,34.2),(8.6,40.2),(9.45,46.9)],
  titles=[(0,3.0,'"A implantação','não terminou."'),(3.0,7.5,'Aqui começa','pelo celular.'),(7.5,9.4,'Conecta','pelo código.'),(9.4,None,'1ª conversa','já no funil.')],
  end=('Sem implantação.','Sem taxa.','Cadastro e conexão pelo celular, suporte grátis<br>'+TEND,'Link na bio')),
 dict(name='l16_r3_agendar',src='lote3/02_agendar_pelo_card.mp4',audio='r2.mp3',
  segs=[(0,3.0),(2.16,5.4),(4.48,9.8),(6.64,12.0),(8.2,19.6),(9.8,21.0)],
  titles=[(0,2.1,'Cliente pediu','horário?'),(2.1,6.6,'Marca','pelo card.'),(6.6,9.8,'Já aparece','na agenda.'),(9.8,None,'Confirmação','na véspera.')],
  end=('Marcou pelo card?','Tá na agenda.','Agenda + confirmação automática na véspera<br>'+TEND,'Link na bio')),
 dict(name='l16_r4_prometeram_ia',src='lote3/06_tabela_de_precos.mp4',audio='r4.mp3',
  segs=[(0,3.4),(2.68,6.0),(5.4,10.8),(7.18,17.0),(9.58,22.9)],
  titles=[(0,2.6,'"Prometeram IA','e não entregaram."'),(2.6,7.1,'Sobe a planilha','de preços.'),(7.1,9.5,'A paciente','pergunta.'),(9.5,None,'A IA responde','com o preço novo.')],
  end=('Não acredita?','Testa antes.','Agente de IA com a tabela de preços da sua empresa<br>'+TAG_END_IA,'Link na bio')),
 dict(name='l16_r5_equipes',src='lote3/07_visibilidade_por_equipe.mp4',audio='r5.mp3',
  segs=[(0,2.5),(6.96,9.6),(9.88,18.0)],
  titles=[(0,3.1,'O financeiro precisa','ler as vendas?'),(3.1,6.9,'Vendas','só vê vendas.'),(6.9,9.8,'Financeiro','só vê financeiro.'),(9.8,None,'Mesmo número.','Cada equipe no seu funil.')],
  end=('Cada equipe','no seu funil.','Visibilidade por equipe: tudo liberado ou separado<br>'+TEND,'Link na bio')),
 dict(name='l16_r6_programada',src='lote3/08_mensagem_programada.mp4',audio='r6.mp3',
  segs=[(0,3.2),(2.16,7.2),(3.53,10.0),(7.2,19.3)],
  titles=[(0,2.1,'Combinou de','avisar às 15h?'),(2.1,7.1,'Escreve agora.','Programa no card.'),(7.1,None,'15:00.','Saiu sozinha.')],
  end=('Escreve agora.','Sai na hora certa.','Mensagem programada pelo card<br>'+TEND,'Link na bio')),
 dict(name='l16_r7_senha',src='lote3/04_atendente_novo.mp4',audio='r7.mp3',layout='phonebot',
  segs=[(0,3.5),(2.67,7.7),(4.6,14.0),(5.87,18.2),(7.5,22.6)],
  titles=[(0,2.6,'Ainda passa a senha','pra equipe?'),(2.6,5.8,'Entrou gente nova?','Cadastra.'),(5.8,7.7,'Cada um com','o seu login.'),(7.7,None,'Assinando como','Larissa Campos.')],
  end=('Senha do WhatsApp?','Não passa mais.','Cada atendente com o próprio login<br>'+TEND,'Link na bio')),
]
if __name__=='__main__':
    only=sys.argv[1:]
    for c in R:
        if only and c['name'] not in only: continue
        f,t=build(c); print(f, round(t,2))
