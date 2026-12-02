# RC3.3 — Densidades locales, reciprocidad y límite de las cribas finitas

## Alcance y resultados

Se estudia el contrato binario normal, con A,C,D,Q impares positivos
coprimos dos a dos, E impar, gcd(A,E)=1, D=2E-jA, j∈{1,-1},

    A<C<Q<2A, 2A<D<2C, A<E<2A, E≠Q,

las cuatro puertas A|(E²-Q²), C|(D²-Q²), D|(C²-4A²), Q|(C²-A²),
y la compatibilidad de las seis congruencias de base

    BQ≡E(A), BQ≡D(C), BC≡2A(D), BA≡C(Q), B≡1(E), B≡0(2).

Se obtienen cuatro resultados exactos:

1. La densidad p-ádica completa para cada primo impar, incluidas las
   valuaciones y el solapamiento CRT con E.
2. Una ley de reciprocidad cruzada; agota la compatibilidad de los cuatro
   símbolos agregados, sin pretender clasificar todos los símbolos entre
   los ocho factores.
3. La imposibilidad de obtener una cota global de altura usando únicamente
   las condiciones locales del contrato en un conjunto fijo de primos,
   aun conservando íntegramente la geometría y la primitividad global.
4. El volumen arquimediano ponderado exacto de ambas cámaras.

La interpretación de una cuenta real como C(log H)^5 sigue sin prueba.
No se declara segunda tupla genuina, unicidad global ni un mínimo de base.

La fuente del contrato y de las escisiones queda fijada en el commit
`4a69467b59f0ced21097d84400a8b12b9feeaca2`, fichero
`research/rc33/executed-offensive-20261202/binary/BILINEAR_CRT_REDUCTION.md`
del repositorio `FacundoFirmenich/primitive-radix-mobius-dynamics`,
blob `e5cd82e3e2067f681e827b08c4114ad6db13d97f`.

## 1. Densidad local exacta

Fijar un primo impar p. Se normaliza la medida de Haar de Z_p^4 a uno.
Las coordenadas pueden ser (A,C,Q,E) o (A,C,Q,D), porque
D=2E-jA es un cambio afín invertible sobre Z_p para ambos j.

La primitividad local exige que a lo sumo uno de A,C,D,Q sea divisible
por p. Si ninguno lo es, todas las puertas tienen módulo local unidad.
Aunque p divida E, la única congruencia activa es B≡1 módulo la parte
p-primaria de E, y es compatible. La masa de esta región es

    r^4, r=1-1/p.

Supóngase que exactamente un módulo tiene valuación k≥1. Los otros tres
son unidades. Las puertas en A,D exigen, respectivamente,

    D≡±2Q (p^k),   C≡±2A (p^k).

Cada una aporta masa 2 r^3 p^(-2k). En esas dos regiones E es unidad,
por lo que no aparece una restricción CRT adicional.

Las puertas en C,Q exigen, respectivamente,

    D≡±Q (p^k),   C≡±A (p^k).

Para C, la raíz positiva fuerza B≡1 (p^k) y siempre es compatible con E.
La raíz negativa fuerza B≡-1 (p^k); se debe excluir p|E. Condicionando
A a ser unidad, E=(D+jA)/2 se anula módulo p en exactamente una de las
p-1 clases de A. La contribución total de las dos raíces queda multiplicada
por 2-1/(p-1), en lugar de 2. Para Q ocurre lo mismo, variando D entre
sus p-1 clases unidad.

Por tanto, el factor local completo es

\[
\boxed{\rho_p=
\left(1-\frac1p\right)^4+
\left(8-\frac2{p-1}\right)
\frac{(1-1/p)^3}{p^2-1}.}
\]

Es estrictamente positivo para todo primo impar, independiente de j, y

    ρ_p=1-4/p+14/p²-30/p³+O(p^-4).

El factor sin compatibilidad con E es

    ρ_p^(0)=r^4+8r^3/(p²-1).

En particular

    ρ_p^(0)-ρ_p=2(p-1)/(p³(p+1)),
    ρ_p/ρ_p^(0)=1-2/p³+O(p^-4).

El producto de estos cocientes sobre los primos impares converge a un
número estrictamente positivo. Esto demuestra que **esta corrección local
CRT concreta no crea una obstrucción divergente**. No demuestra una
asíntota para la cuenta de núcleos enteros de altura acotada.

### Conteo finito módulo p^n

Sea ρ_(p,n) la proporción exacta de residuos módulo p^n que satisfacen
la primitividad local, las puertas hasta la valuación visible y la
existencia de un residuo B que satisface las congruencias locales. Entonces

\[
\rho_{p,n}=r^4+
\left(8-\frac2{p-1}\right)r^3\sum_{k=1}^{n-1}p^{-2k}
+\left(8-\frac2{p-1}\right)r^2p^{-2n}.
\]

El último término usa P(v_p(m)≥n)=p^-n, en lugar de la probabilidad de
valuación exactamente n. En particular

\[
\boxed{p^4\rho_{p,1}=(p-1)^4+8(p-1)^2-2(p-1).}
\]

`local_counts.cpp` enumera las coordenadas originales (A,C,Q,E), comprueba
las puertas y prueba directamente la existencia de B para cada residuo con
un módulo activo. No utiliza estas fórmulas para aceptar candidatos.
La verificación incluye ambos j, los primos 3,5,7,11,13,17,19 al primer
nivel, y además 3²,3³,5²,7²: 22 casos y 13.907.158 residuos examinados.

**Límite lógico.** El producto de densidades p-ádicas no se puede sustituir
sin justificación por una probabilidad de cuatro divisibilidades con módulos
variables comparables a la altura. La existencia de CRT para módulos
coprimos tampoco demuestra equidistribución en la caja arquimediana.

## 2. Reciprocidad cruzada exacta

Esta sección necesita sólo las cuatro puertas homogéneas y la
coprimalidad par a par. No necesita E ni la jaula arquimediana.
Definir las escisiones mediante

    A_-=gcd(A,D-2Q), A_+=gcd(A,D+2Q),
    C_-=gcd(C,D-Q), C_+=gcd(C,D+Q),
    D_-=gcd(D,C-2A), D_+=gcd(D,C+2A),
    Q_-=gcd(Q,C-A), Q_+=gcd(Q,C+A).

Son productos unitarios: A=A_-A_+, etc. Los denominadores son impares
y todos los símbolos de Jacobi empleados son ±1.

Sea J(a;m) el símbolo de Jacobi y P_+=A_+C_+D_+Q_+. Las escisiones dan

    J(D;A) J(Q;A)=J(2;A) J(-1;A_+),
    J(D;C) J(Q;C)=J(-1;C_+),
    J(C;D) J(A;D)=J(2;D) J(-1;D_+),
    J(C;Q) J(A;Q)=J(-1;Q_+).

Por ejemplo, en A_- se tiene D≡2Q y en A_+ se tiene D≡-2Q.
La multiplicatividad del símbolo produce la primera igualdad sin exigir
que los factores sean libres de cuadrados.

Multiplicar las cuatro igualdades y aplicar reciprocidad a los pares
(A,D),(A,Q),(C,D),(C,Q). El signo resultante es

    (-1)^[(ε(A)+ε(C))(ε(D)+ε(Q))],   ε(n)=(n-1)/2 mod2.

Como ε(AC)=ε(A)+ε(C), queda la ley

\[
\boxed{
J(2;AD)\,J(-1;P_+)=
(-1)^{\frac{AC-1}{2}\frac{DQ-1}{2}}.
}
\]

La reciprocidad y sus leyes suplementarias se consultaron en NIST DLMF,
§27.9, ecuaciones 27.9.1–27.9.3 y su extensión a Jacobi:
https://dlmf.nist.gov/27.9 . El argumento anterior es la derivación nueva
para estas cuatro puertas.
Como fuente primaria con demostración se verificaron también los teoremas
10 y 15 y los lemas 2 y 11 de Stephen McAdam, *Quadratic reciprocity and
the Jacobi symbol*, University of Texas at Austin:
https://web.ma.utexas.edu/users/mcadam/monographs/QuadRec.pdf .

### Qué información agrega

El lado izquierdo depende de AD módulo 8 y de P_+ módulo 4; el derecho,
de AC y DQ módulo 4. Es una restricción global entre escisiones, pero es
un número finito de clases de paridad y no contiene una escala de altura.
No demuestra que toda condición de reciprocidad posible se reduzca a ella.

Sí agota la compatibilidad de **estas cuatro ecuaciones agregadas**.
Tomando como incógnitas los símbolos

    J(Q;A), J(D;A), J(D;C), J(Q;C),

y sustituyendo sus recíprocos, la matriz binaria de exponentes es

    [1 1 0 0]
    [0 0 1 1]
    [0 1 1 0]
    [1 0 0 1].

Tiene rango 3 sobre F_2 y su única dependencia entre filas es la suma de
las cuatro. La ley encuadrada es exactamente esa condición. Cuando se
cumple, el sistema de símbolos tiene dos asignaciones formales; esto no
afirma que ambas sean realizables por enteros.

En el testigo conocido P_+≡3 (4), AD≡5 (8), AC≡1 (4). Los dos símbolos
del lado izquierdo son -1 y su producto coincide con el signo +1 de la
derecha. También se verificó la ley en las 287 cuádruplas de enteros
positivos impares ≤61, coprimos dos a dos, que satisfacen las cuatro
puertas homogéneas. Ese control finito no reemplaza la demostración.

## 3. Ningún conjunto fijo de filtros p-ádicos controla la altura

### Cámara j=1

Sea S cualquier conjunto finito de primos impares. Para cualquier entero
t>0 divisible por 210 y por todos los primos de S, definir

\[
(A,C,D,Q,E)=
(20t+1,30t+1,44t+1,36t+1,32t+1).
\]

Todos son impares y D=2E-A. Las desigualdades estrictas de la jaula
valen para t≥1; E≠Q. Los gcd entre dos expresiones rt+1,st+1 dividen
r-s. Los factores primos de las diferencias entre 20,30,44,36 pertenecen
a {2,3,5,7}, todos divisores de t. Para cualquiera de esos primos,
rt+1≡1; por tanto los cuatro números A,C,D,Q son coprimos dos a dos.
El mismo argumento con 32-20=12 prueba gcd(A,E)=1.

De hecho los cinco números son coprimos dos a dos: gcd(E,C)|2 y
gcd(E,Q)|4, por lo que ambos gcd son 1 al ser impares; gcd(E,D)|12
también es 1 porque t es múltiplo de 3. En particular g=h=1 en toda
esta familia. No se afirma que la familia tenga densidad positiva en
el politopo de cuatro dimensiones.

Para p∈S, los cinco números son unidades en Z_p. Cada puerta tiene
módulo local unidad; la compatibilidad CRT local es automática. Esto
vale a **toda potencia de cada p**, no sólo módulo p. Se conserva además
la condición binaria de B, porque los cinco módulos son impares.
En p=2, las cinco coordenadas son unidades y las cuatro puertas tienen
valuación de módulo cero; la única congruencia adicional es B≡0 (2).
Así la afirmación de admisibilidad local incluye también el primo 2.

Sin embargo

    E²-Q²=-272t²-8t,
    20²(E²-Q²)≡-112 (mod A), gcd(20,A)=1.

La primera puerta global implicaría A|112. Para t≥210 se tiene A>112,
de modo que **ninguna de estas tuplas es un núcleo genuino**.

### Cámara j=-1

Para t divisible por 42 y por todos los primos de S, utilizar

\[
(A,C,D,Q,E)=
(20t+1,34t+1,66t+3,38t+1,23t+1).
\]

Aquí D=2E+A. La jaula vale para t≥1, todos los números son impares porque
t es par, y las posibles divisiones comunes entre A,C,D,Q quedan en los
primos 2,3,7 por los determinantes de sus formas afines. En t≡0 (42),
los tres primeros módulos de constante 1 son unidades en esos primos;
en p=3 sólo D es divisible, y lo es exactamente una vez. Resulta
coprimalidad par a par. Además gcd(A,E)|3 y ambos son 1 módulo 3.

Para p∈S distinto de 3, los cinco números son unidades. En p=3,
D tiene valuación 1, C²-4A²≡0 (3), y B≡2 (3) satisface la única
congruencia activa; E es unidad. Así todas las condiciones locales se
cumplen a toda potencia también en este caso.

En p=2, t es par y las cinco coordenadas son impares: las puertas locales
son vacuas y B≡0 (2) es compatible con B≡2 (3). Por tanto aquí también
se conserva el contrato local binario. Finalmente

    20²(E²-Q²)≡-315 (mod A),

y la primera puerta global implicaría A|315, imposible para t≥42.

### Conclusión exacta

Para cualquier S finito y cualquier altura H existen tuplas por encima
de H que satisfacen la geometría, la primitividad global y el contrato
local completo en cada p∈S, a todas sus potencias. Aun así, fallan una
puerta global. Por tanto **esas condiciones locales en un conjunto fijo
de primos no pueden proporcionar la cota global de altura**.

No se niega la utilidad de cribas con primos que crecen con la altura,
restricciones entre factores enteros, reciprocidad más fina o un argumento
global. Tampoco se confunden estos pseudocandidatos locales construidos
con soluciones del problema.

## 4. Volumen arquimediano ponderado

Escribir C=Ax, Q=Ay, E=Az. El elemento

    dA dC dQ dE /(A C D Q)

se convierte en

    (dA/A) dx dy dz/[x y (2z-j)].

Para j=1 se tiene 1<x<y<2 y 3/2<z<min(2,x+1/2). Así

    I_1=(1/2)∫[1,3/2]log(2/x)log(x) dx/x
       +(log(3/2)/2)∫[3/2,2]log(2/x) dx/x

y por integración elemental

\[
\boxed{I_1=\frac{\log^3 2-\log^3(4/3)}{12}.}
\]

Para j=-1, 3/2<x<y<2 y 1<z<x-1/2, por lo que

    I_-1=(1/2)∫[3/2,2]log(2/x)log(2x/3) dx/x

y

\[
\boxed{I_{-1}=\frac{\log^3(4/3)}{12},\qquad
I_1+I_{-1}=\frac{\log^3 2}{12}.}
\]

Un segundo orden de integración da un control independiente: para cada z,
integrar primero 1< x<y<2 con x>z-j/2. La integral doble es
(1/2)log²(2/(z-j/2)); poniendo u=z-j/2, queda

    (1/4)∫ log²(2/u) du/u,

con u∈(1,3/2) para j=1 y u∈(3/2,2) para j=-1. Su primitiva es
-log³(2/u)/12, que reproduce las dos fórmulas.

En la capa A∈[H,2H], la integral ponderada es log(2) I_j. El número de
tuplas impares aporta la densidad de retícula 1/16. El promedio condicional
sobre enteros impares de 2^ω es efectivamente (4/π²)log H+O(1): no se
detectó un error en esa constante individual. Por tanto el modelo bruto
que multiplica las cuatro medias lleva, en su término principal formal, a

    ((2/π²)^4 I_j/5) (log H)^5.

La integración es exacta; la sustitución por ese modelo de raíces no lo es.

## 5. Qué se puede y qué no se puede inferir de la heurística

La coprimalidad no debe valorarse con la distribución uniforme cuando se
ponderan los módulos por 2^ω. En el modelo de cuatro módulos independientes
con ese peso, la probabilidad local inclinada de p|m es 2/(p+1).
En efecto, el factor local es 1+2∑[k≥1]p^-k=(p+1)/(p-1), y la masa
asignada a k≥1 es 2/(p-1); dividir ambas cantidades da 2/(p+1).
La probabilidad de que p divida a lo sumo uno de los cuatro es

\[
\boxed{R_p^{\rm cop}=
\left(\frac{p-1}{p+1}\right)^4+
4\frac2{p+1}\left(\frac{p-1}{p+1}\right)^3
=\frac{(p-1)^3(p+7)}{(p+1)^4}.}
\]

Este factor es 5/16 en p=3. Además R_p^cop=1-24/p²+O(p^-3), de modo
que el producto sobre primos impares converge a un número positivo. La
coprimalidad ponderada, por sí sola, no cambia el exponente logarítmico de
**ese modelo auxiliar**. Sí cambia fuertemente la constante. El producto
parcial hasta 10^6 es aproximadamente 0,07580285987589368.

Por ejemplo, el término principal bruto para j=1 da aproximadamente
4,37387 en H=10^6 y 33,21409 en H=10^9. Aplicar sólo esta corrección
ponderada los cambia a 0,33155 y 2,51772. No son predicciones validadas:
se ignoran otras correcciones y términos inferiores del modelo, y no está
justificada la independencia que vincularía el modelo a núcleos enteros.
Sirven para demostrar que el rango «8–10» no sale del argumento escrito
sin especificar y justificar su constante completa.

### Otra normalización local, explícitamente distinta

Condicionar las variables restantes a ser unidades cambia 2/p^k por
2/φ(p^k). Si además se promedia la compatibilidad CRT con E, se obtiene
otro modelo de pesos: w_A(p^k)=w_D(p^k)=2p/(p-1),
w_C(p^k)=w_Q(p^k)=(2-1/(p-1))p/(p-1). Su factor corrector frente al
producto de las cuatro medias 2^ω es

    R_p^units,CRT=(p^4+4p³-12p²+6p+1)/(p+1)^4
                 =1-2p(9p-1)/(p+1)^4.

Su producto es positivo y aproximadamente 0,1293. Se entrega para hacer
explícita la diferencia entre condicionamientos; **no se identifica con
una constante demostrada de la cuenta real**. Los dos productos tampoco
se multiplican entre sí: cada uno incorpora su propio tratamiento de la
coprimalidad.

El programa registra productos racionales exactos hasta N=10000 y cotas
elementales para sus colas: si P_N es el producto correspondiente,

    P_N(1-24/N) ≤ P_∞^cop ≤ P_N,
    P_N(1-18/N) ≤ P_∞^units,CRT ≤ P_N.

Se usan 1-R_p^cop<24/p², 1-R_p^units,CRT<18/p²,
∑[n>N]n^-2≤1/N y ∏(1-a_n)≥1-∑a_n. No se requiere una
estimación de distribución de primos para estas cotas.

### Dictamen sobre la inferencia global

La cancelación formal de potencias H^4 H^-4 identifica un régimen crítico,
pero no prueba que exista una constante positiva para el conteo real. Para
obtener C(log H)^5 faltan estimaciones uniformes de las correlaciones entre
las cuatro divisibilidades, sus escisiones y las restricciones arquimedianas.
Tampoco existe aquí un modelo probabilístico que permita atribuir una
«probabilidad de falsedad» a la unicidad.

La existencia de restricciones globales más finas no está decidida. La ley
de Jacobi agregada es una restricción finita de paridades; los factores
locales CRT explícitos convergen; los filtros en primos fijos no controlan
la altura. Estas tres afirmaciones delimitan con precisión qué mecanismos
ya se comprobaron y qué clase de argumento global sigue haciendo falta.

## 6. Comprobación de la media individual sobre impares

La identidad 2^ω(n)=∑[d|n]μ²(d) permite demostrar la constante sin
usar independencia. La cuenta de impares libres de cuadrados es

    ∑[n≤X,n impar] μ²(n)=(4/π²)X+O(√X).

Se obtiene expandiendo μ²(n)=∑[k²|n]μ(k), con k impar, y usando
(1/2)∏[p impar](1-p^-2)=4/π². Sumación parcial da

    ∑[d≤X,d impar] μ²(d)/d=(4/π²)log X+O(1).

Finalmente, contar los múltiplos impares de cada d impar produce

    ∑[n≤X,n impar] 2^ω(n)
      =(X/2)∑[d≤X,d impar]μ²(d)/d+O(X)
      =(2/π²)X log X+O(X).

Al dividir por la cantidad de impares X/2+O(1), el promedio es
(4/π²)log X+O(1). El punto no resuelto es multiplicar cuatro de esas
medias en presencia de las cuatro puertas, no esta constante individual.
