from pathlib import Path
import json
from reportlab.graphics.shapes import Drawing,Rect,String,Line
from reportlab.graphics import renderSVG,renderPDF
from reportlab.lib import colors
P=Path(__file__).resolve().parent
r=json.loads((P/'resumen.json').read_text(encoding='utf-8'))
d=Drawing(1100,620)
d.add(Rect(0,0,1100,620,fillColor=colors.white,strokeColor=None))
def txt(x,y,s,size=14,color='#203247'):
 d.add(String(x,y,s,fontName='Helvetica',fontSize=size,fillColor=colors.HexColor(color)))
txt(35,580,'Cinco escenarios automatizados — 23/11/2026',24)
txt(35,550,'0 personas; 0 respuestas SUS; CSI no medido. Resultado técnico, no satisfacción.',15)
scale=max(len(s['checks']) for s in r['escenarios'])
for i,s in enumerate(r['escenarios']):
 y=465-i*72;n=len(s['checks']);txt(35,y+9,s['id']+' · '+s['role']+' · '+str(s['width'])+' px',15)
 d.add(Rect(420,y,500,24,fillColor=colors.HexColor('#e1e7ee'),strokeColor=None))
 d.add(Rect(420,y,500*n/scale,24,fillColor=colors.HexColor('#286a9c'),strokeColor=None))
 txt(940,y+5,str(n)+' controles PASS',13)
for n in range(scale+1):txt(418+500*n/scale,70,str(n),12)
txt(420,40,'Número de controles del escenario (no puntaje humano)',12)
txt(35,105,'5 casos finales aprobados; 14 contextos con intentos preservados. No hubo escrituras operativas.',13)
renderSVG.drawToFile(d,str(P/'radiador-cinco-escenarios.svg'))
renderPDF.drawToFile(d,str(P/'radiador-cinco-escenarios.pdf'))
