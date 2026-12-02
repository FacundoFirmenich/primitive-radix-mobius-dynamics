# RC3.3 — Ofensiva ejecutada sobre unicidad y mínimos

2 de diciembre de 2026. Este informe distingue los nuevos teoremas, los
dominios computacionales agotados y la frontera global que permanece abierta.

## Resultado y alcance

Se completaron las tres líneas de trabajo: falsación del núcleo binario,
atlas ternario para las cámaras normales de cinco estados y ataque directo
al mínimo de base para cardinalidad arbitraria. No se encontró un núcleo
nuevo. No se demostró unicidad global ni se determinaron los mínimos exactos.

El nuevo intervalo de bases excluido sin cota de altura ni de cardinalidad es
**207 a 260, ambos incluidos**. Al incorporar el prefijo canónico certificado
hasta 206, el estado del problema es

\[
261\le\mathrm{MIN}_1\le88011536665779,
\qquad
208659198286\le\mathrm{MIN}_5\le88011536665779.
\]

El prefijo anterior y la cota inferior de MIN5 se importan de la continuación
canónica privada, fijada por commit y blobs en `IMPORTED_PROVENANCE.json`.
No se presentan como reejecuciones nuevas. El testigo superior conocido se
ha vuelto a comprobar mediante sus diez aristas racionales exactas.

El contrato es el de conjuntos finitos de fracciones reducidas en (1/2,1),
cerrados bajo T y S, fuertemente conexos y con al menos un mapa no
permutacional. MIN1 permite cualquier cardinalidad; MIN5 exige cinco estados.

## 1. Atlas binario completo a factores fijados

Para un núcleo normal binario se definen

\[
a=\gcd(A,E-Q),\quad b=A/a=A_+,\qquad
c=\gcd(C,D-Q),\quad d=C/c=C_+,
\]

\[
E-Q=2ua,\quad D-Q=2wc,\quad s=jb-4u.
\]

Las identidades de reconstrucción son

\[
Q=sa+2wc,\qquad D=sa+4wc,
\qquad a=(2Q-D)/s,\quad c=(D-Q)/(2w).
\]

Con X=ds, Y=2wb se obtienen los resultantes

\[
F=(X-Y)(X+Y),\quad G=(X-4Y)(X+4Y),
\qquad Q\mid F,\quad D\mid G.
\]

Las dos divisibilidades pesadas entran en la generación. Por cada celda
(j,b,d,u,w), se factoriza F, se enumeran sus divisores Q y se reconstruyen
los posibles D mediante

\[
D\equiv2Q\pmod{s},\quad
D\equiv(1+2w)Q\pmod{4w},\quad
D\equiv-2Q\pmod b,\quad D\equiv-Q\pmod d.
\]

El módulo 4w conserva que c sea impar. El CRT generalizado produce una
progresión de período M=4bdsw/gcd(bd,3). Se recorre exclusivamente su ventana
arquimediana abierta y se comprueba D|G; no se factoriza G. Al final se
verifican las cuatro divisibilidades originales, la primitividad, las seis
congruencias de la base y las diez aristas.

### Cota nueva de altura

La prueba completa y su auditoría se incluyen en
`binary/BILINEAR_CRT_REDUCTION.md` y `ROOT_REVIEW_CLOSURE_ES.md`:

\[
\boxed{A<\min\{b^2d^2,17bd^2,34b^2d\}.}
\]

Para los enteros impares con signo f=F/Q y g=G/D se tiene

\[
b\mid f+2g,\quad d\mid g+16f,\quad s\mid g-8f,
\quad (f-g)/(2w)\in2\mathbb Z+1.
\]

Además f-g>0, 8f-g>0 y gcd(f,g)|15. Las cotas cúbicas se obtienen
acotando los dos primeros numeradores, que son impares y no pueden anularse.
La cota A<b²d² requiere un argumento adicional que excluye simultáneamente
Q=F y G=-D mediante la congruencia módulo b.

La finitud de cada par (b,d) queda demostrada. La prueba no impone una
cota uniforme a todos los pares.

### Cuatro orientaciones

La ampliación permite elegir el factor menor de cada escisión de A y C.
Con epsilon, eta en {-1,1}, se usa E-epsilon Q=2ua,
D-eta Q=2wc. Se derivan de nuevo el CRT, las siete desigualdades y los
filtros de coprimalidad, sin trasladar indebidamente los de la carta positiva.
En las cartas mixtas puede ocurrir gcd(|s|,w)=3; el límite común de F,G
pasa a ser un divisor de 135. Esta excepción está conservada por el código
y fue comprobada por una auditoría separada.

### Censos binarios terminados

| Dominio exacto | Pares | Celdas reales factibles | Núcleos realizables distintos |
|---|---:|---:|---|
| Factores canónicos 3≤b,d≤1501, ambos j | 455.992 | 11.429.007.597 | Únicamente el conocido |
| Factores menores de A y C ≤501, cuatro orientaciones, ambos j | 202.128 orientados | 2.683.263.844 | Únicamente el conocido |
| 1503≤b≤100001, 3≤d≤101, 0<abs(u)≤3 | 1.986.390 | 69.588.631 | Ninguno |

La primera fila une la caja 701 y el anillo 1501 menos 701, que son
disjuntos. Las otras filas pueden solaparse con ella y entre sí. No se
suman sus cuentas como si midieran regiones disjuntas. Todos los factores
se someten a las paridades y coprimalidades del contrato.

El único núcleo de la unión fue

\[
(j,A,C,D,Q,E)=(1,1089859,1627375,3121631,2087631,2105745).
\]

Su base inicial y período CRT se reprodujeron exactamente:

\[
B_0=2720751096305053288157586672376,
\quad M_B=3245172386374697665101193455750.
\]

Estos censos agotan factores y cofactores, no todos los núcleos hasta una
altura común. Por ejemplo, la cota cúbica da A<57489826517 en la primera
caja y A<17341873417 en la franja. Eso no certifica todas las alturas
inferiores a esos números: podrían existir factores fuera de los dominios.

## 2. Atlas ternario para las cámaras normales de cinco estados

El atlas trata r=3, j=1,2 y conserva las paridades mixtas del núcleo conocido.
Se utilizan

\[
a=\gcd(A,E-Q),\ b=A/a,\ p=(E-Q)/a,
\quad c=\gcd(C,D-Q),\ d=C/c,\ t=(D-Q)/c,
\quad s=jb-3p.
\]

Aquí no se dividen los cofactores por 2. Las fórmulas son

\[
2Q=sa+tc,\quad 2D=sa+3tc,
\quad a=(3Q-D)/s,\quad c=(D-Q)/t,
\]

\[
Q\mid F=(ds-bt)(ds+bt),\qquad
D\mid G=(ds-9bt)(ds+9bt).
\]

Se reconstruye D usando cuatro congruencias y una ventana racional exacta.
Cuando el CRT de coeficientes para Q=1 falla por el solapamiento binario,
se conserva la posibilidad par mediante el CRT para Q=2. No se invierte
indebidamente un Q par.

### A lo sumo dos candidatos D por divisor Q

Con alpha=s/b, beta=t/d y los extremos exactos L,U de D/Q se demuestra

\[
(U-L)(\alpha/\beta-\beta/\alpha)\le16/45.
\]

Si M=lcm(s,t,b,d), entonces bsdt/M pertenece a {1,2,4}. Por tanto la
longitud de la ventana de D es como máximo (64/45)M<2M: contiene a lo
sumo dos términos de la progresión. Si bsdt/M≤2, contiene a lo sumo uno.
El programa recorre la progresión completa, sin depender de esta cota para
truncar resultados. La prueba está en `ternary/TERNARY_ATLAS_PROOF_ES.md`.

### Censos ternarios terminados

Se agotaron la caja b,d≤100; la franja b≤2000,d≤50; la franja
b≤50,101≤d≤2000; y la cola 2001≤b≤10000,d=4. Tras descontar el
solapamiento entre las dos primeras regiones, la unión contiene:

| Cantidad | Valor exacto |
|---|---:|
| Pares de factores | 79.087 |
| Celdas de cofactores examinadas | 698.627.179 |
| Celdas con ventana real no vacía | 140.052.300 |
| Divisores Q examinados | 3.167.124.903 |
| Posiciones D en las progresiones | 24.251.119 |
| Núcleos genuinos distintos | 1 |

El núcleo fue exclusivamente

\[
(A,C,D,Q,E)=(406,712,1265,731,557),\qquad j=1,
\]

con base B*=88011536665779 y período 223336848698040. Una segunda
enumeración independiente, que recorre pares de divisores sin el CRT de D
ni sus filtros de ventana, coincide en toda la caja 20.

Durante la revisión se retiró una poda Q>2d que presuponía c≥2. Las
ejecuciones afectadas fueron detenidas y reiniciadas con Q>d. Únicamente
los resultados finales corregidos integran los dominios anteriores.

Esta enumeración no cubre la cámara reflejada pendiente ni determina MIN5.

## 3. Dinámica directa: expansión común y nuevo prefijo de bases

Los mapas son

\[
T_B(x)=\{Bx\},\qquad
S_B(x)=\frac1{1+\{B(1/x-1)\}}.
\]

En la coordenada z=log x, toda rama que permanece en (1/2,1) cumple

\[
\frac{d\log T_B(x)}{d\log x}=\frac{Bx}{T_B(x)}>B/2,
\qquad
\frac{d\log S_B(x)}{d\log x}=\frac{BS_B(x)}x>B/2.
\]

Para B≥3 existe, por tanto, una métrica expansiva común. En un recubrimiento
finito por celdas abiertas que conserva todos los supervivientes, basta que
cada celda tenga alguna letra con único sucesor vivo. La letra puede variar
entre celdas. Dos supervivientes en una misma celda seguirían el mismo
itinerario seleccionado y su distancia logarítmica crecería como mínimo
por (B/2)^m, contradiciendo el diámetro log 2.

El superviviente común es entonces finito. Como es cerrado por T, todos
sus puntos tienen órbita T eventualmente periódica y son racionales. Se
resuelven los ciclos Möbius mediante ecuaciones cuadráticas exactas y se
calcula el mayor subconjunto cerrado por ambos mapas. Esto da un criterio
de exclusión sin cota de altura ni de cardinalidad cuando el refinamiento
alcanza la condición del selector. No prueba terminación para toda base.

Las 54 bases de 207 a 260 alcanzaron el certificado en profundidad 4.
El mayor nivel tuvo 2.077.539 celdas. En 20 bases quedó algún superviviente
común; todas sus SCC terminales fueron permutacionales y tuvieron tamaño
máximo 2. En las otras bases el conjunto cerrado fue vacío.

Para estas ejecuciones bastaba elegir T en todas las celdas finales. La
generalización al selector mixto es un resultado adicional; no se atribuye
a ella una necesidad que no tuvo en los cálculos del prefijo.

Cada núcleo final fue reconstruido con Fraction. Para B=207 las dos podas,
FIFO y síncrona, produjeron archivos idénticos. Un segundo motor por puntos
de corte completó el control integral en B=54. Ese control comprueba el
método y no se vende como avance de frontera. La verificación de los
núcleos de las 54 bases no reenumera todas las celdas descartadas por C++.

## 4. Falsación complementaria por denominadores

El motor alternativo enumera todos los supervivientes de T hasta una cota
de denominador reducido, aplica el cierre por S y extrae las SCC. Dentro
de su cota, permite cualquier cardinalidad.

| Dominio agotado | Cota de denominador | Resultado |
|---|---:|---|
| Todas las 20.000 bases 261 a 20260 | 2.000 | Ninguna SCC no permutacional |
| 56 bases compuestas seleccionadas entre 270 y 2310 | 20.000 | Ninguna |
| 3.861 perturbaciones CRT del testigo, todas con B<B* | 4.000 | Ninguna |

El primer dominio contiene 67.478.217 incidencias de supervivientes de T.
Con el prefijo importado y el nuevo prefijo exacto, se deduce:

\[
\max_{x\in X}\operatorname{den}(x)\le2000
\quad\Longrightarrow\quad B\ge20261.
\]

Esta es una afirmación condicionada por el denominador máximo. No eleva
la cota global de MIN1 a 20261. También se ensayó la inserción de una
contracción en 79 componentes permutacionales genuinas: 52 posibilidades
pasaron el filtro geométrico y ninguna el CRT de realizabilidad. Esta
construcción es una familia suficiente de intentos, no todos los grafos.

El mismo motor recupera la componente conocida en B* con denominadores
≤2000 y comprueba sus diez aristas. La cuadrícula racional completa hasta
denominador 200 sirvió de contraste independiente en seis bases.

## 5. Evidencia, reproducción y frontera

Las carpetas completas `binary`, `ternary` y `min1` de `EVIDENCE.zip`
contienen los manifiestos de ejecución, fuentes congeladas, registros
completos, verificadores y pruebas. Se exponen además las pruebas, las
fuentes principales y los manifiestos como archivos ordinarios del repositorio.
`verify.py` comprueba la integridad y ejecuta los controles especificados.
Su recibo distingue las comprobaciones rápidas de los censos extensos ya
registrados. No repite las miles de millones de celdas de esta entrega.

En la implementación v4 de las cuatro cartas se detectó una limitación
genérica de capacidad de los índices CSR a partir de límite 7748. El
censo ejecutado en 501 está muy por debajo de ese umbral. Se conserva v4
como fuente de la ejecución y se entrega v5, con índices de 64 bits, para
uso futuro. No se atribuye retrospectivamente el censo a v5.

La clasificación de cinco estados ya auditada —40 formas orientadas,
37 excluidas, 2 con realizaciones y 1 con existencia aritmética abierta—
se mantiene. Este turno no vuelve a contar sus grafos. La heurística
logarítmica sigue sin ser un teorema asintótico ni una probabilidad
cuantificada de falsedad de la unicidad.

La obligación de unicidad que queda pendiente es controlar todos los
factores canónicos, o encontrar un núcleo fuera de los dominios agotados.
La obligación de MIN5 sigue requiriendo control aritmético global de las
cámaras supervivientes por debajo de una base concreta. La de MIN1 exige
además controlar componentes de cualquier cardinalidad. Ninguna de esas
obligaciones se sustituye por los censos finitos aquí certificados.
