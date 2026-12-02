# Censo exacto de SCC con denominadores acotados, cardinalidad libre

## 1. Alcance

Para cada base B y cota Q, `bounded_scc.cpp` determina todas las componentes
altas, racionales, finitas, cerradas y fuertemente conexas cuyos denominadores
reducidos son todos <=Q. No se fija su cardinalidad. Un testigo positivo es
un conjunto invariante exacto, independiente de Q. Una ausencia de testigos
sólo excluye componentes dentro de la cota Q; no excluye la base globalmente.

## 2. Enumeración inductiva completa del superviviente de T

Sea A_q el conjunto de numeradores p, q/2<p<q, gcd(p,q)=1, para los cuales
la órbita completa de p/q bajo T_B permanece en (1/2,1).

Si gcd(B,q)=1, T_B preserva el denominador reducido y actúa mediante la
permutación p -> Bp mod q. Se recorren sus ciclos modulares: un ciclo se
acepta exactamente si todos sus residuos son >q/2. Se conservan únicamente
los ciclos de residuos coprimos con q. Como la multiplicación por B preserva
gcd(p,q), basta comprobar la coprimalidad una vez por ciclo aceptado.

Si g=gcd(B,q)>1, escribir d=q/g y b=B/g. Entonces gcd(b,d)=1 y

    T_B(p/q)=((b p mod d)/d)

en forma reducida, siempre que gcd(p,q)=1. Por tanto p pertenece a A_q si
y sólo si p es alto, coprimo con q, y

    b p mod d pertenece a A_d.

Como d<q, A_d ya se conoce. Para cada a de A_d se generan todas las
soluciones p congruentes con b^(-1)a mod d en q/2<p<q, y se filtran por
gcd(p,q)=1. Esto prueba, por inducción en q, la exhaustividad de cada A_q.
No se descartan estados por el tamaño de su período ni por un tiempo de
escape prefijado.

## 3. Cierre por ambos mapas

Sobre la unión finita de todos los A_q/q para q<=Q, se calculan exactamente
las imágenes racionales. Para x=p/q reducido,

    T_B(x)=(Bp mod q)/q,
    S_B(x)=p/(p+(B(q−p) mod p)).

La primera fracción se reduce por gcd(B,q); la segunda por gcd(B,p).
Las fórmulas del código usan primero B mod q o B mod p, evitando productos
innecesariamente grandes. Con las cotas efectivamente ejecutadas, todos
los productos modulares caben holgadamente en uint64.

Se elimina cualquier estado cuya imagen por alguna letra esté fuera del
conjunto, y se propaga la eliminación por las incidencias inversas. El
resultado es el mayor subconjunto cerrado bajo ambas letras. Toda SCC
cerrada admisible con denominadores <=Q debe estar contenida en él.

Se calculan después sus SCC. Una SCC se acepta como componente cerrada
exactamente si ambas imágenes de todos sus vértices permanecen en la misma
SCC. Cada letra es una permutación exactamente cuando tiene tantas imágenes
distintas como vértices. Ésta es la prueba de no permutacionalidad usada.

## 4. Controles efectuados

La implementación C++ se contrastó con una enumeración independiente de
toda la cuadrícula racional, usando Fraction y poda directa de conjuntos,
en B=209,210,231,256,330,2310 con Q=200. Coincidieron todos los supervivientes
de T, los puntos del mayor cerrado, la cantidad y los tamaños de las SCC,
y el número de componentes no permutacionales. El control está en
`BOUNDED_REGRESSION_VERIFIED.json` y se reproduce con
`verify_bounded_regression.py`.

Como control positivo, en B=88011536665779 y Q=2000 el algoritmo recuperó
una única SCC no permutacional:

    {406/557, 406/731, 712/731, 1218/1265, 712/1265}.

Es el testigo canónico conocido, no un nuevo hallazgo. Sus diez aristas se
verifican directamente con Fraction. Este control comprueba que la poda
del buscador no elimina indiscriminadamente todas las SCC no permutacionales.

## 5. Familias adicionales exploradas

El censo de bases261..20260 con Q=2000 proporciona SCC permutacionales
genuinas de hasta siete estados. Se extraen sus conjuntos de fracciones,
se eliminan duplicados y se intentan dos construcciones suficientes:

* Añadir z=p/(r h) a una órbita S de numerador p y exigir T(z)=a/h.
* Añadir z=(r a)/q a una órbita T de denominador q y exigir S(z)=a/h.

Se conserva el comportamiento de las otras fibras y, en las fibras nuevas
no designadas como contractivas, se exige un punto fijo de la otra letra.
Todas las congruencias se resuelven mediante CRT generalizado, sin suponer
coprimalidad de los módulos. Se comprueba después el grafo racional completo.
Esta construcción es suficiente, no exhaustiva. Su fracaso en los79
conjuntos de semillas obtenidos no constituye una obstrucción general.

Una segunda búsqueda positiva varía la clase de la base conocida manteniendo
su residuo módulo M/d, donde M=223336848698040 y d es uno de sus bloques
primarios, o el producto de dos bloques distintos limitado a1000.
Se examinan todas las bases B<88011536665779 de esas clases. La lista
deduplicada contiene3861 bases y figura en `CRT_PERTURBATION_BASES.json`.
Su evaluación con Q=4000 conserva exclusivamente el alcance finito aquí
explicado, incluso si ninguna base de la lista produce un testigo.
