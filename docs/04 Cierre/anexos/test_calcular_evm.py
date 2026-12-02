"""Tests of the documentary calculator, separate from backend/application suites."""
import csv,tempfile,unittest
from pathlib import Path
from decimal import Decimal
from calcular_evm import calculate,read_rows

class EVMTests(unittest.TestCase):
    def rows(self):
        return [{'fecha':'2026-11-18','moneda':'PEN','bac':Decimal(500000),'pv_acumulado':Decimal(400000),'ev_acumulado':Decimal(375000),'ac_acumulado':Decimal(390000)},
                {'fecha':'2026-11-20','moneda':'PEN','bac':Decimal(500000),'pv_acumulado':Decimal(450000),'ev_acumulado':Decimal(425000),'ac_acumulado':Decimal(440000)}]
    def test_example_exact_formulas_and_period(self):
        result=calculate(self.rows(),'simulado')
        self.assertEqual(result['periodo_actual']['pv'],Decimal(50000))
        self.assertEqual(result['periodo_actual']['spi'],Decimal(1))
        self.assertEqual(result['acumulado_actual']['sv'],Decimal(-25000))
        self.assertEqual(result['acumulado_actual']['cv'],Decimal(-15000))
        self.assertEqual([v.quantize(Decimal('.01')) for v in result['eac'].values()],list(map(Decimal,['517647.06','548096.89','522214.53'])))
    def test_zero_denominators_do_not_invent_ratios(self):
        rows=self.rows()
        for row in rows:row.update(pv_acumulado=Decimal(0),ev_acumulado=Decimal(0),ac_acumulado=Decimal(0))
        result=calculate(rows,'simulado')
        self.assertIsNone(result['acumulado_actual']['spi'])
        self.assertIsNone(result['acumulado_actual']['cpi'])
        self.assertTrue(all(v is None for v in result['eac'].values()))
    def test_empty_actual_register_is_not_zero_cost(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'empty.csv';path.write_text('fecha,moneda,bac,pv_acumulado,ev_acumulado,ac_acumulado\n',encoding='utf-8')
            with self.assertRaisesRegex(ValueError,'al menos dos cortes'):read_rows(path)
    def test_actual_mode_requires_documentary_references(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'synthetic.csv'
            with path.open('w',encoding='utf-8',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(self.rows()[0]));writer.writeheader();writer.writerows(self.rows())
            self.assertEqual(len(read_rows(path,'simulado')),2)
            with self.assertRaisesRegex(ValueError,'evidencias-dir'):read_rows(path,'real')
            with self.assertRaisesRegex(ValueError,'Falta referencia'):read_rows(path,'real',Path(directory))
    def test_estimated_mode_is_not_reported_as_actual_cost(self):
        root=Path(__file__).resolve().parents[1]/'evidencias/20261202-estimacion-cierre'
        source=root/'evm-entradas-referencia.csv'
        data=read_rows(source,'estimado')
        report=calculate(data,'estimado')
        self.assertEqual(report['modo'],'estimado')
        self.assertIn('no gastos ejecutados',report['naturaleza'])
        self.assertEqual(report['bac'],Decimal(5500))
        self.assertEqual(report['periodo_actual']['ac'],Decimal(560))
        self.assertEqual([v.quantize(Decimal('.01')) for v in report['eac'].values()],list(map(Decimal,['5705.88','6041.52','5756.23'])))
    def test_estimated_budget_and_reserve_do_not_double_count(self):
        import json
        path=Path(__file__).resolve().parents[1]/'evidencias/20261202-estimacion-cierre/presupuesto-estimado.json'
        budget=json.loads(path.read_text(encoding='utf-8'))
        labor=Decimal(budget['horas_estimadas'])*Decimal(budget['tarifa_referencial_PEN_h'])
        base=labor+Decimal(budget['provision_costos_directos_PEN'])
        self.assertEqual(base,Decimal(budget['BAC_referencial_PEN']))
        self.assertEqual(base+Decimal(budget['reserva_gestion_fuera_BAC_PEN']),Decimal(budget['envolvente_referencial_PEN']))
        self.assertIsNone(budget['gasto_real_acreditado'])

if __name__=='__main__':unittest.main(verbosity=2)
