# Exportación autónoma: densidades, reciprocidad y filtros finitos

La prueba completa está en `DENSITY_AND_RECIPROCITY_ES.md`. Se incluyen
cuatro resultados: densidad p-ádica exacta, ley agregada de Jacobi,
imposibilidad de una cota de altura basada sólo en un conjunto fijo de
primos, y volúmenes arquimedianos ponderados de ambas cámaras.

El rayo de j=1 tiene los cinco módulos coprimos dos a dos; en particular
g=h=1. Ambas construcciones conservan también el contrato local en p=2.
Son pseudocandidatos locales explícitos que fallan la primera puerta
global, no nuevos núcleos del problema.

## Verificación portátil

Desde cualquier directorio de trabajo:

```bash
python3 -B /ruta/density/verify_export.py --output /tmp/density-verification.json
```

Sin `--output`, el recibo se imprime por stdout. El verificador comprueba
todos los hashes antes y después, copia los archivos a un temporal y
repite exactamente los dominios finitos declarados. No modifica esta
exportación; el recibo debe escribirse fuera de ella.

Requisitos: Python 3, compilador C++17, SymPy y mpmath. Los ejecutables se
compilan en temporales y no se distribuyen. No se requiere contenido de
fuentes privadas: `REFERENCES.json` contiene sólo identificadores de
procedencia y enlaces a los teoremas externos consultados.

## Alcance computacional

- 22 casos locales, ambos j: 13.907.158 residuos examinados.
- Las 287 cuádruplas de enteros positivos impares ≤61, coprimos dos a dos,
  que satisfacen las cuatro puertas homogéneas; sin atribuirles geometría.
- El testigo binario auténtico.
- Seis controles de los rayos locales para los primos hasta101.
- Primitiva simbólica exacta y dos órdenes de integración a60 decimales.
- Productos auxiliares de la heurística, separados de las cuentas reales.

No se demuestra la asíntota C(log H)^5, unicidad global ni un mínimo de
base. La ley agregada no clasifica todos los símbolos entre ocho factores.
Los controles finitos respaldan las pruebas escritas; no las sustituyen.
