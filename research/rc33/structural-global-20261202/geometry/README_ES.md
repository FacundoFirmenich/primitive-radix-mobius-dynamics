# Geometría y atlas dual D,Q — entrega congelada

## Resultados matemáticos

La prueba completa está en `SYMMETRIC_GEOMETRY_AND_DUAL_ATLAS_ES.md`.

1. Para cada j fijo, la incidencia con ocho factores y ocho cofactores libres
   es racional de dimensión 8 en su abierto no degenerado. Si j²=1 se
   conserva como variable, son dos componentes racionales. No está definida una superficie
   K3 global por el mero sistema de divisibilidades.
2. Todo plano vectorial racional fijo de dimensión 2 —equivalentemente,
   toda recta proyectiva racional fija— contiene sólo finitos núcleos del
   contrato, con una cota explícita obtenida de menores 2×2. El lema sólo
   necesita un compañero coprimo por coordenada y también se aplica a las
   cámaras normales de factor 3; no se trasladan a ellas el atlas binario
   ni su constante uniforme 5120.
3. Cualquier pareja de factores de dos coordenadas distintas proporciona
   un atlas finito; una cota uniforme suficiente es A<5120x²y².
4. En una familia polinómica primitiva de igual grado positivo, al menos
   tres de las cuatro puertas deben escindirse en dos factores polinómicos
   no constantes. En particular, no hay una familia afín no constante de
   núcleos primitivos.
5. Se deriva un atlas completo a factores D,Q fijados, con CRT generalizado,
   paridad exacta y todas las orientaciones. No se factoriza el segundo
   resultante.
6. La mutación simultánea de A,C por los dos cocientes cuadrados no admite
   una reescala diagonal constante que conserve genéricamente ambas puertas
   restantes. Las excepciones de cada reescala fija tienen altura acotada.

Ninguno de esos resultados demuestra unicidad global, excluye familias
polinómicas de grado mayor, determina MIN1/MIN5 ni clasifica todas las
fibras algebraicas posibles.

## Cálculos terminados

| Dominio | Pares | Celdas | Ventanas reales | Divisores A | Posiciones C | Resultado |
|---|---:|---:|---:|---:|---:|---|
| Fibra completa e=337,f=63 | 1 | 13.104 | 3.422 | 28.062 | 264 | Sólo el núcleo conocido |
| Caja e,f≤21 | 74 | 7.840 | 2.361 | 11.832 | 180 | Ningún candidato |
| Caja e,f≤151 | 4.550 | 21.737.580 | 5.837.737 | 67.239.988 | 429.619 | Ningún candidato |

En la caja 151 ninguna posición C pasó C|G. La caja 21 coincidió con una
segunda implementación que recorrió 798.384 pares de divisores sin CRT,
ventana ni filtro de unidad módulo M. El testigo de la fibra conocida
pasó las cuatro puertas originales, seis congruencias y diez aristas.

Estos dominios fijan factores de D y Q. No son censos completos hasta una
altura común ni se suman sin analizar el solapamiento con censos de A,C.

## Reproducir

Con Python 3, SymPy y un compilador C++17:

```bash
python3 -B run_geometry_checks.py
```

El script compila en un temporal y reejecuta exactamente los tres dominios,
el oracle independiente y los controles simbólicos. Registra hashes de
entradas antes/después, comandos, versiones, tiempos y salidas en
`RUN_MANIFEST.json`, que registra el tiempo observado de la ejecución final.
No se distribuye el ejecutable.

El control simbólico comprueba la parametrización racional, las identidades
de menores, las 16 elecciones de signos de la obstrucción y las 96 parejas
de factores/orientaciones del núcleo auténtico, además del control ponderado
ternario M=[[16,0,7,−21],[0,−3,4,−4]]. La universalidad procede
de la prueba escrita; esos controles no son un censo de todos los núcleos.

## Revisión

El agente de dinámica efectuó una revisión matemática separada de las
secciones 1–5. Detectó independientemente el signo de la fila A y pidió
explicitar el tratamiento de r=0 en la generalización. Ambas correcciones
están incorporadas antes del cierre del manifiesto. Su informe separado
no se presenta como una reejecución independiente de la caja 151.
