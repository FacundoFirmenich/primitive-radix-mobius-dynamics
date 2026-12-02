# Expansión logarítmica común y certificado de selección local

## 1. Contrato

Sea B un entero, B >= 3, H=(1/2,1), y

    T(x)={Bx},  S(x)=1/(1+{B(1/x−1)}).

El superviviente común real es

    Y_B={x en H: w(x) pertenece a H para toda palabra finita w en {T,S}}.

Incluye todo conjunto alto cerrado, de cualquier altura racional y cardinalidad.
Las ramas se consideran únicamente en intervalos donde son continuas y sus
imágenes están contenidas en H. Se conservan las fronteras abiertas: no se
unen intervalos que sólo se tocan en un extremo.

## 2. Un único sistema de coordenadas expansivo para ambos mapas

Introducir z=log x. Si y=T(x), sobre una rama de T,

    d(log y)/d(log x)=B x/y > B/2.

Si y=S(x), escribir la rama como y=x/(B−c x), con entero
c=B−1+k. Entonces S'(x)=B y²/x², de donde

    d(log y)/d(log x)=B y/x > B/2.

Ambas desigualdades siguen exclusivamente de x,y en (1/2,1).
En particular, no se necesita B>=5, ni una restricción sobre el número o la
posición de las letras S. Para dos puntos que siguen las mismas ramas durante
m pasos y permanecen altos, el teorema del valor medio, aplicado sucesivamente
en la coordenada z, da

    |log w(x)−log w(x')| >= (B/2)^m |log x−log x'|.

La desigualdad puede escribirse estricta cuando x != x'. Los puntos
intermedios entre ambas trayectorias permanecen en la misma rama y son altos
por monotonía. El diámetro logarítmico de H es log 2, por lo que un itinerario
de ramas completamente determinado admite a lo sumo un punto alto eterno.

## 3. Poda del grafo y su realimentación

Sea U una unión finita de intervalos abiertos disjuntos que contiene Y_B.
El refinamiento exacto

    F(U)=U intersect T^(-1)(U) intersect S^(-1)(U)

también contiene Y_B. Cada celda del refinamiento está dentro de una rama
de cada mapa; las discontinuidades y las preimágenes de las fronteras no
pertenecen a F(U). Las inversas se calculan racionalmente:

    T_k^(-1)(y)=(y+k)/B,
    S_k^(-1)(y)=B y/(1+(B−1+k)y).

Se pone una arista i --g--> j cuando g(I_i) intersecta I_j en un intervalo
no vacío. Una celda sin sucesor para alguna letra no contiene puntos de Y_B.
Se la elimina y se repite hasta alcanzar el núcleo vivo. Esta poda es segura
por inducción: si x pertenece a Y_B, también g(x) pertenece a Y_B, por lo que
la celda de x no puede ser eliminada antes que la de g(x).

La unión de las celdas vivas puede utilizarse como U en el refinamiento
siguiente. No hace falta conservar las celdas ya descartadas. Esto no es una
hipótesis de densidad ni una truncación de altura; conserva exactamente la
implicación Y_B contenido en U en cada paso.

## 4. Teorema del selector local

Supóngase que, en el núcleo vivo finito, para cada celda I_i existe una letra
g_i en {T,S} con exactamente un sucesor vivo, denotado f(i). La letra puede
variar de una celda a otra. Entonces:

1. Cada celda contiene a lo sumo un punto de Y_B.
2. Y_B es finito, con cardinalidad a lo sumo el número de celdas vivas.
3. Todos los puntos de Y_B son racionales.
4. Y_B se obtiene exactamente resolviendo los ciclos Möbius del selector,
   conservando sus candidatos racionales admisibles y tomando el mayor
   subconjunto cerrado bajo ambos mapas.

**Demostración de 1 y 2.** Si dos puntos de Y_B estuvieran en la misma celda,
seguirían, por la elección de las letras y la unicidad de sus sucesores, la
misma sucesión de celdas y ramas. La expansión de la sección 2 multiplicaría
su distancia logarítmica por al menos (B/2)^m para todo m. Esto contradice
el diámetro log 2. El argumento no presupone que el grafo de intersecciones
sea exacto: puede contener aristas espurias. La pertenencia de Y_B a todas
las cubiertas y la unicidad de la arista seleccionada bastan.

**Demostración de 3.** Y_B es T-cerrado y finito. Para cualquier x en Y_B,
su órbita T es eventualmente periódica. Una composición de m ramas T es
de la forma B^m x−a, con entero a. Un punto periódico satisface
(B^m−1)x=a y es racional. Las preimágenes por ramas T, (x+k)/B,
también son racionales. Por tanto todo Y_B es racional.

**Demostración de 4.** El grafo i -> f(i) es funcional finito. Cada órbita
alcanza un ciclo y cada rama seleccionada es una transformación Möbius
racional invertible. Las ecuaciones de sus ciclos y las inversas de sus
árboles contienen todos los puntos de Y_B. La verificación de pertenencia
estricta y de las ramas elimina únicamente candidatos espurios. Finalmente,
el mayor subconjunto de candidatos cerrado bajo T y S está contenido en
Y_B por definición, mientras que los pasos anteriores ya contenían Y_B.
La igualdad queda demostrada.

## 5. Resolución exacta y raíces irracionales

Las matrices de las ramas son

    T_k = [[B,−k],[0,1]],
    S_k = [[1,0],[−(B−1+k),B]].

Si la matriz compuesta de un ciclo es M=[[a,b],[c,d]], su punto fijo satisface

    c x²+(d−a)x−b=0.

Cuando c != 0, el discriminante es Delta=(d−a)²+4bc. Hay raíces racionales
exactamente cuando Delta es un cuadrado entero no negativo. Se prueban las
dos raíces racionales y se comprueba cada tramo del ciclo con aritmética
exacta, incluidos los extremos abiertos. A lo sumo una raíz puede realizar
el itinerario, por la sección 2. Si c=0, la ecuación es lineal, salvo el
caso de una matriz escalar. Este último no admite un ciclo alto: la identidad
tendría derivada logarítmica 1, mientras que la composición de ramas altas
del ciclo tiene derivada mayor que (B/2)^m>1.

Las raíces cuadráticas irracionales pueden descartarse antes del cierre:
la sección 4.3 demuestra que ningún punto del superviviente común finito
puede ser irracional. Equivalentemente, una transformación Möbius racional
invertible no convierte una raíz irracional en racional. No se afirma que
el itinerario seleccionado carezca de puntos irracionales aislados; se afirma
que ninguno puede sobrevivir simultáneamente a todos los iterados de T y S.

Hay además un control de signos específico de estas ramas. Sus matrices
tienen diagonales positivas y entradas fuera de la diagonal no positivas;
esta forma se preserva al multiplicarlas. Si el ciclo contiene ambas letras,
las dos entradas fuera de la diagonal son estrictamente negativas. Por tanto
Delta=(d−a)²+4bc>0, y el producto de las dos raíces es −b/c<0: exactamente
una raíz es positiva y la otra negativa. El algoritmo verifica igualmente
las raíces de manera exacta, sin depender de un cálculo numérico de signos.

Una inversa de M en un candidato y es

    x=(d y−b)/(a−c y),

si el denominador no es cero. Esta fórmula reconstruye los árboles que
desembocan en los ciclos. Se filtra por pertenencia a la celda original.

## 6. Auditoría computacional y alcance del resultado

`mixed_scan.cpp` adapta el enumerador GMP canónico de B206, del repositorio
FacundoFirmenich/Kwantorithmics_mayab_iching, commit
da69d439d5b1ebf21ca6fbd7bb06c5db0dc36f02, fichero
research/rc33_attack/minima/MIN1_20261202_B206/scan.cpp,
blob 1829f01f717c8fd1e18e6162f438382ef2a4cb20.
La adaptación permite elegir B por argumento y sustituye la condición
«T tiene un sucesor en todas las celdas» por «alguna letra tiene un sucesor
en cada celda». Conserva las dos podas canónicas, FIFO y barridos síncronos.

`verify_mixed_core.py` reconstruye con Fraction la geometría de todo núcleo
informado, comprueba los sucesores seleccionados, resuelve los ciclos por
ecuaciones cuadráticas exactas y calcula el cierre y sus SCC terminales.
Esta verificación es independiente de la enumeración C++, pero sólo verifica
el núcleo final: no es una segunda enumeración de todas las celdas iniciales.
Las dos podas C++ también comparten el enumerador de celdas y aristas.

`interval_mixed_v3.py` y `verify_mixed_v3.py` son implementaciones Python
del refinamiento realimentado. El segundo reconstruye las particiones por
puntos de corte y usa una poda síncrona distinta de la del generador. En esta
exportación pública se comparten los auxiliares racionales exact_arithmetic.py;
no se afirma independencia total de código. La resolución de candidatos no
importa la del generador. Se completó la comprobación integral para B54 como control
del método, sin atribuir a B54 nueva cobertura: la rama canónica ya excluía
todas las bases hasta206.

`audit_mixed_known.py` comprueba un ciclo realmente mixto T,S,T,S sobre el
testigo canónico de cinco estados en B=88011536665779. La raíz positiva es
406/731, la otra raíz es negativa y el cierre recupera exactamente los cinco
estados. Los intervalos de ese control sólo aíslan el componente conocido;
no se presentan como una cubierta de todo el superviviente de esa base.

El teorema de selección local es válido para todas las bases B>=3. Su
aplicación a una base concreta exige que la enumeración alcance el criterio;
un límite de memoria, tiempo o profundidad no proporciona exclusión alguna.
El teorema no demuestra que siempre se alcance el criterio, no descarta
componentes de más de cinco estados y no determina por sí solo MIN1.
