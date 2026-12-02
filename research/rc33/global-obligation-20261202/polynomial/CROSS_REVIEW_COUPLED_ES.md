# Revisión independiente del acoplamiento simultáneo

## Fuente exacta y dictamen

Fecha: 2 de diciembre de 2026.

Documento auditado:

`global_obligation_20261202/coupled/SIMULTANEOUS_SMITH_AND_GROWTH_ES.md`

SHA-256 de la versión congelada:

`4f219cbda07a368ae26fef32b14aea899193675148c81ef4ba1360c8c9d4fbe9`

**Dictamen: favorable, sin correcciones necesarias.** La revisión comprueba
las demostraciones de Smith, independencia de las cuatro ternas, estructura
del núcleo izquierdo y cotas de crecimiento. En particular, son correctas
las nuevas igualdades exactas

\[
\delta\mid\Lambda_-,\qquad
\gcd(b_i,y_j)=1\quad(i\ne j),\qquad
\gcd(b_i,y_i)=\gcd(b_i,\Lambda_+).
\]

Estas últimas se verifican para las potencias primas completas de los
factores, no únicamente para sus radicales. No se modificó la fuente ni
ninguna de las demostraciones previamente congeladas.

## 1. Hipótesis y escisiones canónicas

Se mantiene exactamente el contrato binario de la fuente: coordenadas
positivas impares, coprimas dos a dos; las cuatro divisibilidades; y la
jaula arquimediana indicada. No se añaden las condiciones de realizabilidad
relativas a \(E\) y al CRT, ni se presuponen a partir de las cuatro puertas.

Además de la primitividad de cada fila, se comprobó la coprimalidad
interna de cada escisión \(x_i=b_i\bar x_i\). Por ejemplo,

\[
\gcd\bigl(A,D-2\varepsilon Q,D+2\varepsilon Q\bigr)=1
\]

porque \(A\) es impar y coprimo con \(Q\). Cada potencia prima de \(A\)
pertenece por entero a una de las dos ramas. Por tanto
\(\gcd(b,A/b)=1\), y módulo \(b\) vale
\(D=-2\varepsilon Q\). Los otros tres casos son idénticos, usando los
factores \(2\) y las coprimalidades del contrato. Esto justifica tanto las
sustituciones modulares de la fuente como la cancelación posterior de las
escisiones opuestas.

## 2. Smith: divisores determinantales y eliminación modular

Se comprobaron los siguientes puntos.

- El máximo divisor común de las entradas es \(1\), por
  \(\gcd(a,b)=1\).
- Existen menores de orden dos iguales, salvo signo, a \(2be\) y \(df\).
  Son coprimos. Los dos primeros factores invariantes son por ello \(1\).
- Si un primo divide respectivamente \(b,d,e,f\), los menores de orden
  tres señalados se reducen, salvo signo, a
  \(adf,4cbe,2vbf,2qde\). Son unidades módulo ese primo. El menor módulo
  \(2\) de la fuente es también una unidad. En consecuencia
  \(\gcd(\delta,2bdef)=1\).
- El bloque de filas \(A,D\) y columnas \(C,Q\) de la matriz normalizada
  tiene determinante \(-2\varepsilon\theta\), una unidad módulo
  \(\delta\). La equivalencia entre anulación de los menores de orden
  tres y anulación del complemento de Schur es válida también sobre
  \(\mathbb Z/\delta\mathbb Z\); no exige que este anillo sea un cuerpo.

Las cuatro ecuaciones de Schur de la fuente se verificaron de forma
independiente. De las dos últimas se deduce

\[
\alpha\nu=\theta\zeta-2.
\]

Multiplicar la primera por \(\nu\) y emplear la segunda da

\[
\eta\theta(\theta\zeta-2)
 +2(\eta\theta-2\varepsilon\theta)
 =\eta\zeta-4\varepsilon\theta=0\pmod\delta.
\]

Sólo se invierten \(2\) y signos; no se invierte ningún cofactor
\(\alpha,\gamma,\nu,\tau\). Por tanto la conclusión
\(\delta\mid|4\varepsilon\theta-\eta\zeta|\) no oculta ninguna condición
adicional de coprimalidad. El caso \(\delta=1\) es inmediato.

## 3. Rango, cofactores y adjugada

Los cuatro cofactores principales de la matriz normalizada son

\[
\frac{x_iN_i}{\prod_{j\ne i}x_j}.
\]

Las cuatro identidades de la fuente se comprobaron por expansión exacta
para las dieciséis orientaciones. La exclusión de \(N_i=0\) es correcta:

- Para \(N_C,N_Q\), la divisibilidad
  \(D\mid 2A-\theta C\) contradice los intervalos estrictos indicados.
- Para \(N_D\), \(Q\mid C-\zeta A\) contradice esos intervalos.
- Para \(N_A\), \(C\mid D-\eta Q\) es imposible cuando \(\eta=1\).
  Cuando \(\eta=-1\), el único múltiplo posible es \(3C\), excluido por
  paridad.

Esto ofrece una prueba directa del rango tres y de la independencia de
cada terna; no hace falta apelar al resultado previo sobre rectas.

Con \(x\) primitivo, el contenido de la adjugada es \(\delta\), y su
rango es uno. Se obtiene un vector entero primitivo \(y\), con el signo
determinado por la identidad,

\[
\operatorname{adj}(R)=\delta xy^T.
\]

La no anulación de los cuatro cofactores principales prueba
\(y_Ay_Cy_Dy_Q\ne0\). El contenido de la columna \(i\) es exactamente
\(\delta|y_i|\).

## 4. Primitividad del núcleo izquierdo

Módulo \(2\), la matriz tiene rango tres y su núcleo izquierdo está
generado por \((1,0,1,1)\). La primitividad de \(y\) excluye la clase
nula. Esto establece la paridad usada en las eliminaciones siguientes.

Para verificar las cuatro coprimalidades cruzadas, se puede trabajar
módulo cualquier divisor común \(h>0\), sin reemplazarlo por su radical.

- Si \(h\mid y_A,y_D\), las ecuaciones dan primero
  \(h\mid d y_C,f y_Q\), después \(h\mid c y_C,q y_Q\).
  Las coprimalidades de fila obligan a que \(h\) divida las cuatro
  coordenadas de \(y\).
- Si \(h\mid y_A,y_Q\), entonces \(h\) es impar. Se obtienen
  \(h\mid e y_D,c y_C,d y_C\), y después \(h\mid v y_D\).
  De nuevo \(h\) divide las cuatro coordenadas.
- Si \(h\mid y_C,y_D\), se obtienen
  \(h\mid f y_Q,b y_A,q y_Q\), y después \(h\mid a y_A\).
- Si \(h\mid y_C,y_Q\), entonces \(h\) es impar. Se obtienen
  \(h\mid e y_D,b y_A,a y_A\), y después \(h\mid v y_D\).

En los cuatro casos, la primitividad global fuerza \(h=1\).

Para \(h=\gcd(y_A,y_C)\), poner \(r_0=2-\theta\zeta\). Las dos
primeras ecuaciones implican
\(h\mid r_0e y_D,r_0f y_Q\), mientras las dos últimas dan
\(h\mid v y_D,q y_Q\). Las identidades de Bézout para \((e,v)\) y
\((f,q)\) dan \(h\mid r_0y_D,r_0y_Q\). Como \(y\) es primitivo,
\(h\mid r_0\). El mismo argumento con
\(r_1=2\varepsilon-\eta\) prueba
\(\gcd(y_D,y_Q)\mid r_1\). También aquí se conservan todas las
multiplicidades primas.

## 5. Tabla completa para las leyes \(\gcd(b_i,y_j)\)

De la adjugada y de los cofactores principales resulta exactamente

\[
\delta y_j\prod_{k\ne j}\bar x_k=N_j,
\qquad \bar x_k=x_k/b_k.
\]

Para cualquier \(i,j\), el factor que multiplica a \(y_j\) es una
unidad módulo \(b_i\). Esto usa la coprimalidad interna cuando aparece
\(\bar x_i\), las coprimalidades entre coordenadas para los otros
factores, y \(\gcd(\delta,b_i)=1\). En consecuencia

\[
\gcd(b_i,y_j)=\gcd(b_i,N_j).
\]

La siguiente tabla da las cuatro reducciones simultáneas. En cada fila se
divide por el monomio unitario \(G\) indicado; las igualdades se entienden
módulo el factor de la primera columna.

| Módulo | \(G\) | \(N_A/G\) | \(N_C/G\) | \(N_D/G\) | \(N_Q/G\) |
|---|---|---|---|---|---|
| \(b\) | \(CQ\) | \(4\varepsilon+\eta\theta\zeta\) | \(-4\varepsilon\theta\) | \(4\varepsilon\) | \(4\varepsilon\eta\theta\) |
| \(d\) | \(AQ\) | \(-4\eta\zeta\) | \(4\varepsilon+\eta\theta\zeta\) | \(-2\eta\zeta\) | \(-8\varepsilon\eta\) |
| \(e\) | \(AQ\) | \(-4\eta\zeta\) | \(8\varepsilon\) | \(-(4\varepsilon\theta+\eta\zeta)\) | \(-8\varepsilon\eta\) |
| \(f\) | \(AD\) | \(4\zeta\) | \(-2\theta\zeta\) | \(2\zeta\) | \(4\varepsilon+\eta\theta\zeta\) |

Todos los términos fuera de la diagonal son unidades, pues los factores
son impares. Cada término diagonal es, salvo signo,
\(4\varepsilon\theta+\eta\zeta\), ya que

\[
4\varepsilon+\eta\theta\zeta
=\theta(4\varepsilon\theta+\eta\zeta).
\]

Esto demuestra las dos leyes de gcd con sus exponentes exactos. La
coprimalidad mutua de \(b,d,e,f\) da además

\[
\gcd(bdef,y_Ay_Cy_Dy_Q)=\gcd(bdef,\Lambda_+)\le5.
\]

Finalmente,

\[
\Lambda_-\Lambda_+
=\left|(4\varepsilon\theta)^2-(\eta\zeta)^2\right|=15.
\]

Por tanto los primos excepcionales de la saturación y de los gcd
diagonales son complementarios, exactamente como afirma la fuente.

## 6. Cotas, dual y politopo

Se comprobaron las cuatro estimaciones estrictas de los menores que
eliminan la columna \(A\). Con \(1<z<h<2\) y \(2<k<2z\), dan
respectivamente las constantes \(11/2,11/2,7,11\). La identidad de la
adjugada permite sustituir su valor absoluto por \(\delta A|y_i|\), y
\(|y_i|\ge1\) justifica las cuatro cotas inferiores de productos de
factores.

Su producto contiene cada factor tres veces, y

\[
(11/2)^2\,7\,11=9317/4.
\]

Son por ello correctos el exponente \(4/3\), la constante \(9317\) y la
conclusión \(m_3,m_4>(A/11)^{1/3}\). El argumento no proporciona una cota
superior de altura.

La fórmula proyectiva del dual se deduce de la misma adjugada. Se
comprobó la correspondencia entre las cuatro permutaciones con reescala
diagonal del patrón especificado y los cuatro representantes escritos.
La obstrucción de paridad elimina los tipos 1, 2 y 4; para el tercero,
reducir la pareja \((2U,V)\) deja ambas entradas impares precisamente
cuando \(v_2(V)=1\). La afirmación computacional sobre los 64 candidatos
se conserva con su alcance explícito: se refiere al testigo conocido,
sin extenderse a transformaciones arbitrarias ni a núcleos desconocidos.

El politopo de exponentes tiene los seis vértices indicados. El símplex
\(\operatorname{conv}(0,e_1,e_2,e_3,e_4)\) tiene volumen \(1/24\). La
pirámide añadida al otro lado de \(\sum v_i=1\), con vértice
\((1/3,1/3,1/3,1/3)\), tiene un tercio de ese volumen. El total es
\(1/18\). La fuente mantiene correctamente separado este hecho
geométrico de cualquier conjetura de distribución aritmética.

## 7. Controles realizados y límite de la revisión

La auditoría incluyó lectura completa de la demostración y del
verificador, y los siguientes controles algebraicos exactos independientes:

- 64 identidades de cofactores principales: cuatro por orientación.
- Las cuatro entradas del complemento de Schur en las 16 orientaciones.
- 256 identidades de reducción: las 16 casillas de la tabla anterior en
  las 16 orientaciones.
- La identidad \(\Lambda_-\Lambda_+=15\) en las 16 orientaciones.

Todos dieron resultado correcto. No se ejecutó un nuevo censo. Los
resultados ya registrados en `coupled/VERIFICATION.json` y el código que
los produce se revisaron sin presentar su lectura como una nueva
ejecución independiente de las 4592 matrices del dominio pequeño.

El dictamen valida los resultados uniformes enunciados, bajo el contrato
exacto de la fuente. **No certifica unicidad global, finitud global, una
cota superior global de altura ni exhaustividad de posibles descensos.**
La distinción entre candidatos de las cuatro puertas y núcleos realizables
se preserva íntegramente.
