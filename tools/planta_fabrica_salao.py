"""Planta oficial do salão da fábrica (TSBU, EP03 SC001). Desenhada em código para não variar entre imagens.
Uso: python3 tools/planta_fabrica_salao.py <saida.png>"""
from PIL import Image,ImageDraw,ImageFont
import math,sys
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
f=lambda s,b=False:ImageFont.truetype(FB if b else F,s)
W,L=16.0,36.0;S=60;M=40  # base em alta escala: 60 px/m, margem 40 px
base=Image.new('RGB',(int(W*S+2*M),int(L*S+2*M)),(246,243,236));d=ImageDraw.Draw(base)
def P(x,y): return (M+x*S, M+(L-y)*S)   # x=0 parede das janelas (esquerda); y=0 entrada (embaixo)
def R(x0,y0,x1,y1,**k): a=P(x0,y1);b=P(x1,y0);d.rectangle([a,b],**k)
d.rectangle([P(0,L)[0]-18,P(0,L)[1]-18,P(W,0)[0]+18,P(W,0)[1]+18],fill=(150,70,50));R(0,0,W,L,fill=(232,222,204))
for i in range(1,80): d.line([P(i*0.2,0),P(i*0.2,L)],fill=(224,212,192))
for k in range(8):
    yc=2.25+k*4.5;R(-0.3,yc-1.1,0.02,yc+1.1,fill=(150,190,220));R(W-0.02,yc-1.1,W+0.3,yc+1.1,fill=(150,115,80))
for xc in (4,8,12): R(xc-1.2,L-0.02,xc+1.2,L+0.3,fill=(150,190,220))
R(W-1.4,10,W-0.1,28,outline=(90,90,90),width=5)
for yy in range(10,28,2): d.line([P(W-1.4,yy),P(W-0.1,yy+2)],fill=(120,120,120),width=2)
R(W-3.2,11,W-2.0,16,fill=(190,160,110),outline=(120,90,50),width=3)
for xc in (5.5,10.5):
    for k in range(1,8):
        cx,cy=P(xc,k*4.5);d.ellipse([cx-14,cy-14,cx+14,cy+14],fill=(25,25,25))
d.line([P(7,0),P(9,0)],fill=(232,222,204),width=40)
R(1.2,5.6,1.6,6.8,fill=(120,85,50));d.line([P(1.62,5.6),P(1.62,6.8)],fill=(20,20,20),width=8)
R(1.0,3.0,2.6,4.0,fill=(170,130,90),outline=(90,60,30),width=3)
for (a,b) in [(14.1,6.9),(14.1,7.8),(15.0,6.9),(15.0,7.8),(14.1,8.7)]: R(a,b,a+0.85,b+0.85,fill=(30,30,30),outline=(200,200,200),width=3)
cx,cy=P(14.3,5.9);d.ellipse([cx-75,cy-75,cx+75,cy+75],fill=(255,214,140));d.ellipse([cx-16,cy-16,cx+16,cy+16],fill=(230,160,30),outline=(80,60,0),width=3)
# --- mesa de café (SC002, V170) e escritório do capataz (SC003+, V171) ---
R(0.5,11.0,1.3,15.5,fill=(240,236,226),outline=(90,80,70),width=4)
for yy in (11.4,11.9): cx,cy=P(0.9,yy);d.ellipse([cx-12,cy-12,cx+12,cy+12],fill=(170,170,175),outline=(60,60,60),width=2)
R(11.5,28.2,W,32.5,fill=(214,196,170),outline=(120,70,50),width=6)
d.line([P(11.5,28.2),P(11.5,32.5)],fill=(90,140,180),width=12)
d.line([P(11.5,28.4),P(11.5,29.4)],fill=(240,240,240),width=12)
R(13.0,29.6,14.6,31.0,fill=(250,250,235),outline=(90,60,30),width=3)
cx,cy=P(15.6,31.6);d.ellipse([cx-12,cy-12,cx+12,cy+12],fill=(255,200,120),outline=(120,80,20),width=2)
def pers(x,y,c,n):
    cx,cy=P(x,y);d.ellipse([cx-20,cy-20,cx+20,cy+20],fill=c,outline=(255,255,255),width=3);d.text((cx-9,cy-15),n,font=f(26,True),fill='white')
pers(4.6,6.6,(60,60,80),'C');pers(5.5,6.2,(110,80,50),'M');pers(9.8,6.9,(90,110,60),'O')
d.line([P(4.6,6.6),P(9.8,6.9)],fill=(160,40,40),width=3)
def cam(x,y,ang,lab,col=(200,40,40)):
    cx,cy=P(x,y);a=math.radians(ang)
    d.ellipse([cx-18,cy-18,cx+18,cy+18],fill=col)
    ex,ey=cx+80*math.cos(a),cy-80*math.sin(a);d.line([cx,cy,ex,ey],fill=col,width=6)
    for s in(150,-150): b=a+math.radians(s);d.line([ex,ey,ex+22*math.cos(b),ey-22*math.sin(b)],fill=col,width=6)
    d.text((cx-9,cy-15),lab,font=f(24,True),fill='white')
cam(9.5,0.8,100,'A');cam(4.2,4.2,125,'B');cam(7.6,5.6,170,'C');cam(6.4,8.6,220,'D')
cam(7.2,4.8,150,'E');cam(12.8,8.6,200,'F');cam(3.4,6.0,10,'G');cam(7.4,1.6,90,'H')
# --- vista inteira (26 px/m) ---
im=Image.new('RGB',(2120,1130),(246,243,236));D=ImageDraw.Draw(im)
k=26/S;full=base.resize((int(base.width*k),int(base.height*k)),Image.LANCZOS);fx,fy=100,110;im.paste(full,(fx,fy))
def Q(x,y): return (fx+(M+x*S)*k, fy+(M+(L-y)*S)*k)
D.text((40,20),'FÁBRICA DE 1928 · SALÃO PRINCIPAL · planta oficial V02 · TSBU (EP03)',font=f(30,True),fill=(30,30,30))
D.text((40,62),'16 m × 36 m · pé-direito 7 m · vista de cima: a entrada embaixo, o fundo em cima · janelas só na parede da esquerda e no fundo',font=f(18),fill=(70,70,70))
D.text((Q(2.5,L)[0],Q(0,L)[1]-30),'3 janelas em arco no fundo',font=f(15,True),fill=(20,60,110))
D.text((Q(0,0)[0]-80,Q(0,22)[1]),'JANELAS\nem arco\n(8)',font=f(14,True),fill=(20,60,110))
D.text((Q(W,0)[0]+14,Q(0,31)[1]),'janelas\ntapadas\ncom tábuas',font=f(14),fill=(110,70,40))
D.text((Q(W,0)[0]+14,Q(0,20)[1]),'andaime',font=f(14,True),fill=(60,60,60))
D.text((Q(W,0)[0]+14,Q(0,14)[1]),'pilha de\nmadeira',font=f(14),fill=(110,70,40))
D.text((Q(1.5,0)[0],Q(0,14.6)[1]),'mesa de\ncafé (SC002)',font=f(13,True),fill=(40,40,40))
D.text((Q(11.0,0)[0]-150,Q(0,33.2)[1]),'escritório do capataz (SC003+)',font=f(13,True),fill=(120,50,30))
D.text((Q(11.0,0)[0]-118,Q(0,30.0)[1]),'divisória de\nvidro · porta\n(N50) →',font=f(12),fill=(40,90,140))
D.text((Q(3,0)[0],Q(0,26.4)[1]),'colunas de ferro fundido\n(2 fileiras, a cada 4,5 m)',font=f(13),fill=(40,40,40))
D.text((Q(6.0,0)[0],Q(0,0)[1]+22),'ENTRADA (portas de ferro)',font=f(15,True),fill=(30,30,30))
zx0,zx1,zy0,zy1=0,16.4,1.0,10.6
a,b=Q(zx0,zy1),Q(zx1,zy0);D.rectangle([a,b],outline=(200,40,40),width=3);D.text((b[0]+6,a[1]-2),'zona da\nSC001\n(ampliada)',font=f(14,True),fill=(200,40,40))
D.line([fx+M*k,fy+full.height-8+12,fx+(M+5*S)*k,fy+full.height-8+12],fill=(30,30,30),width=4);D.text((fx+M*k,fy+full.height+8),'5 m',font=f(15),fill=(30,30,30))
# --- ampliação da zona da cena ---
c0,c1=P(zx0-0.6,zy1),P(zx1,zy0);crop=base.crop((int(c0[0]),int(c0[1]),int(c1[0]),int(c1[1])));kz=0.6
crop=crop.resize((int(crop.width*kz),int(crop.height*kz)),Image.LANCZOS);ix,iy=640,120;im.paste(crop,(ix,iy));D.rectangle([ix,iy,ix+crop.width,iy+crop.height],outline=(200,40,40),width=3)
def Z(x,y): p=P(x,y);return (ix+(p[0]-c0[0])*kz, iy+(p[1]-c0[1])*kz)
D.text((ix,iy-30),'AMPLIAÇÃO · a zona da SC001 (o salão de parede a parede, 9,6 m de fundo)',font=f(18,True),fill=(200,40,40))
for (x,y,s,b) in [(0.35,5.45,'cavalete +\nfoto de 1928',True),(2.7,3.6,'cavaletes com plantas',False),(7.6,10.3,'caixas encostadas na\nparede da direita',False),(11.2,4.9,'lâmpada ACESA,\nvirada para Olivia',True),(6.3,6.55,'~5 m ("ten feet" de Maya)',True),(0.35,7.6,'janela',False),(0.35,3.1,'janela',False),(13.0,3.2,'janelas\ntapadas',False)]:
    D.text(Z(x,y),s,font=f(15,b),fill=(150,90,0) if 'lâmpada' in s else (160,40,40) if 'ten' in s else (30,30,30))
lx=1290;ly=110
T=['O QUE O SALÃO É','Tijolo vermelho aparente; colunas de ferro fundido','  preto; piso de tábuas largas e gastas; teto alto de','  vigas de madeira e treliças de aço.','Janelas altas em arco, caixilho de ferro com muitos','  vidros, SÓ na parede da esquerda e no fundo.','  Na da direita: tapadas com tábuas.','Andaime de tubos na parede da direita.','Cavalete com a cópia grande P&B da foto de 1928,','  à esquerda, junto a uma janela, perto da entrada.','Lado de Olivia: caixas pretas de equipamento ENCOSTADAS','  na parede da direita, capacetes brancos em cima; à frente','  delas, a lâmpada de tungstênio em tripé amarelo ACESA.','Luminárias do teto APAGADAS. A última janela da direita,','  no fundo, ainda sem tábuas (obra em andamento).','','LUZ DA SC001: sexta, 24 out., ~9h30, 11 °C,','  céu encoberto, branco e seco. Luz difusa e fria só','  pelas janelas: SEM feixes, SEM sol, SEM sombra dura.','  A única luz quente: o círculo da lâmpada de Olivia.','','PESSOAS: C Claire · M Maya (à direita de Claire)','  · O Olivia, a ~5 m (P37). Claire olha para a DIREITA;','  Olivia para a ESQUERDA.','','CÂMERAS (setas vermelhas):','A SH01 geral, da entrada · 24 mm','B SH02 as botas, rente ao chão · 50 mm','C SH03/04/09 Claire e Maya, janela atrás · 35 mm','D SH05/06/08… Claire, de baixo · 50/85 mm','E SH07/14/33 Maya · 50 mm','F SH11/12/17… Olivia, através das caixas · 85 mm','G SH13/34 por cima do ombro de Claire · 50 mm','H SH23 a piada, geral de lado · 35 mm','','MESA DE CAFÉ (SC002): parede das janelas, ~11–15 m.','ESCRITÓRIO DO CAPATAZ (SC003+, V171): no fundo, na','  parede da direita, entre o fim do andaime e a última','  janela sem tábuas; vidro voltado para o salão (vê as','  janelas em arco da esquerda); porta de vidro na ponta','  da divisória do lado da entrada (N50); mesa de luz.']
for i,l in enumerate(T): D.text((lx,ly+i*23),l,font=f(20 if i==0 else 16,i==0 or l.startswith(('LUZ','PESSOAS','CÂMERAS'))),fill=(30,30,30))
im.save(sys.argv[1] if len(sys.argv)>1 else 'TSBU_LOC_FABRICA-SALAO_PLANTA_V01.png')
