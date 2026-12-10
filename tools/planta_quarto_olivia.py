from PIL import Image,ImageDraw,ImageFont
import math
F='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
S=165 # px per meter
W,H=3.2,3.8;ox,oy=260,170
im=Image.new('RGB',(1700,1020),(246,243,236));d=ImageDraw.Draw(im)
def P(x,y): return (ox+x*S, oy+(H-y)*S)  # y=0 near wall (door), y=H far wall (window)
def R(x0,y0,x1,y1,**k): a=P(x0,y1);b=P(x1,y0);d.rectangle([a,b],**k)
f=lambda s,b=False:ImageFont.truetype(FB if b else F,s)
d.text((40,30),'QUARTO DE OLIVIA · planta oficial · TSBU (EP03)',font=f(34,True),fill=(30,30,30))
d.text((40,80),'Quarto alugado num prédio antigo de Nova York · 3,2 m × 3,8 m · pé-direito 2,7 m · vista de cima, a porta embaixo',font=f(20),fill=(70,70,70))
# walls
t=12;d.rectangle([P(0,H)[0]-t,P(0,H)[1]-t,P(W,0)[0]+t,P(W,0)[1]+t],fill=(60,60,60));R(0,0,W,H,fill=(235,228,215))
# floorboards
for i in range(1,32): x=i*0.1;d.line([P(x,0),P(x,H)],fill=(225,216,200))
# window far wall
R(0.95,H-0.0,1.95,H+0.08,fill=(150,190,220));d.line([P(0.95,H+0.04),P(1.95,H+0.04)],fill=(20,20,20),width=3)
d.text((P(0.95,H)[0]-10,P(0,H)[1]-52),'JANELA de guilhotina · 1,0 m · moldura escura',font=f(17,True),fill=(20,60,110))
d.text((P(0.95,H)[0]-10,P(0,H)[1]-32),'persiana de rolo branca · lá fora: escada de incêndio e tijolo',font=f(15),fill=(20,60,110))
# radiator
R(1.0,H-0.22,1.9,H-0.05,fill=(140,140,140),outline=(60,60,60));d.text((P(1.0,H-0.22)[0],P(1,H-0.22)[1]+4),'aquecedor',font=f(15),fill=(40,40,40))
# bed right wall, head at window wall
R(W-0.95,H-2.0,W-0.02,H-0.02,fill=(250,250,250),outline=(30,30,30),width=3)
R(W-0.85,H-0.45,W-0.12,H-0.1,fill=(225,225,225),outline=(120,120,120))
R(W-0.95,H-2.0,W-0.02,H-1.65,fill=(205,190,165))
d.text((P(W-0.9,H-1.25)[0],P(0,H-1.25)[1]),'CAMA\nferro preto\n0,9×2,0 m',font=f(17,True),fill=(30,30,30))
d.text((P(W-0.92,H-1.75)[0],P(0,H-1.75)[1]-4),'manta bege',font=f(13),fill=(60,50,40))
# chair left near window
R(0.15,H-0.75,0.6,H-0.3,fill=(170,120,80),outline=(80,50,30),width=2);d.text((P(0.15,H-0.3)[0],P(0,H-0.3)[1]-40),'CADEIRA\n(jaqueta, câmera)',font=f(15,True),fill=(30,30,30))
# suitcases
R(0.85,1.55,1.75,2.15,fill=(110,80,60),outline=(40,30,20),width=2);d.text((P(0.9,2.1)[0],P(0,2.1)[1]+4),'MALA 1\naberta',font=f(15,True),fill=(250,250,250))
R(1.05,0.75,2.05,1.4,fill=(110,80,60),outline=(40,30,20),width=2);d.text((P(1.1,1.35)[0],P(0,1.35)[1]+4),'MALA 2\naberta',font=f(15,True),fill=(250,250,250))
# bag by door
R(0.15,0.2,0.65,0.5,fill=(100,110,70),outline=(40,45,25),width=2);d.text((P(0.15,0.5)[0],P(0,0.5)[1]-22),'bolsa de câmera',font=f(14),fill=(30,30,30))
# door near wall left part, opening inward
x0,x1=0.75,1.6;d.line([P(x0,0),P(x1,0)],fill=(235,228,215),width=26)
d.line([P(x0,0),P(x0,0.85)],fill=(60,40,20),width=6)
d.arc([P(x0-0.85,0.85)[0],P(0,0.85)[1],P(x0+0.85,0)[0],P(0,-0.85)[1]],start=270,end=360,fill=(120,100,80),width=2)
d.text((P(x0,0)[0]-10,P(0,0)[1]+22),'PORTA (abre para dentro, contra a parede da esquerda)',font=f(17,True),fill=(30,30,30))
# camera markers
def cam(x,y,ang,lab,col=(200,40,40)):
    cx,cy=P(x,y);a=math.radians(ang)
    d.ellipse([cx-12,cy-12,cx+12,cy+12],fill=col)
    ex,ey=cx+70*math.cos(a),cy-70*math.sin(a);d.line([cx,cy,ex,ey],fill=col,width=5)
    for s in(150,-150): b=a+math.radians(s);d.line([ex,ey,ex+18*math.cos(b),ey-18*math.sin(b)],fill=col,width=5)
    d.text((cx-8,cy-10),lab.split(' ')[0],font=f(15,True),fill='white')
cam(1.25,0.15,80,'A · SH01 (da porta)')
cam(W-0.5,H-1.2,165,'B · SH03 (sob a cama)')
cam(1.45,H-0.9,90,'C · SH06 (janela)')
cam(0.5,1.2,40,'D · SH02 (malas)')
cam(0.35,H-1.3,15,'E · SH11 (perfil)')
cam(1.4,2.7,270,'F · contraplano (para a porta)')
# legend
lx=900;ly=170
d.text((lx,ly),'O QUE O QUARTO É',font=f(22,True),fill=(30,30,30))
L=['Paredes cinza-azuladas, VAZIAS: nada pendurado, nenhuma estante.','Piso de tábuas escuras e gastas.','Uma só janela: estreita, de guilhotina, moldura quase preta,','  persiana de rolo branca meio baixada; escada de incêndio e tijolo lá fora.','Aquecedor de ferro cinza sob a janela.','Cama de solteiro de ferro preto na parede da direita, cabeceira na janela.','Duas malas de couro marrom ABERTAS e cheias no chão: nada desfeito.','Cadeira de madeira com a jaqueta verde-oliva; a câmera no assento.','Bolsa de câmera de lona verde junto à porta.','Nenhuma luz acesa, nenhuma mesa, nenhum armário, nenhuma TV.','','LUZ DO EP03 (CO): sexta, 24 out., ~6h50, céu encoberto e seco;','  luz fria azul-acinzentada só pela janela.','','CÂMERAS (setas vermelhas):','','A  SH01: da porta, para a janela','B  SH03: de baixo da cama, para a sala','C  SH06: junto à janela, por cima do ombro','D  SH02: as malas, à altura do joelho','E  SH11: de lado, Olivia de perfil para a janela','F  contraplano: da janela para a porta','','Exceção aceita (custo): o SH11 mostra a janela mais larga.','  Nos próximos planos, vale a janela desta planta.']
for i,l in enumerate(L): d.text((lx,ly+40+i*30),l,font=f(18),fill=(40,40,40))
# scale
d.line([P(0,0)[0],P(0,0)[1]+70,P(1,0)[0],P(1,0)[1]+70],fill=(30,30,30),width=4);d.text((P(0,0)[0],P(0,0)[1]+78),'1 m',font=f(16),fill=(30,30,30))
im.save('TSBU_LOC_QUARTO-OLIVIA_PLANTA_V01.png')
