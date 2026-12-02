from pathlib import Path
import json,math
from reportlab.graphics.shapes import Drawing,Rect,Line,Circle,String
from reportlab.graphics import renderSVG,renderPDF
from reportlab.lib import colors
P=Path(__file__).resolve().parent
j=json.loads((P/'csi-ejemplo-simulado.json').read_text(encoding='utf-8'))
d=Drawing(1100,650);d.add(Rect(0,0,1100,650,fillColor=colors.white,strokeColor=None))
def text(x,y,s,size=14,color='#203247'):
 d.add(String(x,y,s,fontName='Helvetica',fontSize=size,fillColor=colors.HexColor(color)))
text(35,605,'SIMULACIÓN: SPI / CPI y tamaño CSI hipotético',24)
text(35,572,'No es medición financiera ni satisfacción obtenida. Participantes reales: 0.',15)
fx=lambda v:110+(v-.85)/.2*850
fy=lambda v:145+(v-.85)/.2*370
for i in range(5):
 v=.85+i*.05;d.add(Line(fx(v),145,fx(v),515,strokeColor=colors.HexColor('#dce3eb')));d.add(Line(110,fy(v),960,fy(v),strokeColor=colors.HexColor('#dce3eb')));text(fx(v)-14,120,f'{v:.2f}',12);text(63,fy(v)-4,f'{v:.2f}',12)
d.add(Line(fx(1),145,fx(1),515,strokeColor=colors.HexColor('#ad7922'),strokeDashArray=[5,4]));d.add(Line(110,fy(1),960,fy(1),strokeColor=colors.HexColor('#ad7922'),strokeDashArray=[5,4]))
x,y=fx(425000/450000),fy(425000/440000)
d.add(Circle(x,y,3*math.sqrt(float(j['CSI_ejemplo'])),fillColor=colors.HexColor('#286a9c'),strokeColor=colors.white))
text(x+40,y+5,'SIM-01: CSI de ejemplo 81,25',15)
text(470,82,'SPI simulado = EV/PV',14);text(110,535,'CPI simulado = EV/AC',13)
text(35,43,'Vector hipotético C1-C4: 4,5,4,4. No respuestas de Jordy ni de cinco personas.',13)
renderSVG.drawToFile(d,str(P/'ejemplo-burbuja-csi-simulado.svg'))
renderPDF.drawToFile(d,str(P/'ejemplo-burbuja-csi-simulado.pdf'))
