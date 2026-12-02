# RC3.3 — Geometría de incidencia, obstrucción polinómica y atlas dual D,Q

## Contrato y procedencia

Se mantienen los enteros positivos impares A,C,D,Q,E, con A,C,D,Q
coprimos dos a dos, gcd(A,E)=1, y

    A<C<Q<2A, 2A<D<2C, A<E<2A,
    D=2E-jA, j∈{−1,1}, E≠Q.

Las cuatro puertas, equivalentes bajo estas hipótesis, se escriben

    A | D²−4Q², C | D²−Q²,
    D | C²−4A², Q | C²−A².

El CRT completo de realizabilidad se verifica al final. No se identifica
un candidato que pasa cuatro puertas con un núcleo realizable.

Fuente del atlas anterior: commit público
4a69467b59f0ced21097d84400a8b12b9feeaca2,
`research/rc33/executed-offensive-20261202/binary/BILINEAR_CRT_REDUCTION.md`
y `FOUR_CHARTS.md`. El coordinador fijó como continuación canónica más reciente
6d94f2150110329d4bd7aed7be34d8bc236fa7fe; no se atribuye aquí ningún avance
en el prefijo de bases ni en los mínimos.

Los resultados de este documento son nuevos argumentos elementales. No se
invoca una clasificación externa de superficies. Las comprobaciones exactas
acompañan las pruebas y no sustituyen sus cuantificadores.

## 1. Qué variedad existe antes de imponer integralidad

Las ocho ecuaciones de escisión son

    E−Q=2u_A A_−, E+Q=2v_A A_+,
    D−Q=2u_C C_−, D+Q=2v_C C_+,
    2A−C=u_D D_−, 2A+C=v_D D_+,
    C−A=2u_Q Q_−, C+A=2v_Q Q_+,

junto con

    A=A_−A_+, C=C_−C_+, D=D_−D_+, Q=Q_−Q_+,
    D=2E−jA.

Para cada valor fijo de j∈{−1,1}, sobre Q y en el abierto donde A,C,D,Q
y sus factores son no nulos, esta variedad de incidencia es racional de
dimensión 8. La afirmación tiene una parametrización explícita: elegir libremente

    A,C,D,Q,a,c,d,q ≠0,

poner E=(D+jA)/2, A_−=a, C_−=c, D_−=d, Q_−=q, y

    A_+=A/a, C_+=C/c, D_+=D/d, Q_+=Q/q.

Los ocho cofactores quedan determinados racionalmente por las ocho
ecuaciones lineales anteriores. A la inversa, esas ocho coordenadas libres
se recuperan proyectando cualquier punto del abierto de incidencia. Se
tiene, por tanto, un isomorfismo con un abierto del toro de dimensión 8.
Si j se conserva como variable sujeta a j²=1, el sistema tiene dos
componentes racionales, una por cada valor de j, ambas de dimensión 8.

La geometría real del contrato añade desigualdades. La primitividad y la
integralidad simultánea añaden condiciones aritméticas. No convierten por
sí solas esta variedad racional de dimensión 8 en una superficie K3.
Una clasificación de alguna superficie concreta requeriría fijar parámetros
y definir la fibra y su compactificación. Este documento no clasifica todas
esas posibles fibras.

Hay otra observación explícita: si sólo se fijan los cocientes k,m de

    4A²−C²=kD, C²−A²=mQ,

con k,m no nulos, las fórmulas D=(4A²−C²)/k y Q=(C²−A²)/m
parametrizan racionalmente la superficie por A,C. Las otras puertas siguen
siendo obligaciones de divisibilidad; fijar también sus cocientes cambia
la fibra y no autoriza trasladar la clasificación de una fibra a otra.

## 2. Un lema de menores que incorpora las cuatro puertas

Sean x=(A,C,D,Q), M una matriz entera 2×4 de rango 2 y P=ker_Q M.
Supóngase que P contiene una tupla positiva con coordenadas coprimas dos
a dos. En particular, ninguna función coordenada se anula idénticamente
en P.

Escribir m_ij para los menores 2×2 de M y formar la matriz antisimétrica
p de menores complementarios:

    p_01=m_23, p_02=−m_13, p_03=m_12,
    p_12=m_03, p_13=−m_02, p_23=m_01.

Son coordenadas de Plücker de P, sin necesidad de escoger una base
primitiva del retículo. Para x∈P satisfacen

    p_ik x_l − p_il x_k + p_kl x_i = 0.

Si L es una forma lineal entera, escribir p_iL=Σ_l L_l p_il. Módulo x_i,

    p_ik L(x) ≡ p_iL x_k.

Si x_i divide L_−(x)L_+(x), al multiplicar ambas congruencias y usar
gcd(x_i,x_k)=1 se obtiene

    x_i | p_iL_− p_iL_+.

No se invierte p_ik; el argumento sigue siendo válido si ese menor es cero.
Aplicado a las cuatro puertas produce

    A | κ_A = p_AD² − 4p_AQ²,
    C | κ_C = p_CD² − p_CQ²,
    D | κ_D = p_DC² − 4p_DA²,
    Q | κ_Q = p_QC² − p_QA².

### Lema de no degeneración

No pueden anularse simultáneamente los cuatro κ en un plano de rango 2
que tenga sus cuatro funciones coordenadas no nulas.

Demostración. Interpretar A,C,D,Q como formas lineales en una base de P.
Si A y Q son dependientes, κ_A=0 fuerza que D sea proporcional a A;
κ_Q=0 fuerza que C sea proporcional a Q. Las cuatro coordenadas tendrían
span de dimensión 1, contrario a dim P=2.

Si A,Q son independientes, la anulación de las cuatro diferencias de
cuadrados proporciona signos α,β,γ,δ∈{−1,1} y escalares s,t,u,v tales que

    D−2αQ=sA, D−βQ=tC,
    C−2γA=uD, C−δA=vQ.

Comparando coeficientes en la base A,Q,

    s=tδ, 2α−β=tv,
    δ−2γ=us, v=2αu.

Entonces, sin dividir por ningún cofactor,

    2α(δ−2γ)=2αus=sv=tδv=δ(2α−β),

de donde βδ=4αγ. El miembro izquierdo es ±1 y el derecho ±4: imposible.

El mismo argumento sirve para el rectángulo ponderado con 2 sustituido
por cualquier r racional con r²≠1, obteniendo βδ=r²αγ al multiplicar
por rα; no se divide por r, de modo que también cubre r=0. No se afirma
aquí un resultado aritmético para r=1.

### Corolario: finitud en toda recta proyectiva fija

Todo plano vectorial racional fijo de dimensión 2 contiene sólo finitos
núcleos primitivos del contrato. Si alguna coordenada se anula en el plano,
no contiene ninguno. En caso contrario, al menos un κ_i es no nulo, y

    A ≤ max_i |κ_i|.

La jaula acota entonces también C,Q,D,E. Equivalentemente, toda recta
racional fija del espacio proyectivo de coordenadas [A:C:D:Q] contiene
sólo finitas clases de núcleos del contrato. Para mejorar la cota se pueden
dividir todos los p_ij por su máximo común divisor: las identidades y las
divisibilidades continúan siendo enteras. Esta finitud en cada recta no
acota el conjunto de rectas racionales posibles.

### Extensión a las cámaras normales de factor 3

El argumento de divisibilidad por κ sólo necesita, para cada coordenada
x_i, alguna otra coordenada x_k con gcd(x_i,x_k)=1. No requiere que todas
las parejas sean coprimas. Sea r un entero fijo y considérese

    A | D²−r²Q², C | D²−Q²,
    D | C²−r²A², Q | C²−A².

Los cuatro resultantes son ahora

    κ_A^(r)=p_AD²−r²p_AQ², κ_C^(r)=p_CD²−p_CQ²,
    κ_D^(r)=p_DC²−r²p_DA², κ_Q^(r)=p_QC²−p_QA².

Si r²≠1, la no degeneración ya demostrada obliga a que alguno sea no
nulo. Por tanto, en toda jaula que mantenga cada coordenada entre múltiplos
positivos fijos de A, la finitud en cada recta proyectiva fija persiste.
La comparabilidad es bilateral: una cota superior por sí sola no basta
para deducir una cota de A desde una coordenada acotada. Las jaulas
normales r=2 y r=3 satisfacen A≤cada coordenada y cada coordenada<4A.

En particular, las cámaras normales de factor 3 satisfacen

    gcd(A,D)=gcd(A,Q)=gcd(C,D)=gcd(C,Q)=1.

Se puede elegir como compañero coprimo D para A y C, y A para D y Q.
Los posibles factores comunes de A,C o D,Q no afectan al argumento.
Así, el corolario de finitud en toda recta proyectiva racional fija cubre
tanto las cámaras normales r=2 como las normales r=3.

El control ternario auténtico es

    M=[[16,0,7,−21],[0,−3,4,−4]],
    (A,C,D,Q)=(406,712,1265,731).

Se tiene Mx=0 y, con los menores complementarios de esta M,

    (κ_A^(3),κ_C^(3),κ_D^(3),κ_Q^(3))
       =(0,0,−31625,3655)=(0,0,−25D,5Q).

Esta extensión no traslada a r=3 la constante 5120, las filas de
cofactores binarias, sus rangos ni el enumerador D,Q de este documento.
Esas afirmaciones posteriores conservan estrictamente su contrato r=2.

## 3. Cualquier pareja de factores da una enumeración finita

Para cada coordenada elegir una orientación de su escisión. Los cuatro
tipos posibles de fila entera son

    A: (s,0,b,−2εb),         s=jb−4u,
    C: (0,−2w,d,−ηd),
    D: (2e,−θe,−v,0),
    Q: (−ζf,f,0,−2t).

Aquí b,d,e,f son los factores elegidos, y los cofactores satisfacen

    b(D−2εQ)=−sA,
    d(D−ηQ)=2wC,
    e(2A−θC)=vD,
    f(C−ζA)=2tQ.

Todos los signos pertenecen a {−1,1}. Las filas de dos coordenadas
distintas son independientes; los cofactores pertinentes son no nulos
y los patrones de soportes impiden proporcionalidad.

La jaula arquimediana da cotas de los cofactores a factores fijados:

    |s|<8b, 0<2w<4d, 0<v<2e, 0<2t<2f.

Las restricciones más precisas se conservan cuando se implementa una
pareja concreta. Fijados dos factores, sólo quedan finitos cofactores,
signos y j; por tanto quedan finitas matrices M. Para cada M, los κ
correspondientes a las dos filas elegidas son cero. El lema anterior
asegura que al menos uno de los otros dos κ es no nulo, y su coordenada
debe ser un divisor positivo de ese entero fijo. Como todas las demás
coordenadas están entre A y 4A, hay sólo finitas tuplas enteras posibles.

Esto demuestra una finitud uniforme a cualquier pareja de factores
fijada, no sólo a una pareja de A y C. Permite seis atlas por pares de
coordenadas, cada uno con sus cuatro orientaciones.

### Una cota universal explícita

Si x,y son los dos factores elegidos, expandir los seis menores da
|p_ij|<32xy. Para comprobar la constante basta observar los máximos por
tipo de pareja:

| Filas elegidas | Cota suficiente para todos los menores / (xy) |
|---|---:|
| A,C | 32 |
| A,D o A,Q | 18 |
| C,D o C,Q | 9 |
| D,Q | 4 |

Por tanto |κ_i|<5(32xy)²=5120x²y². Para algún i ese entero es no
nulo, y A≤x_i≤|κ_i|. Se obtiene

    A < 5120 x² y²

para cualquier pareja de factores elegidos de dos coordenadas distintas.
Esta constante es deliberadamente uniforme; los atlas concretos admiten
cotas mucho mejores, como la cota cúbica ya probada para A_+,C_+.

Si m_A,m_C,m_D,m_Q son los menores de cada escisión, todo par satisface
m_i m_j>sqrt(A/5120). En particular, salvo posiblemente el menor de los
cuatro, los otros tres exceden (A/5120)^(1/4). No es una cota superior
de los factores y no demuestra unicidad.

## 4. Obstrucción a familias polinómicas simples

### Teorema

Sean A,C,D,Q∈Q[T] polinomios coprimos dos a dos, todos de un mismo
grado positivo, que satisfacen las cuatro divisibilidades polinómicas del
contrato. A lo sumo una de las cuatro puertas puede dividir íntegramente
una sola de sus dos formas lineales.

Por ejemplo, la puerta A es de una sola rama cuando
A | D−2Q o A | D+2Q. Si no lo es, A se escinde en dos factores
polinómicos no constantes, uno en cada rama. Los dos factores son coprimos
porque gcd(A,Q)=1. Las otras coordenadas se tratan igual.

Demostración. Si dos puertas fueran de una sola rama, el cociente de
cada forma lineal por su coordenada sería constante, pues los grados son
iguales. Se obtendrían dos filas constantes independientes, y x(T)
estaría en un plano P como en la sección 2. La prueba de divisibilidad
por κ funciona también en Q[T], usando la coprimalidad polinómica.
Algún κ_i no nulo obligaría a que un polinomio de grado positivo dividiera
una constante, imposible.

En consecuencia, **al menos tres de las cuatro coordenadas deben tener
una escisión polinómica no trivial**. En particular, no existe una familia
afín no constante de núcleos primitivos: los polinomios de grado 1 son
irreducibles y cada puerta sería automáticamente de una sola rama.

### Relación con familias enteras parametrizadas

Supóngase que polinomios enteros A(T),C(T),D(T),Q(T),E(T) producen
núcleos del contrato para infinitos enteros T no acotados. La jaula fuerza
que A,C,D,Q tengan el mismo grado. La primitividad fuerza coprimalidad en
Q[T]: un divisor polinómico común no constante daría un divisor entero
común no acotado tras escoger su representante primitivo.

La divisibilidad en infinitas evaluaciones también implica divisibilidad
polinómica. Dividir F por A en Q[T], F=AH+R, y limpiar denominadores con
un entero L. En las evaluaciones admisibles A(T) divide LR(T). Como
deg R<deg A, para |T| suficientemente grande se tiene |LR(T)|<|A(T)|;
por tanto R(T)=0 en infinitos puntos y R=0.

Así, la obstrucción anterior se aplica a esas familias. No excluye curvas
de mayor grado con tres o cuatro escisiones no triviales, parametrizaciones
racionales cuya primitivización no sea polinómica, ni sucesiones esporádicas
de núcleos. Tampoco excluye las familias conocidas de bases que mantienen
fijo el núcleo.

## 5. Atlas dual completo basado en D,Q

Para θ,ζ∈{−1,1}, definir

    e = D/gcd(D,2A−θC),  v = e(2A−θC)/D,
    f = Q/gcd(Q,C−ζA),   t = f(C−ζA)/(2Q).

Los factores e,f son impares, mayores que 1 y coprimos. Se tiene
gcd(e,v)=gcd(f,t)=1, v impar y los rangos exactos exteriores necesarios

    θ=+1: 0<2v<e;       θ=−1: e<v<2e,
    ζ=+1: 0<4t<f;       ζ=−1: f<2t<2f.

Las cotas de θ proceden de 0<2A−C<D/2 y D<2A+C<2D.
Las de ζ proceden de 0<C−A<Q/2 y Q<C+A<2Q.

Los factores no pueden ser 1: cada forma positiva correspondiente queda
estrictamente entre múltiplos consecutivos de D o Q. Se permiten todos
los factores de ambas orientaciones; no se impone que el enumerado sea
el menor. Una caja e,f≤R cubre, en particular, todos los núcleos con los
menores de las escisiones de D y Q ≤R, y puede tener registros duplicados.

### Resultantes

Poner X=fv, Y=et. Al reducir las dos puertas restantes, limpiando
denominadores y usando gcd(A,C)=1, se obtiene

    A | F = X²−Y²,
    C | G = X²−16Y².

Por ejemplo, multiplicar D²−4Q² por v²t² y reducir módulo A deja
−F C²; multiplicar D²−Q² por 4v²t² y reducir módulo C deja
−G A². No se invierten v o t para deducir esas divisibilidades.

F y G no pueden ser cero: fv=et o fv=4et forzaría e|v, contra
gcd(e,v)=1 y e>1, puesto que e es impar.

### CRT de reconstrucción, incluida la paridad

La reconstrucción es

    D=e(2A−θC)/v,
    Q=f(C−ζA)/(2t),
    E=(D+jA)/2.

Todo núcleo satisface

    C≡2θA (mod v),
    C≡(ζ+2t)A (mod 4t),
    C≡−2θA (mod e),
    C≡−ζA (mod f).

Las primeras dos dan D,Q enteros e impares; la tercera y la cuarta
codifican las ramas opuestas de las escisiones. Además gcd(A,M)=1 para
M=lcm(v,4t,e,f): A es coprimo a e,f por primitividad, a v por la
ecuación de D y gcd(A,C)=1, y a t por la ecuación de Q. Como A es
impar, es también unidad módulo 4t. El CRT se resuelve para A=1;
si sus coeficientes son incompatibles, ninguna A genuina lo rescata.
Si es compatible se obtiene una única clase C≡RA (mod M).

No se presupone que los módulos sean coprimos. No se impone un límite
15 al gcd de F,G, ni una paridad artificial a t. Se generan los divisores
impares de F a partir de la factorización combinada de X−Y y X+Y,
conservando correctamente sus factores comunes. Los primos de M pueden
retirarse de esa lista porque A es unidad módulo M.

### Ventana exacta

Poner z=C/A. Las siete desigualdades del contrato son equivalentes a

    z>1,
    (f−2t)z>ζf,
    −fz>−4t−ζf,
    −θez>2v−2e,
    (θe+2v)z>2e,
    −θez>(2−j)v−2e,
    θez>2e−(4−j)v.

Se intersectan como intervalos racionales abiertos. Para cada divisor A
se recorren todos los términos C≡RA (mod M) en la ventana, se exige
C|G, se reconstruye y se comprueba de nuevo el contrato original.
La compatibilidad completa de la base se verifica independientemente
en Python y se comprueban las diez aristas racionales.

### Completitud y ejecución

Toda tupla realizable determina exactamente los parámetros anteriores
para cada elección de θ,ζ. Están dentro de los rangos enumerados;
A aparece entre los divisores de F y C en la progresión y ventana.
Por tanto el enumerador es completo a e,f fijados, sin cota de altura.
El rechazo final sólo usa el contrato original y las escisiones definidas.

El control conocido tiene

    (e,f,v,t,θ,ζ,j)=(337,63,411,41,−1,−1,1),
    F/A=440, G/C=−1465.

Se ejecuta la fibra completa e=337,f=63, no sólo esa celda. La caja 21
se contrasta con un segundo enumerador por todos los pares de divisores
de F y G, sin CRT de C ni ventana ni filtro de unidad módulo M. La caja
151 se eligió como dominio nuevo después de medir esos controles. Los
resultados exactos se conservan por separado y no se suman con cajas
anteriores de A,C como si fueran regiones disjuntas.

## 6. Mutaciones Vieta y reescalas constantes

La sustitución simultánea que mantiene D,Q y reemplaza

    A'=(D²−4Q²)/(kA), C'=(D²−Q²)/(lC)

no se repara genéricamente mediante constantes racionales no nulas k,l.
Módulo D, la conservación de C'²−4A'² exigiría

    k²=256 l².

Módulo Q, la conservación de C'²−A'² exigiría

    k²=l².

Son incompatibles. Tras limpiar denominadores, las excepciones sólo pueden
tener D o Q dividiendo constantes explícitas de k,l. Esto obstruye esa
mutación diagonal concreta, no cualquier automorfismo birracional que
transforme simultáneamente las cuatro coordenadas y sus escisiones.

Más exactamente, escribir k=a/b y l=c/d con a,b,c,d enteros no nulos.
Si A',C' son enteros y ambas puertas se conservan, necesariamente

    D | a²d²−256b²c²,
    Q | a²d²−b²c².

Se obtienen multiplicando las nuevas puertas por a²c²A²C² y usando
C²≡4A² (mod D), C²≡A² (mod Q), sin invertir a,b,c,d. Los dos
enteros de la derecha no pueden ser simultáneamente cero. Por tanto,
para cada reescala fija, todos los núcleos originales que además admitan
esa mutación tienen altura acotada explícitamente. No se afirma una cota
uniforme cuando k,l varían con el núcleo.

## Estado lógico

Probado: racionalidad y dimensión de la incidencia abierta; lema de menores
y no degeneración; finitud a cualquier pareja de factores; obstrucción a
familias afines y a dos puertas polinómicas de una sola rama; completitud
del atlas D,Q; incompatibilidad genérica de la reescala diagonal indicada.

Computacional: exclusivamente los dominios y controles de los registros
adjuntos. Abierto: unicidad global, existencia de una familia polinómica
de mayor grado, un descenso birracional integral entre todas las escisiones,
y los mínimos absolutos de base.
