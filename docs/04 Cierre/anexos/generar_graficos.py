"""Render evidence charts with ReportLab; inputs identify observed vs simulated."""
from pathlib import Path
from reportlab.graphics.shapes import Drawing,Rect,Line,String,PolyLine,Polygon,Circle
from reportlab.graphics import renderSVG,renderPDF
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from datetime import date
import json,csv,textwrap,shutil

HERE=Path(__file__).resolve().parent
DATA=HERE.parent/'evidencias';OUT=DATA/'graficos';OUT.mkdir(parents=True,exist_ok=True)
TMP=HERE/'render-graficos';TMP.mkdir(exist_ok=True)
FONT='Helvetica';BOLD='Helvetica-Bold'
if Path(r'C:\Windows\Fonts\arial.ttf').is_file():
 pdfmetrics.registerFont(TTFont('ClosureArial',r'C:\Windows\Fonts\arial.ttf'))
 pdfmetrics.registerFont(TTFont('ClosureBold',r'C:\Windows\Fonts\arialbd.ttf'))
 FONT='ClosureArial';BOLD='ClosureBold'
N=colors.HexColor('#20334e');B=colors.HexColor('#2162ad');G=colors.HexColor('#218267');A=colors.HexColor('#b67816');R=colors.HexColor('#b02c36');GRAY=colors.HexColor('#697789');LIGHT=colors.HexColor('#e8eef5')
series=list(csv.DictReader((DATA/'flujo-diario-jira.csv').open(encoding='utf-8')))
for row in series:
 for k in row:
  if k!='fecha':row[k]=int(row[k])
issues=json.loads((DATA/'jira-issues-sanitizado.json').read_text(encoding='utf-8'))['issues']
case=json.loads((DATA/'evm-escenario-simulado.json').read_text(encoding='utf-8'))
def text(d,x,y,s,size=12,color=N,bold=False):d.add(String(x,y,s,fontName=BOLD if bold else FONT,fontSize=size,fillColor=color))
def base(title,subtitle,kind='REAL / datos exportados de Jira'):
 d=Drawing(1080,660);d.add(Rect(0,0,1080,660,fillColor=colors.white,strokeColor=None))
 text(d,35,621,title,23,bold=True);text(d,35,592,subtitle,12,GRAY)
 text(d,35,23,kind+' · EcoLogística Huancayo · corte 20/11/2026',11,R if 'SIMUL' in kind else GRAY)
 return d
def axes(d,maxy,n=6):
 x0,y0,x1,y1=95,110,1010,540
 for j in range(n+1):
  y=y0+(y1-y0)*j/n;d.add(Line(x0,y,x1,y,strokeColor=LIGHT))
  text(d,32,y-4,str(round(maxy*j/n,2)),10,GRAY)
 d.add(Line(x0,y0,x0,y1,strokeColor=GRAY));d.add(Line(x0,y0,x1,y0,strokeColor=GRAY))
 return lambda i,count:x0+(x1-x0)*i/max(1,count-1), lambda value:y0+(y1-y0)*value/maxy
def legend(d,entries):
 x=100
 for label,color in entries:
  d.add(Line(x,566,x+25,566,strokeWidth=3,strokeColor=color));text(d,x+32,562,label,11,color);x+=len(label)*6.4+65
def save(d,name):
 renderSVG.drawToFile(d,str(OUT/(name+'.svg')))
 renderPDF.drawToFile(d,str(TMP/(name+'.pdf')))

dates=[r['fecha'] for r in series]
def date_ticks(d,xf,count):
 for i in sorted({0,len(dates)//4,len(dates)//2,3*len(dates)//4,len(dates)-1}):text(d,xf(i,count)-22,85,dates[i][5:],10,GRAY)

d=base('Burnup del registro Jira','Alcance estimado y trabajo en estado Done; no es valor ganado monetario.')
xf,yf=axes(d,90)
for key,color in [('alcance_sp',GRAY),('finalizados_sp',G)]:d.add(PolyLine([v for i,r in enumerate(series) for v in (xf(i,len(series)),yf(r[key]))],strokeColor=color,strokeWidth=3))
date_ticks(d,xf,len(series));legend(d,[('Alcance SP',GRAY),('Finalizados SP',G)]);text(d,95,60,'Al corte: 68/84 SP en Done. Los cambios tardíos reflejan el registro, no horas de trabajo.',12)
save(d,'01-burnup-real')

d=base('Burndown observado y referencia propuesta','La línea ideal es didáctica; no sustituye una línea base autorizada. Fecha de examen: 04/12.','OBSERVADO JIRA + REFERENCIA DIDÁCTICA')
xf,yf=axes(d,90);start=date.fromisoformat(dates[0]);deadline=date(2026,12,4);total=(deadline-start).days
d.add(PolyLine([v for i,r in enumerate(series) for v in (xf(i,total+1),yf(r['restantes_sp']))],strokeColor=B,strokeWidth=3))
d.add(Line(xf(0,total+1),yf(84),xf(total,total+1),yf(0),strokeColor=A,strokeWidth=2,strokeDashArray=[7,4]))
for i in [0,14,28,42,total]:text(d,xf(i,total+1)-20,85,(start.fromordinal(start.toordinal()+i)).isoformat()[5:],10,GRAY)
legend(d,[('Restantes registrados SP',B),('Referencia no aprobada 84 a 0',A)]);text(d,95,60,'La curva real termina el 20/11 en 16 SP; no se extrapolan finalizaciones futuras.',12)
save(d,'02-burndown-real-referencia')

d=base('Flujo acumulado de elementos Jira','Reproducción diaria de estados desde el historial; excluye épicas y EHAPP-25.')
xf,yf=axes(d,18)
lower=[0]*len(series)
for key,color in [('finalizadas',G),('en_curso',A),('por_hacer',B)]:
 upper=[lower[i]+r[key] for i,r in enumerate(series)]
 points=[v for i,val in enumerate(upper) for v in (xf(i,len(series)),yf(val))]+[v for i in reversed(range(len(series))) for v in (xf(i,len(series)),yf(lower[i]))]
 d.add(Polygon(points,fillColor=color,strokeColor=colors.white,strokeWidth=.5));lower=upper
date_ticks(d,xf,len(series));legend(d,[('Finalizadas',G),('En curso',A),('Por hacer',B)]);text(d,95,60,'20/11: 13 finalizadas, 4 en curso, 0 por hacer. Las categorías provienen del tablero.',12)
save(d,'03-flujo-acumulado-real')

d=base('Kanban reconstruido del corte real','Diagrama propio desde API Jira; no es una captura de pantalla nativa ni un sprint cerrado.')
for col,(category,label,color) in enumerate([('new','Por hacer',B),('indeterminate','En curso',A),('done','Finalizada',G)]):
 x=35+col*350;rows=[i for i in issues if i['statusCategory']==category]
 d.add(Rect(x,70,330,490,fillColor=colors.HexColor('#f5f8fb'),strokeColor=LIGHT));d.add(Rect(x,520,330,40,fillColor=color,strokeColor=None));text(d,x+12,534,f'{label}: {len(rows)}',16,colors.white,True)
 if not rows:text(d,x+15,478,'Sin elementos en este corte',12,GRAY)
 for j,i in enumerate(rows):
  y=495-j*30;text(d,x+12,y,f"{i['key']} · {i['summary'].split(' — ')[0]} · {i['storyPoints']} SP",11)
text(d,35,45,'Concentración pendiente: EHAPP-18, EHAPP-22, EHAPP-23 y EHAPP-24 (Sprint 6).',12)
save(d,'04-kanban-reconstruido')

d=base('Tendencia de EVM: ejemplo de cálculo','SIMULACIÓN ACADÉMICA. PV/EV/AC son supuestos; no gastos ni valor aceptado reales.','SIMULACIÓN / no ejecución financiera real')
xf,yf=axes(d,500)
first=date.fromisoformat(case['serie'][0]['fecha']);span=(date.fromisoformat(case['serie'][-1]['fecha'])-first).days
for key,color in [('pv',B),('ev',G),('ac',R)]:d.add(PolyLine([v for r in case['serie'] for v in (xf((date.fromisoformat(r['fecha'])-first).days,span+1),yf(float(r[key])/1000))],strokeColor=color,strokeWidth=3))
for r in case['serie']:text(d,xf((date.fromisoformat(r['fecha'])-first).days,span+1)-32,85,r['fecha'][5:],12,GRAY)
legend(d,[('PV simulado',B),('EV simulado',G),('AC simulado',R)]);text(d,95,60,'Eje vertical: miles de soles del escenario. No convertir SP de Jira en moneda.',12)
save(d,'05-evm-simulado')

d=base('Relación SPI / CPI del escenario EVM','SIMULACIÓN. Tamaño uniforme: CSI real no medido; no se inventa satisfacción.','SIMULACIÓN / CSI no medido')
x0,y0=100,110;x1,y1=1010,540
fx=lambda v:x0+(v-.85)/.2*(x1-x0);fy=lambda v:y0+(v-.85)/.2*(y1-y0)
for n in range(5):
 val=.85+n*.05;d.add(Line(fx(val),y0,fx(val),y1,strokeColor=LIGHT));d.add(Line(x0,fy(val),x1,fy(val),strokeColor=LIGHT));text(d,fx(val)-15,85,f'{val:.2f}',11,GRAY);text(d,52,fy(val)-4,f'{val:.2f}',11,GRAY)
d.add(Line(fx(1),y0,fx(1),y1,strokeColor=A,strokeDashArray=[5,4]));d.add(Line(x0,fy(1),x1,fy(1),strokeColor=A,strokeDashArray=[5,4]))
for i,r in enumerate(case['serie']):
 x=fx(float(r['spi']));y=fy(float(r['cpi']));d.add(Circle(x,y,10,fillColor=[B,G,R][i],strokeColor=colors.white))
 dx,dy=[(-58,24),(-38,-27),(17,18)][i];text(d,x+dx,y+dy,r['fecha'][5:],12,[B,G,R][i])
text(d,500,55,'SPI = EV/PV',12);text(d,40,565,'CPI = EV/AC',12)
save(d,'06-spi-cpi-simulados')

d=base('Indicadores seleccionados: unidades separadas','Las barras no se promedian: éxito de pruebas, SP y cobertura significan cosas diferentes.','REAL / Jira + GitHub + cobertura local')
metrics=[('E2E GitHub 20/11: 30/30',100,G),('Regresiones accesibilidad GitHub: 15/15',100,G),('Jira Done: 68/84 SP',68/84*100,B),('Cobertura combinada backend local 18/11',90.0625,B)]
for j,(label,value,color) in enumerate(metrics):
 y=490-j*100;text(d,50,y+32,label,16);d.add(Rect(50,y,870,18,fillColor=LIGHT,strokeColor=None));d.add(Rect(50,y,870*value/100,18,fillColor=color,strokeColor=None));text(d,935,y+2,f'{value:.2f} %',14,color)
text(d,50,70,'No hay puntaje SUS ni CSI humano. Los 68 SP no representan 80,95 % de aceptación docente.',12)
save(d,'07-indicadores-verificados')

d=base('Radiador de retrospectiva consolidada','Elaborado al corte desde retrospectivas existentes; no prueba una reunión de cierre celebrada.','RECONSTRUCCIÓN / retrospectivas documentadas')
cols=[('Mantener',G,['Conservar datos y evidencia','Contrastar UI, API y base','Probar rechazo sin escritura','Mantener historia del fallo']),('Mejorar',A,['Registrar tiempos y costos','No confundir prueba con SUS','Acordar calendario real','No depender solo de health']),('Acciones',B,['Jordy: reunir SUS real','Jordy: automatizar CD Wasmer','Jordy: registrar EVM real','Jordy: grabar video final'])]
for j,(title,color,rows) in enumerate(cols):
 x=35+j*350;d.add(Rect(x,115,330,430,fillColor=colors.HexColor('#f5f8fb'),strokeColor=LIGHT));d.add(Rect(x,495,330,50,fillColor=color,strokeColor=None));text(d,x+15,512,title,18,colors.white,True)
 for n,row in enumerate(rows):
  for z,line in enumerate(textwrap.wrap(row,33)):text(d,x+15,450-n*76-z*18,line,14)
save(d,'08-retrospectiva-consolidada')

d=base('Mood Chart individual: sin puntuaciones','Jordy es el único integrante. No se proporcionaron valoraciones de ánimo.','SIN DATOS / instrumento individual')
xf,yf=axes(d,5,5)
for i,label in enumerate(['Sprint 1','Sprint 2','Sprint 3','Actual']):
 x=xf(i,4);text(d,x-25,85,label,12,GRAY)
 text(d,x-35,320,'Sin registro',13,GRAY)
text(d,95,60,'No hay línea ni caritas porque no se puede inferir ánimo de errores, commits o tests.',12)
save(d,'09-mood-sin-datos')
print('Gráficos SVG y PDF preparados:',9)
