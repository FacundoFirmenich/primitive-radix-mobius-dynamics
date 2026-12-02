# Resultado de la ofensiva entre factores

## Resultado matemático y computacional

Se terminaron todos los censos largos iniciados. No apareció un segundo
núcleo binario. En la unión de los tres dominios exactos siguientes, el
único candidato primitivo que pasa las cuatro puertas es

\[
(j,A,C,D,Q,E)=
(1,1089859,1627375,3121631,2087631,2105745).
\]

El verificador independiente confirmó sus seis congruencias mediante CRT
generalizado y sus diez aristas racionales, con

\[
B_0=2720751096305053288157586672376,
\quad
M_B=3245172386374697665101193455750.
\]

La unicidad global sigue abierta. Los resultados negativos se refieren a
dominios de factores y cofactores, y no equivalen a haber agotado todas las
alturas hasta un número común.

## Dominios completos

Todos los factores indicados son impares, al menos 3 y sujetos a las
coprimalidades originales.

| Dominio | Pares de factores | Celdas reales factibles | Núcleos distintos |
|---|---:|---:|---:|
| Canónico: `A_+,C_+<=1501`, ambos `j`, todos los cofactores admisibles | 455.992 | 11.429.007.597 | 1, el conocido |
| Cuatro orientaciones: `min(A_-,A_+)<=501`, `min(C_-,C_+)<=501`, ambos `j` | 202.128 pares orientados | 2.683.263.844 | 1, el conocido |
| Franja asimétrica: `1503<=A_+<=100001`, `C_+<=101`, `0<abs(u_A)<=3` | 1.986.390 | 69.588.631 | 0 |

La primera fila es la unión disjunta de la caja 701 y del anillo 1501
menos 701. Las otras dos filas pueden solaparse con ella o entre sí;
sus contadores no se suman como si fueran regiones disjuntas. Los núcleos
se deduplican por la sextupla `(j,A,C,D,Q,E)`.

En la franja asimétrica se probaron ambos signos de `j`; las desigualdades
y `abs(u_A)<=3` dejan sólo `j=1` cuando `A_+>=1503`. La cota cúbica
demostrada implica allí `A<17341873417`, pero esa cifra **no** es una cota
hasta la cual se hayan agotado los núcleos fuera de la franja.

## Reducciones demostradas

1. Las cuatro congruencias de reconstrucción se fusionan antes de la
   búsqueda. La paridad de `c` se incorpora en el módulo `4w`, en lugar
   de limitarse a `2w`.
2. En la carta canónica se tiene `gcd(F,G)|15`, con los solapamientos
   entre factores lineales restringidos a 3 y 5. La compatibilidad con `E`
   se caracteriza por `gcd(E,C_+ Q_+)=1`.
3. Las tres orientaciones nuevas conservan los mismos resultantes. En
   las cartas mixtas se admite `gcd(S,w)=3`; allí la cota correcta es
   `gcd(F,G)|135`.
4. Se eliminaron algebraicamente los intervalos inviables de `w`, usando
   las ventanas exactas de `D/Q`, y se verificó la equivalencia con las
   siete desigualdades geométricas originales.
5. Se auditaron e incorporaron las nuevas cotas de la coordinación
   principal, válidas en la carta canónica:

\[
A<\min\{b^2d^2,17bd^2,34b^2d\}.
\]

También se comprobaron las cuatro congruencias de los cocientes firmados
`f=F/Q`, `g=G/D`, y los signos `f-g>0`, `8f-g>0`.

Las demostraciones completas están en `BILINEAR_CRT_REDUCTION.md` y
`FOUR_CHARTS.md`.

## Procedencia y reproducción

`MANIFEST.json` vincula cada ejecución completa con su fuente congelada,
binario, comando exacto, resultados y candidatos, incluyendo sus SHA-256.
No se usan como evidencia principal los primeros tanteos 101/301 hechos
antes de congelar las versiones.

| Ejecución | Fuente congelada | Tiempo observado |
|---|---|---:|
| Caja canónica 701 | `atlas_crt_search_v2.cpp` | 201,091 s |
| Anillo canónico 1501 menos 701 | `atlas_crt_search_v2.cpp` | 1728,4 s |
| Cuatro cartas 501 | `four_chart_search_v4.cpp` | 554,864 s |
| Franja asimétrica | `rectangular_cofactor_search.cpp` | 46,3617 s |

Los tiempos corresponden a ejecuciones que compartieron CPU; no deben
sumarse como tiempo total transcurrido ni interpretarse como benchmarks
aislados.

`verify_candidates.py` no importa el buscador y verifica el contrato
original completo. `verified_union.json` contiene el único núcleo,
las seis congruencias, las imágenes racionales y los diez destinos.

Para futuras ejecuciones de cuatro cartas se entrega
`four_chart_search_v5_safe_offsets.cpp`. Su única diferencia relevante es
que ensancha a 64 bits los índices de la tabla de divisores: una auditoría
independiente detectó que v4 no soporta ciertos límites mucho mayores que
los ejecutados. El límite 501 está libre de ese problema; su tabla contiene
13.491.695 entradas. V5 reprodujo los contadores enteros de 101 y los
controles auténticos de las cuatro orientaciones.

## Frontera restante

Un segundo núcleo, si existe, debe quedar fuera de la unión explícita de
los tres dominios de la tabla. No se ha demostrado una cota global sobre
los factores canónicos ni sobre sus mínimos. Las cotas cúbicas controlan
la altura para factores dados, pero todavía permiten infinitos pares de
factores. No hay aquí una prueba de unicidad global ni un contraejemplo.
