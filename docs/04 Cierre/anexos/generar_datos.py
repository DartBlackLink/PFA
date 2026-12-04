"""Rebuild recorded Jira flow and a separate, explicitly simulated EVM case."""
from pathlib import Path
from datetime import datetime,date,time,timedelta
from decimal import Decimal,localcontext
from zoneinfo import ZoneInfo
from collections import Counter
import csv,json,shutil,hashlib

HERE=Path(__file__).resolve().parent
STAGE=HERE.parent;CLOSE=STAGE;DATA=CLOSE/'evidencias'
DATA.mkdir(parents=True,exist_ok=True)
ZONE=ZoneInfo('America/Lima')
issues=json.loads((DATA/'jira-issues-sanitizado.json').read_text(encoding='utf-8'))['issues']
hist=json.loads((DATA/'jira-historial-sanitizado.json').read_text(encoding='utf-8'))['histories']
by_key={h['key']:h for h in hist}
assert len(issues)==17 and all(h['complete'] for h in hist)
categories={'10037':'todo','3':'doing','10038':'done'}
def dt(value):return datetime.fromisoformat(value)
def state_at(issue,cut):
 changes=sorted(by_key[issue['key']]['changes'],key=lambda x:x['date'])
 statuses=[x for x in changes if x['field']=='status']
 points=[x for x in changes if x['fieldId']=='customfield_10039']
 status=statuses[0]['from'];sp=Decimal(points[0]['fromString']) if points and points[0]['fromString'] else None
 for change in changes:
  if dt(change['date'])>cut:continue
  if change['field']=='status':status=change['to']
  elif change['fieldId']=='customfield_10039':sp=Decimal(change['toString']) if change['toString'] else None
 return categories[status],sp
start=min(dt(i['created']).astimezone(ZONE).date() for i in issues)
finish=date(2026,11,20)
series=[]
for offset in range((finish-start).days+1):
 day=start+timedelta(days=offset);cut=datetime.combine(day,time.max,ZONE)
 counts=Counter();total=Decimal(0);done=Decimal(0);unestimated=0
 for issue in issues:
  if dt(issue['created'])>cut:continue
  status,sp=state_at(issue,cut);counts[status]+=1
  if sp is None:unestimated+=1
  else:
   total+=sp
   if status=='done':done+=sp
 series.append({'fecha':day.isoformat(),'por_hacer':counts['todo'],'en_curso':counts['doing'],'finalizadas':counts['done'],'total_elementos':sum(counts.values()),'alcance_sp':int(total),'finalizados_sp':int(done),'restantes_sp':int(total-done),'sin_estimacion':unestimated})
final=series[-1]
assert (final['finalizadas'],final['en_curso'],final['alcance_sp'],final['finalizados_sp'])==(13,4,84,68)
for issue in issues:
 category,sp=state_at(issue,datetime.combine(finish,time.max,ZONE))
 assert category=={'done':'done','indeterminate':'doing','new':'todo'}[issue['statusCategory']]
 assert sp==issue['storyPoints']
def write_json(path,data):path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def write_csv(path,rows):
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Selected input exports already live in DATA; do not overwrite them.
write_csv(DATA/'flujo-diario-jira.csv',series)
summary={'fecha_corte':'2026-11-20','zona_horaria':'America/Lima','captura':'Atlassian MCP, solo lectura; claves EHAPP-8 a EHAPP-24','campo_sp':'customfield_10039','epicas_y_registro_administrativo_excluidos':True,'elementos':17,'historias_funcionales':12,'habilitadores':5,'estados':{'finalizada':13,'en_curso':4,'por_hacer':0},'sp':{'total':84,'finalizados':68,'en_curso':16},'porcentaje_sp_finalizados':str(Decimal(68)/Decimal(84)*100),'previo_20261118':next(x for x in series if x['fecha']=='2026-11-18'),'serie_inicio':start.isoformat(),'serie_fin':finish.isoformat(),'numero_dias':len(series),'historial_completo_17_issues':True,'metodo':'Reproducción de transiciones y cambios de Story Points desde creación; corte diario en America/Lima; último día solo eventos disponibles en la exportación. No usa solo resolutiondate, para respetar reaperturas.','limites':['Estado Done registrado no certifica recepción formal del producto, factibilidad de todos los escenarios ni EVM monetario.','La historia contiene actualizaciones administrativas tardías; las curvas no miden horas efectivas ni productividad diaria.','Sin fechas de Sprint 4-6 no se dibuja una línea ideal aprobada ni se calcula una velocidad de sprint ficticia.','Jira mantiene Sprint 1 active y Sprints 2-6 future aunque varias historias estén finalizadas. No se cambiaron esos estados.']}
write_json(DATA/'resumen-jira.json',summary)

# All monetary inputs below are assumed for an academic worked example. The
# BAC ceiling comes from the case; PV/EV/AC are not student costs or accepted work.
case=[{'fecha':'2026-11-10','pv':'300000','ev':'280000','ac':'285000'}, {'fecha':'2026-11-18','pv':'400000','ev':'375000','ac':'390000'}, {'fecha':'2026-11-20','pv':'450000','ev':'425000','ac':'440000'}]
BAC=Decimal('500000')
def metrics(pv,ev,ac):
 with localcontext() as context:
  context.prec=38
  spi=ev/pv if pv else None;cpi=ev/ac if ac else None
  return {'pv':str(pv),'ev':str(ev),'ac':str(ac),'sv':str(ev-pv),'cv':str(ev-ac),'spi':str(spi) if spi is not None else None,'cpi':str(cpi) if cpi is not None else None,'porcentaje_planificado':str(pv/BAC*100),'porcentaje_ganado':str(ev/BAC*100),'porcentaje_gastado':str(ac/BAC*100),'eac_1':str(BAC/cpi) if cpi else None,'eac_2':str(BAC/(cpi*spi)) if cpi and spi else None,'eac_3':str(ac+(BAC-ev)/(cpi*spi)) if cpi and spi else None}
results=[]
for row in case:results.append({'fecha':row['fecha'],**metrics(*(Decimal(row[k]) for k in ['pv','ev','ac']))})
previous=results[1];current=results[2]
period=metrics(*(Decimal(current[k])-Decimal(previous[k]) for k in ['pv','ev','ac']))
assert Decimal(current['sv'])==-25000 and Decimal(current['cv'])==-15000
assert Decimal(current['porcentaje_planificado'])==90 and Decimal(current['porcentaje_ganado'])==85 and Decimal(current['porcentaje_gastado'])==88
assert Decimal(period['spi'])==Decimal(period['cpi'])==1
evm={'tipo':'SIMULACION ACADEMICA - NO CONTABILIDAD REAL','autorizacion':'El responsable solicitó introducir datos de ejemplo al indicar que no posee registros reales; se mantienen identificados como simulación.','moneda':'PEN','bac_modelo':str(BAC),'fuente_bac':'Techo del caso académico heredado del presupuesto V1_2_0, no aprobación de fondos reales.','fuente_pv_ev_ac':'Supuestos del ejemplo; no provienen de recibos, horas, recepción formal del producto ni conversión de Story Points.','serie':results,'periodo_actual_19_20_noviembre':period,'acumulado_anterior_18_noviembre':previous,'acumulado_actual_20_noviembre':current,'formula_elegida':'EAC3 = AC + (BAC-EV)/(CPI*SPI)','justificacion':'Solo en el escenario: el saldo se proyecta con la eficiencia combinada y se conserva el costo ya acumulado. No es pronóstico financiero real.','mediciones_reales_disponibles':False}
write_json(DATA/'evm-escenario-simulado.json',evm)
write_csv(DATA/'evm-supuestos-simulados.csv',[{'origen':'SIMULADO_NO_REAL',**r} for r in case])
if not (DATA/'mood-individual.csv').exists():
 write_csv(DATA/'mood-individual.csv',[{'responsable':'Jordy Steve Chancasanampa Torres','rol':'Responsable único','sprint':s,'valoracion_1_a_5':'','estado':'SIN_AUTOVALORACION','origen':'No se proporcionaron puntuaciones; no inferir de bugs, commits o pruebas.'} for s in ['Sprint 1','Sprint 2','Sprint 3','Actual']])
# CI evidence already included; do not contact services.
# Source manifest is included; no access to the owner's desktop is needed.
write_json(HERE/'DATOS_VALIDACION.json',{'final':final,'evm_actual':current,'historial_replay_current_matches':True,'ejecutado':datetime.now(ZONE).isoformat()})
print(json.dumps({'jira':final,'evm_actual_simulado':current},ensure_ascii=False))
