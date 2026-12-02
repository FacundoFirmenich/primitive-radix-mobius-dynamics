# Acoplamiento simultáneo: forma de Smith, adjugada y crecimiento ternario

## Contrato y alcance

Se conservan A,C,D,Q positivos impares y coprimos dos a dos, con

    A<C<Q<2A, 2A<D<2C,
    A|D²−4Q², C|D²−Q², D|C²−4A², Q|C²−A².

Las condiciones sobre E y el CRT completo siguen siendo necesarias para
realizabilidad. Los teoremas de este documento ya valen bajo las condiciones
anteriores; no identifican un candidato con un núcleo realizable.

Para cada orientación ε,η,θ,ζ∈{−1,1}, escoger los factores canónicos

    b=A/gcd(A,D−2εQ), d=C/gcd(C,D−ηQ),
    e=D/gcd(D,2A−θC), f=Q/gcd(Q,C−ζA).

Definir enteros a,c,v,q por

    a=b(2εQ−D)/A, c=d(D−ηQ)/C,
    v=e(2A−θC)/D, q=f(C−ζA)/Q.

Los cuatro factores son impares y coprimos dos a dos. La escisión canónica
da gcd(a,b)=gcd(c,d)=gcd(v,e)=gcd(q,f)=1. Además a,v son impares y c,q
pares. La matriz entera simultánea es

    R = [[a,0,b,−2εb],
         [0,−c,d,−ηd],
         [2e,−θe,−v,0],
         [−ζf,f,0,−q]],       R(A,C,D,Q)^T=0.

Los signos se conservan; a puede ser negativo. No se toma una matriz
aislada de dos filas: el objeto aquí es la matriz completa de las cuatro
escisiones.

## 1. Teorema de saturación uniforme

**Teorema.** La forma normal de Smith de R es

    diag(1,1,δ,0),    δ | |4εθ−ηζ|.

En particular, δ es 1,3 o5; para cada orientación el divisor posible es
únicamente3 o únicamente5. Es el contenido común de los dieciséis menores
3×3 y no depende de la altura ni de una cota sobre los factores.

### Rango

R tiene rango3. El núcleo contiene el vector positivo x=(A,C,D,Q), por lo
que el rango es≤3. Un núcleo de dimensión≥2 daría un plano racional en el
que las cuatro relaciones de rama hacen anular simultáneamente los cuatro
resultantes de Plücker. La no degeneración ya demostrada para el factor2
lo impide. Ninguna función coordenada del plano puede anularse
idénticamente, porque el plano contiene x positivo.

También puede obtenerse el rango3 directamente a partir del lema de las
cuatro ternas de la sección2, cuya prueba no depende del teorema de Smith.

### Los dos primeros factores invariantes

El gcd de los coeficientes es1, ya que gcd(a,b)=1. Dos de los menores2×2
son ±2be y ±df. Como b,d,e,f son impares y coprimos dos a dos,

    gcd(2be,df)=1.

Por tanto el gcd de TODOS los menores2×2 es1 y los dos primeros factores
invariantes son1. Sea δ el gcd de los menores3×3.

### Coprimalidad de δ con 2bdef

Si un primo p divide b, el menor de filas A,C,Q y columnas A,D,C se reduce
módulo p a adf, que es una unidad. Si p divide d, un menor análogo se reduce
a ±4cbe. Si p divide e, se obtiene ±2vbf; si p divide f, ±2qde. Los cuatro
productos son unidades módulo el primo correspondiente, por la
primitividad de filas y de factores. Así ningún primo de bdef divide δ.

Módulo2, el menor de filas A,C,D y columnas A,C,D es

    det [[1,0,1],[0,0,1],[0,1,1]]=1.

Luego gcd(δ,2bdef)=1.

### Eliminación simultánea por complemento de Schur

Trabajar módulo δ y dividir las filas por b,d,e,f, que son unidades. La
matriz normalizada es

    M = [[α,0,1,−2ε],
         [0,−γ,1,−η],
         [2,−θ,−ν,0],
         [−ζ,1,0,−τ]],

con α=a/b, γ=c/d, ν=v/e, τ=q/f en Z/δZ. El bloque de filas A,D y
columnas C,Q tiene determinante ±2, una unidad. Como todos los menores3×3
son cero, su complemento de Schur es cero. Limpiando las unidades2εθ,
esto equivale a

    αηθ+4γε=0,
    2γνε+2εθ−ηθ=0,
    ατθ+2εθζ−4ε=0,
    2νε+τθ=0                  (mod δ).

Las dos últimas dan αν=θζ−2. Multiplicar la primera por ν y sustituir
la segunda elimina α,γ,ν,τ sin invertir ninguno de esos cofactores:

    ηζ−4εθ=0 (mod δ).

Por eso δ divide |4εθ−ηζ|, que es3 o5. Esto termina la prueba.

## 2. Ninguna de las cuatro ternas de filas degenera

El resultado es más fuerte que rango3: toda elección de tres filas tiene
rango3 en la jaula binaria, para cualquiera de las16 orientaciones.

Para verlo, normalizar las filas sobre Q. Los menores principales se
escriben como una coordenada positiva por una de las formas siguientes,
dividida por el producto de las otras tres coordenadas:

    N_A=2Aζ(D−ηQ)−C(2D−ηθζQ),
    N_C=−θD(ζA−C)+2εQ(2A−θC),
    N_D=D(ζA−C)+Q(2εC−ηζA),
    N_Q=D(4εA−ηθC)+2εηQ(θC−2A).

N_C=0 o N_Q=0 obligaría, por gcd(D,2Q)=1, a

    D | 2A−θC.

Esto es imposible: para θ=1, 0<2A−C<D/2; para θ=−1,
D<2A+C<2D.

N_D=0 obligaría, por gcd(D,Q)=1, a Q|C−ζA. Tampoco es posible:
para ζ=1, 0<C−A<Q/2; para ζ=−1, Q<C+A<2Q.

Si N_A=0, gcd(A,C)=1 y C impar fuerzan C|D−ηQ. Para η=1,
0<D−Q<C lo impide. Para η=−1, se tiene 2C<D+Q<4C, así que
D+Q=3C. Esto contradice la paridad: D+Q es par y3C es impar.

Todos los N_i son no nulos, y también los cuatro menores principales.
Cada terna de filas es, por tanto, independiente.

## 3. Adjugada integral y nuevas cotas de crecimiento

Como x es un vector primitivo del núcleo derecho, existe un vector entero
primitivo y del núcleo izquierdo tal que, escogiendo su signo,

    adj(R)=δ x y^T.

La sección2 prueba que los cuatro y_i son no nulos. Cada columna de la
adjugada tiene entonces contenido δ|y_i|; el gcd de esos contenidos esδ.
Esta identidad no convierte y en un nuevo núcleo del contrato.

El núcleo izquierdo tiene, además, una estructura primitiva uniforme:

    (y_A,y_C,y_D,y_Q) ≡(1,0,1,1) (mod2),
    gcd(y_A,y_D)=gcd(y_A,y_Q)=gcd(y_C,y_D)=gcd(y_C,y_Q)=1,
    gcd(y_A,y_C) |2−θζ,    gcd(y_D,y_Q) |2ε−η.

La paridad se obtiene resolviendo R^Ty=0 módulo2; su núcleo es generado
por(1,0,1,1), y y primitivo impide el vector cero. Las coprimalidades se
leen en las cuatro ecuaciones

    a y_A+2e y_D−ζf y_Q=0,
    −c y_C−θe y_D+f y_Q=0,
    b y_A+d y_C−v y_D=0,
    −2εb y_A−ηd y_C−q y_Q=0.

Por ejemplo, si h divide y_A,y_D, entonces h divide d y_C y f y_Q.
Las otras dos ecuaciones y gcd(c,d)=gcd(q,f)=1 obligan a h|y_C,y_Q,
por lo que h=1. Para las otras parejas cruzadas se hace la misma
eliminación, invirtiendo2 sólo cuando h es impar, como garantiza la
paridad ya establecida. Si h divide y_A,y_C, las dos primeras ecuaciones
dan h|(2−θζ)e y_D y h|(2−θζ)f y_Q. Las dos últimas dan h|v y_D y
h|q y_Q. Usando gcd(e,v)=gcd(f,q)=1 y la primitividad de y se obtiene
h|2−θζ. El caso y_D,y_Q da h|2ε−η de la misma manera.

Hay una segunda ley de coprimalidad que acopla los factores originales y
el núcleo izquierdo. Poner

    Λ_−=|4εθ−ηζ|, Λ_+=|4εθ+ηζ|,   Λ_−Λ_+=15.

Entonces, para b_i=(b,d,e,f),

    gcd(b_i,y_j)=1 si i≠j,
    gcd(b_i,y_i)=gcd(b_i,Λ_+).

En particular, gcd(bdef,y_A y_C y_D y_Q)=gcd(bdef,Λ_+)≤5, mientras
δ|Λ_−. Los dos primos excepcionales ocupan papeles complementarios.

Para probarlo, sean las escisiones opuestas \bar x_i=x_i/b_i. La fórmula
de la adjugada da la igualdad entera

    δ y_i ∏_{j≠i}\bar x_j=N_i.

Las escisiones canónicas son coprimas internamente, de modo que todos los
factores del denominador y δ son unidades módulo cada b_i. Módulo b,d,e,f,
respectivamente, se puede sustituir

    A=0, D=−2εQ;
    C=0, D=−ηQ;
    D=0, C=−2θA;
    Q=0, C=−ζA.

En cada columna, N_i queda igual a Λ_+ por una unidad con signo, mientras
los otros tres N_j quedan iguales a productos unitarios por ±2,±4 o±8.
Por ejemplo, módulo b, N_A=CQ(4ε+ηθζ) y los otros tres son unidades por
potencias de2. La imparidad y coprimalidad prueban las igualdades de gcd.

Poner z=C/A, h=Q/A, k=D/A. La jaula da

    1<z<h<2, 2<k<2z.

Los menores que se obtienen eliminando la columna A satisfacen las cotas
estrictas siguientes; su valor absoluto es δA|y_i|:

| Fila omitida | Cota del menor / producto de factores restantes |
|---|---:|
| A | 11/2 |
| C | 11/2 |
| D | 7 |
| Q | 11 |

Se verifican directamente con las siguientes estimaciones:

    A: 2/(zh)+2/(zk)+2/h+1/k <11/2;
    C: (z+1)/h+2(2+z)/k <3+z+1/z <11/2;
    D: (k/h)(1+1/z)+1/z+2 <4+3/z <7;
    Q: 4/z+4h/(zk)+1+2h/k <8/z+3 <11.

En consecuencia,

    δA <(11/2)def,
    δA <(11/2)bef,
    δA <7bdf,
    δA <11bde.

Son restricciones simultáneas y valen para cualquier elección de las
cuatro orientaciones, incluidos los factores menores de cada escisión.
Multiplicándolas:

    bdef >(4δ⁴A⁴/9317)^(1/3).

Si m_1≤m_2≤m_3≤m_4 son los cuatro factores menores ordenados, entonces

    m_1m_2m_3>A/11,
    m_3,m_4>(A/11)^(1/3).

Así, toda sucesión hipotética de altura ilimitada debe hacer crecer al
menos dos de los factores menores con exponente≥1/3 y el producto de los
cuatro con exponente≥4/3. La condición anterior por parejas, de exponente
1/4 en tres factores, sigue siendo válida. No se obtiene una cota superior
global de los factores ni del núcleo.

## 4. El dual de la adjugada: fórmula y ensayo delimitado

Definir z*=(b y_A,d y_C,e y_D,f y_Q). Es un vector del núcleo izquierdo
de la matriz normalizada. Su clase proyectiva es explícita:

    [z*]=[A N_A:C N_C:D N_D:Q N_Q].

El vector es un objeto aritmético real, pero no se ha probado que sus
coordenadas satisfagan las cuatro puertas originales. Transponer la matriz
no preserva automáticamente las ramas opuestas de las escisiones.

Se clasificaron las permutaciones de soporte del patrón bipartito que
permiten devolver las magnitudes de la matriz transpuesta al patrón
original mediante reescalas diagonales racionales. Hay cuatro. Si
z*=(U,V,W,Z), sus representantes, antes de reducir separadamente cada
pareja coprima, pueden tomarse como

    (U,V,Z,W), (V,2U,2W,Z), (W,Z,2U,V), (Z,2W,V,U).

Cada bloque admite una reescala racional común, pero exigir gcd(A,C)=1
y gcd(D,Q)=1 determina de manera única su representante entero positivo.
Por eso basta reducir cada una de las dos parejas por su gcd y tomar
valores absolutos. La paridad de y implica que U,W,Z son impares y V es
par. Por tanto los tipos1,2 y4 tienen, después de esa reducción, al menos
una coordenada par y no pueden ser núcleos binarios. El tercer tipo sólo
puede ser todo impar cuando v_2(V)=1. Esto elimina tres de los cuatro
tipos uniformemente, pero no resuelve el tipo restante.

Se verificaron las16 orientaciones del núcleo conocido
por las4 transformaciones: ninguno de los64 candidatos cumple la jaula,
y ninguno satisface simultáneamente las cuatro puertas.

Esto descarta ese intento en el testigo conocido; no prueba que toda
transformación posible ni todo núcleo desconocido se comporte igual.
La forma de Smith acotada tampoco implica por sí sola altura acotada.

## 5. Cono de exponentes: hecho geométrico y lectura limitada

Para una sucesión hipotética, escribamos t_i=log(m_i)/log(A). A nivel de
exponentes límite, 0≤t_i≤1/2 y toda terna debe satisfacer Σt_i≥1.
Poniendo u_i=2t_i y v_i=1−u_i, el politopo correspondiente es

    v_i≥0,   Σ_{i≠j}v_i≤1 para j=1,2,3,4.

Sus vértices son0, los cuatro vectores coordenados y(1/3,1/3,1/3,1/3).
Es el símplex estándar de volumen1/24 más una pirámide de volumen1/72,
por lo que su volumen es1/18. En un MODELO AUXILIAR que distribuya los
u_i independientemente de manera uniforme, ésta sería la fracción del
cubo permitida por las nuevas restricciones de exponentes.

El volumen positivo muestra que estas restricciones no vacían por sí
solas la región asintótica de factores. No se afirma que los exponentes
reales sean independientes o uniformes ni que1/18 sea una constante del
conteo de núcleos. No se convierte este cálculo en una asintótica.

## Evidencia y frontera

`verify_coupled.py` reconstruye las escisiones y verifica la forma de Smith
en las16 orientaciones del testigo y en todas las287 cuádruplas positivas
impares coprimas de coordenadas≤61 que satisfacen las cuatro puertas. El
dominio pequeño no impone la jaula y sólo controla el teorema de Smith.
Las cuatro ternas y las cotas geométricas se controlan en el testigo.
Se comprueban simbólicamente las fórmulas de los menores y de Schur, y se
registran los64 candidatos del ensayo dual sin presentarlos como núcleos.

El resultado uniforme es la saturación δ≤5, la independencia de todas
las ternas y las cotas simultáneas de crecimiento. No cierra la obligación
global; sí le añade restricciones enteras que involucran las cuatro
escisiones a la vez.
