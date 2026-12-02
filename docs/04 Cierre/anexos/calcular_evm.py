"""Reproducible EVM calculator; no invented records or network dependencies."""
import argparse,csv,json
from datetime import date
from decimal import Decimal,localcontext,InvalidOperation
from pathlib import Path

FIELDS=('bac','pv_acumulado','ev_acumulado','ac_acumulado')
REFERENCES=('referencia_linea_base','referencia_aceptacion','referencia_costos')
def read_rows(path,mode='real',evidence_root=None):
    with Path(path).open(encoding='utf-8-sig',newline='') as f:rows=list(csv.DictReader(f))
    if len(rows)<2:raise ValueError('Se necesitan al menos dos cortes; no se reemplazan datos ausentes por cero.')
    parsed=[]
    for item in rows:
        try:
            record={key:Decimal(item[key]) for key in FIELDS}
            record['fecha']=date.fromisoformat(item['fecha']).isoformat()
        except (KeyError,InvalidOperation,ValueError,TypeError):raise ValueError('Campos numéricos o fecha inválidos.') from None
        if not all(record[key].is_finite() and record[key]>=0 for key in FIELDS) or record['bac']==0:
            raise ValueError('BAC debe ser positivo; importes finitos y no negativos.')
        if record['pv_acumulado']>record['bac'] or record['ev_acumulado']>record['bac']:
            raise ValueError('PV/EV no pueden superar el BAC de esa línea base; revisar alcance y versión.')
        record['moneda']=item.get('moneda','').strip()
        if not record['moneda']:raise ValueError('Indica la moneda; no mezclar dinero con horas o SP.')
        record['referencias']={key:item.get(key,'').strip() for key in REFERENCES}
        if mode=='real':
            if evidence_root is None:raise ValueError('El modo real requiere --evidencias-dir; no se presume una aprobación.')
            for ref in record['referencias'].values():
                if not ref:raise ValueError('Falta referencia de línea base, aceptación o costos.')
                target=(Path(evidence_root)/ref).resolve()
                if Path(evidence_root).resolve() not in target.parents or not target.is_file():
                    raise ValueError('Referencia documental ausente o fuera del directorio privado indicado.')
        parsed.append(record)
    if any(a['fecha']>=b['fecha'] for a,b in zip(parsed,parsed[1:])):raise ValueError('Fechas estrictamente crecientes, sin duplicados.')
    if len({(r['bac'],r['moneda']) for r in parsed})!=1:raise ValueError('No comparar líneas base o monedas diferentes sin reconciliación autorizada.')
    return parsed
def metrics(pv,ev,ac):
    return {'pv':pv,'ev':ev,'ac':ac,'sv':ev-pv,'cv':ev-ac,'spi':ev/pv if pv else None,'cpi':ev/ac if ac else None}
def calculate(rows,mode='real'):
    with localcontext() as ctx:
        ctx.prec=50
        previous,current=rows[-2:];bac=current['bac']
        key={'pv':'pv_acumulado','ev':'ev_acumulado','ac':'ac_acumulado'}
        now=metrics(*(current[key[k]] for k in ('pv','ev','ac')))
        before=metrics(*(previous[key[k]] for k in ('pv','ev','ac')))
        period=metrics(*(current[key[k]]-previous[key[k]] for k in ('pv','ev','ac')))
        cpi,spi=now['cpi'],now['spi']
        eac={'bac_sobre_cpi':bac/cpi if cpi else None,
             'bac_sobre_cpi_por_spi':bac/(cpi*spi) if cpi and spi else None,
             'ac_mas_saldo_sobre_cpi_por_spi':now['ac']+(bac-now['ev'])/(cpi*spi) if cpi and spi else None}
        return {'modo':mode,'naturaleza':('Ejemplo de cálculo con importes de referencia; no gastos ejecutados ni aceptación acreditada' if mode=='estimado' else 'SIMULACIÓN ACADÉMICA' if mode=='simulado' else 'Datos aportados; existencia de referencias y aritmética comprobadas, autenticidad/aceptación externa no certificadas'),
                'fecha_anterior':previous['fecha'],'fecha_actual':current['fecha'],'moneda':current['moneda'],'bac':bac,
                'periodo_actual':period,'acumulado_actual':now,'acumulado_anterior':before,
                'porcentajes':{k:now[k]/bac*100 for k in ('pv','ev','ac')},'eac':eac,
                'indefinidos':'Un denominador cero produce null; no se publica un índice de cero o infinito como si fuera calculable.',
                'referencias':current.get('referencias',{})}
def serial(value):
    if isinstance(value,Decimal):return str(value)
    raise TypeError(type(value).__name__)
def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('csv');parser.add_argument('--modo',choices=['real','estimado','simulado'],default='real')
    parser.add_argument('--evidencias-dir',type=Path);parser.add_argument('--salida',type=Path,required=True)
    args=parser.parse_args()
    try:result=calculate(read_rows(args.csv,args.modo,args.evidencias_dir),args.modo)
    except ValueError as e:parser.exit(2,str(e)+'\n')
    args.salida.parent.mkdir(parents=True,exist_ok=True)
    args.salida.write_text(json.dumps(result,default=serial,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Resultado generado; modo '+args.modo+'. No se copiaron documentos privados.')
if __name__=='__main__':main()
