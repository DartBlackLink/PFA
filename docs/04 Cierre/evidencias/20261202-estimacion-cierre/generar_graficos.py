from pathlib import Path
from datetime import date
from math import sqrt
import csv,json
from reportlab.graphics.shapes import Drawing,Rect,Line,PolyLine,Circle,String
from reportlab.graphics import renderSVG,renderPDF
from reportlab.lib import colors

P=Path(__file__).resolve().parent
BLUE='#286a9c';TEAL='#237966';AMBER='#a76b22';INK='#203247';GRAY='#64748b';LIGHT='#dce3eb'
def text(d,x,y,s,size=13,color=INK):d.add(String(x,y,s,fontName='Helvetica',fontSize=size,fillColor=colors.HexColor(color)))
def base(title,subtitle):
 d=Drawing(1100,650);d.add(Rect(0,0,1100,650,fillColor=colors.white,strokeColor=None));text(d,35,607,title,24);text(d,35,575,subtitle,14);return d
def save(d,name):renderSVG.drawToFile(d,str(P/(name+'.svg')));renderPDF.drawToFile(d,str(P/(name+'.pdf')))
with (P/'evm-entradas-referencia.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
d=base('EVM con importes de referencia - BAC S/5 500','Ejercicio de cálculo preparado al 02/12/2026; no es un registro de desembolsos o aceptación.')
x0,x1,y0,y1=110,1010,145,510;first=date.fromisoformat(rows[0]['fecha']);span=(date.fromisoformat(rows[-1]['fecha'])-first).days
xf=lambda r:x0+(date.fromisoformat(r['fecha'])-first).days/span*(x1-x0)
yf=lambda amount:y0+float(amount)/6000*(y1-y0)
for n in range(7):
 value=n*1000;y=yf(value);d.add(Line(x0,y,x1,y,strokeColor=colors.HexColor(LIGHT)));text(d,43,y-4,f'{value:,}'.replace(',',' '),12,GRAY)
for row in rows:text(d,xf(row)-29,118,row['fecha'][5:],12,GRAY)
for key,label,color,start in [('pv_acumulado','PV de referencia',BLUE,115),('ev_acumulado','EV del ejemplo',TEAL,390),('ac_acumulado','AC de cálculo',AMBER,660)]:
 d.add(PolyLine([p for row in rows for p in (xf(row),yf(row[key]))],strokeColor=colors.HexColor(color),strokeWidth=3))
 for row in rows:d.add(Circle(xf(row),yf(row[key]),4,fillColor=colors.HexColor(color),strokeColor=colors.white))
 d.add(Line(start,543,start+26,543,strokeColor=colors.HexColor(color),strokeWidth=3));text(d,start+33,538,label,13,color)
text(d,43,520,'PEN',12,GRAY);text(d,35,72,'Los tres cortes se modelaron al elaborar la estimación; no son partes contables históricos.',13)
text(d,35,43,'AC ejecutado sin registro. EV del ejemplo no acredita aprobación monetaria de entregables.',13)
save(d,'01-evm-referencia')
r=json.loads((P/'evm-resultados-referencia.json').read_text(encoding='utf-8'));spi=float(r['acumulado_actual']['spi']);cpi=float(r['acumulado_actual']['cpi']);csi=81.25
data={'fecha_elaboracion':'2026-12-02','tipo':'EJEMPLO_DE_CALCULO','SPI_referencia':str(r['acumulado_actual']['spi']),'CPI_referencia':str(r['acumulado_actual']['cpi']),'CSI_ejemplo':'81.25','vector_CSI':[4,5,4,4],'participantes_humanos':0,'encuesta_aplicada':False,'relacion_temporal_observada':False,'formula_area':'radio=3*sqrt(CSI); area proporcional a CSI'}
(P/'burbuja-entradas-referencia.json').write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
d=base('Relación SPI/CPI con tamaño CSI de ejemplo','Importes de referencia y valoración ilustrativa; no es una encuesta aplicada ni costo ejecutado.')
fx=lambda v:110+(v-.85)/.2*850;fy=lambda v:145+(v-.85)/.2*370
for i in range(5):
 v=.85+i*.05;d.add(Line(fx(v),145,fx(v),515,strokeColor=colors.HexColor(LIGHT)));d.add(Line(110,fy(v),960,fy(v),strokeColor=colors.HexColor(LIGHT)));text(d,fx(v)-14,120,f'{v:.2f}',12,GRAY);text(d,63,fy(v)-4,f'{v:.2f}',12,GRAY)
d.add(Line(fx(1),145,fx(1),515,strokeColor=colors.HexColor(AMBER),strokeDashArray=[5,4]));d.add(Line(110,fy(1),960,fy(1),strokeColor=colors.HexColor(AMBER),strokeDashArray=[5,4]))
d.add(Circle(fx(spi),fy(cpi),3*sqrt(csi),fillColor=colors.HexColor(BLUE),strokeColor=colors.white))
text(d,fx(spi)+40,fy(cpi)+4,'CSI de ejemplo: 81,25',15)
text(d,110,535,'CPI = EV/AC (referencia)',13);text(d,450,82,'SPI = EV/PV (referencia)',14)
text(d,35,43,'Vector ilustrativo 4,5,4,4; participantes reales: 0. El dato no representa una opinión recibida.',13)
save(d,'02-burbuja-ejemplo')
print(json.dumps({'figures':2,'BAC_reference':5500,'CSI_human_measurement':False}))
