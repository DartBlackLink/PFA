from pathlib import Path
from reportlab.graphics.shapes import Drawing,Rect,Line,Circle,String
from reportlab.graphics import renderSVG,renderPDF
from reportlab.lib import colors
P=Path(__file__).resolve().parents[1]/'evidencias/graficos'
d=Drawing(1100,630)
d.add(Rect(0,0,1100,630,fillColor=colors.white,strokeColor=None))
def text(x,y,s,size=14,color='#203247'):
 d.add(String(x,y,s,fontName='Helvetica',fontSize=size,fillColor=colors.HexColor(color)))
text(45,585,'Mood Chart individual: autovaloración actual',24)
text(45,553,'Respuesta directa de Jordy, 20/11/2026: 5 — Muy bueno. Una persona; no es SUS ni CSI.',14)
for value in range(1,6):
 y=125+(value-1)*85;d.add(Line(100,y,1020,y,strokeColor=colors.HexColor('#dce3eb')));text(65,y-5,str(value))
for x,label in [(190,'Sprint 1'),(410,'Sprint 2'),(630,'Sprint 3')]:
 text(x-35,90,label);text(x-45,290,'Sin registro',13,'#64748b')
x=890;y=465;d.add(Circle(x,y,12,fillColor=colors.HexColor('#167760'),strokeColor=colors.white));text(x+22,y-5,'5/5 actual',16,'#167760');text(x-35,90,'20/11/2026')
text(45,40,'No se conectan puntos históricos inexistentes ni se infiere ánimo de errores, commits o pruebas.',13)
renderSVG.drawToFile(d,str(P/'10-mood-actual-20261120.svg'))
renderPDF.drawToFile(d,str(P/'10-mood-actual-20261120.pdf'))
