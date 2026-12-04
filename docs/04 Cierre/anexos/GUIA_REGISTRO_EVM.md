# Registro y cálculo EVM

**Corte:** 02/12/2026. El reporte 03 usa BAC referencial S/5 500, asociado al presupuesto individual desglosado. Se conservan dos circuitos: cálculo con importes de referencia y ejecución con soporte. No se escribe sobre el registro real para completar un ejemplo.

## Reproducir el ejemplo de planificación

Los archivos auxiliares de entrada se conservan fuera de Git. Para repetir el ejemplo, aportar un CSV local con las columnas `fecha,moneda,bac,pv_acumulado,ev_acumulado,ac_acumulado`. Desde la raíz de PFA:

```powershell
python "docs/04 Cierre/anexos/calcular_evm.py" "$env:LOCALAPPDATA/EcoLogistica/evidencias-costos/entradas-referencia.csv" --modo estimado --salida "reports/semana16/evm-referencia.json"
python -m unittest discover -s "docs/04 Cierre/anexos" -p "test_calcular_evm.py" -v
```

Se calculan periodo por diferencia, acumulados, SV/CV, SPI/CPI, porcentajes y tres EAC. Decimal mantiene precisión; denominadores cero producen valores no calculables. Los gráficos se alimentan del resultado, sin números editados para mejorar el resultado.

## Incorporar ejecución real

Completar [DATOS_EVM_REALES.csv](DATOS_EVM_REALES.csv) y [HORAS_Y_GASTOS_REALES.csv](HORAS_Y_GASTOS_REALES.csv) con referencias por fecha. PV necesita baseline temporal aprobada; EV, trabajo valorado y aceptado; AC, costos realmente incurridos. El esfuerzo propio puede valorarse si el método se define y registra; no se inventan horas históricas.

```powershell
python "docs/04 Cierre/anexos/calcular_evm.py" "docs/04 Cierre/anexos/DATOS_EVM_REALES.csv" --modo real --evidencias-dir "$env:LOCALAPPDATA/EcoLogistica/evidencias-costos" --salida "reports/semana16/evm-real.json"
```

Actualmente el registro real carece de filas. El programa debe rechazarlo, no publicar AC cero. Los comprobantes se conservan fuera de Git y las referencias son nombres relativos dentro de un directorio privado. Comprobar que un archivo existe no certifica autenticidad contable ni aceptación del entregable.

[Presupuesto y supuestos](ESTIMACION_COSTOS_V_1_0_0.md) · Datos calculados (archivo auxiliar retirado de Git; registro conservado fuera del repositorio) · [README principal](../../../README.md).
