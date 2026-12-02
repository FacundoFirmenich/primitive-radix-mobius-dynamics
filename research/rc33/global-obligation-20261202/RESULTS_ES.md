# Obligación global: finitud en curvas, rigidez crítica y escisiones simultáneas

Fecha: 2 de diciembre de 2026. Registro de pruebas y certificados; no es un
manuscrito ni una declaración de prioridad bibliográfica.

## Resultado principal y frontera vigente

**Toda curva algebraica proyectiva fija contiene sólo finitos candidatos
primitivos del contrato normal, para factor 2 o factor 3, de cualquier
altura.** La curva puede tener cualquier grado y género. El resultado
extiende la finitud anterior sobre rectas y comprende familias racionales,
polinómicas, de Pell y elípticas, también después de reducir el contenido
de sus coordenadas.

La prueba usa las cuatro divisibilidades con el mismo peso. No necesita
fijar un perfil, acotar sus factores ni ejecutar otro censo. Trabaja sobre
un conjunto de candidatos más amplio que el de núcleos realizables, porque
no impone las condiciones adicionales de E y del CRT.

**La finitud y la unicidad globales siguen abiertas.** La consecuencia
exacta es que una hipotética infinitud de núcleos debe tener clausura de
Zariski de dimensión al menos dos. No se puede reemplazar una curva fija
por la unión de todas las curvas: las constantes de alturas dependen de
la curva.

La tentativa de obtener dos invariantes polinomiales acotados que
redujeran el problema global a curvas también quedó resuelta, con una
obstrucción general: para todos los multíndices, el espacio crítico de
auxiliares de las cuatro puertas tiene dimensión uno y su único
generador es el monomio tautológico de coordenadas. Todos los cocientes
de esa clase son constantes. No se infiere que toda estrategia global
de alturas sea imposible.

La matriz de las cuatro escisiones aporta otro resultado uniforme:
su forma de Smith es diag(1,1,delta,0), con delta divisor de 3 o de 5.
La adjugada satisface leyes complementarias de coprimalidad y obliga al
crecimiento de productos de tres factores menores. Estas restricciones
son necesarias, pero todavía admiten factores simultáneamente grandes.

## 1. Contrato homogéneo conservado

Fijar un entero r>=2. Sean A,C,D,Q enteros positivos con

    gcd(A,D)=gcd(A,Q)=gcd(C,D)=gcd(C,Q)=1,

    A | D²−r²Q²,  C | D²−Q²,
    D | C²−r²A²,  Q | C²−A²,

y una constante eta>0 independiente del punto tal que

    eta H <= A,C,D,Q <= H,    H=max(A,C,D,Q).

Los contratos normales de factores 2 y 3 satisfacen estas condiciones
con eta=1/4. En binario, la puerta A|E²−Q² se expresa de esta forma al
usar D=2E−jA y la imparidad de A. La formulación anterior sólo contiene
condiciones necesarias para realizabilidad. No sustituye el CRT completo.

Restar las dos primeras puertas y usar la coprimalidad cruzada da
gcd(A,C)|r²−1; las dos últimas dan gcd(D,Q)|r²−1. Por tanto todas las
coprimalidades por parejas están acotadas por G=r²−1. La cuádrupla es
primitiva y define un único representante positivo de su punto proyectivo.

## 2. Prueba de finitud sobre cualquier curva fija

La prueba completa y su revisión independiente están en
[CURVE_FINITENESS_ES.md](polynomial/CURVE_FINITENESS_ES.md) y
[CROSS_REVIEW_CURVE_ES.md](quadratic/CROSS_REVIEW_CURVE_ES.md).

### 2.1. Las puertas controlan alturas, no sólo tamaños reales

La altura logarítmica de x=[A:C:D:Q] es h(x)=log H. Para cada pareja,

    h([x_i:x_j])=log(max(x_i,x_j)/gcd(x_i,x_j)),

de modo que

    log eta−log G <= h([x_i:x_j])−h(x) <=0.                 (1)

Introducir los cuatro cocientes enteros

    q_A=(D²−r²Q²)/A, q_C=(D²−Q²)/C,
    q_D=(C²−r²A²)/D, q_Q=(C²−A²)/Q,

y la aplicación racional homogénea

    Psi=[A:C:D:Q:q_A:q_C:q_D:q_Q].

La lista ampliada sigue siendo primitiva porque contiene la cuádrupla
original. Además |q_i|<=(1+r²)H/eta. Así

    0 <= h(Psi(x))−h(x) <= log(max(1,(1+r²)/eta)).          (2)

La primitividad de ambas listas es esencial: un control de sus tamaños
reales sin controlar el contenido no justificaría (2).

### 2.2. Los divisores efectivos sobre una curva producen finitud

Sea Z la normalización suave de una curva proyectiva fija Gamma, y
L la restricción de O(1), de grado d>0. Los cuatro divisores de ceros
D_A,D_C,D_D,D_Q de sus coordenadas tienen grado d. Se retira al comienzo
el número finito de puntos singulares y las componentes sin candidatos
positivos.

Si dos divisores tienen parte común H_ij>0, la proyección a esa pareja
de coordenadas define, después de quitarla, un morfismo a P1 cuya clase
es L−H_ij. La aditividad y functorialidad de alturas, junto con (1), dan

    h_Hij(x)=O(1)

sobre los candidatos. Como H_ij es efectivo no nulo, tiene grado positivo
y es amplio sobre Z. La propiedad de Northcott da finitud.

Si no hay ceros comunes, considerar el divisor Delta>=0 de polos
necesarios para regularizar simultáneamente los cuatro q_i como
secciones meromorfas de L. Las ocho secciones generan L(Delta) sin
puntos base: fuera de Delta alguna coordenada es no nula; en Delta
algún cociente alcanza el máximo orden de polo. Por (2),

    h_Delta(x)=O(1).

Si Delta>0, el mismo argumento de grado positivo y Northcott vuelve a
dar finitud. Las constantes O(1) dependen de Gamma y sus aplicaciones,
no del candidato dentro de esa curva.

Las dependencias estándar son la máquina de alturas y Northcott, en la
formulación de Silverman [R1], y la equivalencia entre amplitud y grado
positivo sobre una curva propia [R2]. La aplicación al contrato y las
comparaciones (1)-(2) son los pasos de esta investigación.

### 2.3. La única alternativa queda excluida por reciprocidad

Una infinitud sobre Gamma requeriría simultáneamente que los cuatro
divisores D_i fueran disjuntos y que Delta=0. Definir

    f=C/A,    g=D/Q.

Entonces div(f)=D_C−D_A y div(g)=D_D−D_Q tienen soportes disjuntos.
La regularidad de los cuatro cocientes obliga a

| Divisor | Valor forzado |
|---|---|
| D_A | g=±r |
| D_C | g=±1 |
| D_D | f=±r |
| D_Q | f=±1 |

Contando las multiplicidades de todos los ceros,

    g(div f)=epsilon_1 r^(−d),
    f(div g)=epsilon_2 r^d,    epsilon_i∈{−1,1}.

La reciprocidad de Weil [R3-R4] iguala ambos productos. Por tanto
r^(2d)=±1, imposible para r>=2 y d>0. Esto cierra todos los casos y
demuestra la finitud sobre Gamma, para cualquier grado y género.

### Consecuencia global exacta

Una unión finita de curvas contiene sólo finitos candidatos. Si el
conjunto global fuera infinito, su clausura de Zariski tendría dimensión
al menos dos. Para obtener finitud global por esta vía falta demostrar
que el conjunto queda contenido en una unión finita de curvas, u obtener
otra cota global independiente. Incluso una prueba abstracta de finitud
no identificaría por sí sola el único núcleo: todavía sería necesario
determinar exhaustivamente los puntos finitos restantes.

## 3. Obstrucción elemental a todas las familias polinómicas de igual grado

Hay una prueba independiente del caso funcional, sin teoría de alturas.
Sean A,C,D,Q polinomios cruzadamente coprimos, todos de grado n>0,
con las cuatro divisibilidades polinómicas. Poner

    X=Res(A,D)², Y=Res(A,Q)²,
    Z=Res(C,D)², W=Res(C,Q)², k=r^(2n).

Evaluar cada puerta en las raíces del divisor, con multiplicidades y
coeficientes líderes, da

    X=kY,  Z=W,  Z=kX,  W=Y.

Los cuatro resultantes son no nulos por las coprimalidades. Eliminar
X,Z,W obliga a r^(4n)=1, contradicción. La prueba conserva los factores
líderes y no presupone raíces simples.

La jaula impone el mismo grado en cualquier familia polinómica con
infinitas evaluaciones enteras admisibles de altura ilimitada. La
primitividad y la división euclidiana trasladan las coprimalidades y las
puertas a Q[T]. Así no existe tal familia de ningún grado positivo.
La prueba sobre curvas anterior es más fuerte: cubre parámetros
racionales y primitivización variable.

Fuente: [RESULTANT_OBSTRUCTION_ES.md](quadratic/RESULTANT_OBSTRUCTION_ES.md).
Las familias de control con r=1 o grados desiguales comprueban que esas
hipótesis no se pueden borrar; no son nuevos núcleos.

## 4. Intento global de invariantes acotados: obstrucción en todos los grados

En Q[A,C,D,Q], definir

    I_A=(A,D²−r²Q²), I_C=(C,D²−Q²),
    I_D=(D,C²−r²A²), I_Q=(Q,C²−A²).

Para m=(m_A,m_C,m_D,m_Q)>=0, sea S=sum m_i y
M_m=A^m_A C^m_C D^m_D Q^m_Q. El resultado universal es

    (I_A^m_A ∩ I_C^m_C ∩ I_D^m_D ∩ I_Q^m_Q)_S = Q·M_m,  (3)

y las componentes de grado inferior a S son cero. El subíndice indica
grado homogéneo. Se trata de potencias ordinarias de los ideales
indicados y de cualquier multíndice, sin límite de tamaño.

Para un F del espacio izquierdo, las puertas certifican divisibilidad
por cada x_i^m_i tras limpiar un denominador fijo. En binario, la
coprimalidad permite multiplicarlas. La jaula y deg F=S acotan también
el valor real de F/M_m. Esto habría podido producir invariantes con
valores en un conjunto finito y, con suficientes invariantes
independientes, reducir el problema a curvas. Pero (3) demuestra que
todos estos cocientes son constantes como funciones racionales.

La prueba usa la bigraduación (A,C)|(D,Q), el criterio exacto de
coeficientes para pertenecer a (X,f)^m y los colones

    (I_i^m:x_i)=I_i^(m−1),
    (I_j^m:x_i)=I_j^m si j!=i.

Fuera de un único caso central, el grado fuerza una coordenada como
factor y permite inducción. El caso central tiene multiplicidades
(a,a,b,b) y bidegrado (2b,2a). Comparar las cuatro esquinas de las
restricciones a coordenadas nulas fuerza

    [r^(2(a+b))−1]c_A=0.

Todas las restricciones se anulan, ACDQ divide F y la inducción termina.
Los casos con multiplicidades cero se tratan explícitamente.

La prueba íntegra está en
[CONIC_IDEAL_RIGIDITY_ES.md](quadratic/conic_powers/CONIC_IDEAL_RIGIDITY_ES.md),
con [revisión independiente](polynomial/CROSS_REVIEW_IDEALS_ES.md).
El caso uniforme da dimensión uno en grado 4n para todo n, no sólo en
los dos grados usados como controles simbólicos.

Este resultado descarta la clase especificada de auxiliares críticos.
No afirma que todo invariante racional posible pertenezca a ella, ni
excluye otros argumentos globales de alturas o descenso.

### Aplicación directa del teorema de Subespacios: hipótesis pendiente

También se auditó una ruta distinta de esos auxiliares. Las escisiones
binarias dan aproximaciones p-ádicas fuertes: reuniendo todos los primos
del núcleo, el producto normalizado de cuatro formas independientes en
cada lugar es O(H^(-8)). Sin embargo, ese conjunto de lugares depende
del núcleo. La formulación consultada del teorema de Subespacios fija
un conjunto finito de lugares y los datos locales [R5].

Para un conjunto fijo S, sea P_S la parte de ACDQ soportada en los
primos de S. Una condición suficiente para esa primera aplicación sería
P_S>=H^(2+epsilon), con epsilon>0 fijo. No se ha demostrado tal
concentración. Aun obtenida la primera aplicación, los subespacios
excepcionales en P3 pueden ser planos; faltaría justificar otra
reducción de dimensión. La nota
[SUBSPACE_APPLICABILITY_ES.md](subspace_audit/SUBSPACE_APPLICABILITY_ES.md)
contiene el cálculo exacto y distingue esta laguna de una imposibilidad
general de usar refinamientos del teorema.

## 5. Matriz completa de escisiones y saturación uniforme

En el contrato binario impar coprimo, para signos epsilon,eta,theta,zeta
independientes, tomar los factores canónicos

    b=A/gcd(A,D−2epsilon Q), d=C/gcd(C,D−eta Q),
    e=D/gcd(D,2A−theta C), f=Q/gcd(Q,C−zeta A),

y los cofactores enteros

    a=b(2epsilon Q−D)/A, c=d(D−eta Q)/C,
    v=e(2A−theta C)/D, q=f(C−zeta A)/Q.

La matriz que conserva simultáneamente las cuatro escisiones es

    R=[[a,0,b,−2epsilon b],
       [0,−c,d,−eta d],
       [2e,−theta e,−v,0],
       [−zeta f,f,0,−q]],       Rx=0.

Se demuestra

    SNF(R)=diag(1,1,delta,0),
    delta | |4epsilon theta−eta zeta| ∈{3,5}.              (4)

Dos menores de orden dos, ±2be y ±df, son coprimos. Menores de orden
tres muestran gcd(delta,2bdef)=1. Normalizar las cuatro filas módulo
delta permite usar un bloque pivote de determinante ±2. Su complemento
de Schur anulado elimina los cofactores sin invertirlos y produce (4).

Existe un vector primitivo entero y del núcleo izquierdo con

    adj(R)=delta x y^T.

Además de su paridad (impar,par,impar,impar) y las coprimalidades
cruzadas, hay una ley complementaria. Poner

    Lambda_minus=|4epsilon theta−eta zeta|,
    Lambda_plus =|4epsilon theta+eta zeta|.

Su producto es 15. Para b_i=(b,d,e,f),

    gcd(b_i,y_j)=1 si i!=j,
    gcd(b_i,y_i)=gcd(b_i,Lambda_plus).

Por tanto los soportes primos comunes entre factores y núcleo izquierdo
están controlados por el miembro complementario a aquel que controla
delta. No se trata únicamente de símbolos de Jacobi agregados.

### Crecimiento simultáneo de los factores menores

Las cuatro ternas de filas son independientes en la jaula binaria.
Los menores principales no se anulan: su anulación obligaría a una
divisibilidad incompatible con los intervalos abiertos, o a D+Q=3C,
imposible por paridad. Así todos los y_i son no nulos. Acotar los menores
de la columna A da, para cualquiera de las dieciséis orientaciones,

    delta A <(11/2)def,  delta A <(11/2)bef,
    delta A <7bdf,       delta A <11bde.

En particular,

    bdef >(4 delta^4 A^4/9317)^(1/3).

Escoger el factor menor de cada escisión y ordenarlos como
m_1<=m_2<=m_3<=m_4 permite concluir

    m_1m_2m_3>A/11,
    m_3,m_4>(A/11)^(1/3).

No hay cota superior: el régimen equilibrado de exponentes cercanos a
1/3 sigue siendo compatible con estas desigualdades. La prueba está en
[SIMULTANEOUS_SMITH_AND_GROWTH_ES.md](coupled/SIMULTANEOUS_SMITH_AND_GROWTH_ES.md).

Su [revisión independiente](polynomial/CROSS_REVIEW_COUPLED_ES.md)
comprueba también las igualdades de gcd con sus multiplicidades primas
completas y fija el hash de la fuente revisada.

### El dual ensayado no es un descenso

El vector z*=(b y_A,d y_C,e y_D,f y_Q) tiene una expresión proyectiva
explícita. Se clasificaron cuatro reordenamientos con reescalas del
patrón transpuesto y se probaron en las dieciséis orientaciones del
testigo auténtico: 64 candidatos, ninguno con la jaula original y
ninguno con las cuatro puertas simultáneas.

En la orientación de factores menores del testigo,

    (b,d,e,f)=(361,277,337,63), delta=1,
    y=(-5,8,1,17), z*=(-1805,2216,337,1071).

El dual es pequeño, pero no es un nuevo núcleo. El experimento excluye
esta construcción como transformación automáticamente cerrada sobre
los núcleos; no clasifica todos los automorfismos birracionales.

## 6. Verificación, evidencia y límites

| Ruta | Dominio exacto de controles | Alcance del resultado universal |
|---|---|---|
| Curvas | Dos testigos auténticos y dos familias simbólicas de frontera | Prueba de alturas y reciprocidad, revisada independientemente |
| Resultantes | Identidades simbólicas, coeficientes líderes, raíces múltiples y dos controles de hipótesis | Prueba para todo grado positivo |
| Ideales | Menores simbólicos en grados 4 y 8 para todo r>=2; trece multíndices críticos, doce grados inferiores; r=1 de control | Inducción para todos los multíndices, revisada independientemente |
| Escisiones | 287 cuádruplas pequeñas de cuatro puertas, 4.592 matrices orientadas; dieciséis orientaciones auténticas; 64 duales | Prueba universal de Smith, soportes y crecimiento; los controles no sustituyen esa prueba |

El dominio pequeño de matrices no impone la jaula: verifica las
identidades de Smith y coprimalidad. Las cotas geométricas tienen su
demostración y se controlan en el testigo auténtico. No se presenta ese
dominio como un nuevo censo de núcleos realizables.

`verify.py` comprueba la integridad de todas las entradas congeladas,
repite únicamente esos controles y compara los cuatro resultados con
los registros de las rutas. No reejecuta censos anteriores de bases,
factores o alturas. Los manifiestos v2 registran comandos, versiones,
tiempos reales, dominios y hashes antes y después.

La auditoría es exacta y reproducible, con revisión matemática cruzada.
No se declara una nueva formalización Lean ni una ejecución de CI remoto.

## 7. Mínimos y procedencia

La obligación de este paquete es estructural. **No se encontró otro
núcleo ni se aumentó una frontera numérica mediante estas ejecuciones.**
El certificado canónico de B=283, leído con su recibo y no reejecutado,
actualiza la cota importada a MIN1>=284. Su único superviviente cerrado
es 2/3, fijo para ambas letras. La cota importada de MIN5 permanece

    208659198286 <= MIN5 <= 88011536665779.

Las fuentes, commits y hashes constan en
[SOURCE_PROVENANCE.json](SOURCE_PROVENANCE.json). La clasificación
aritmética 37/2/1 y los contratos ajenos a las cámaras normales no se
declaran cerrados por el teorema sobre curvas.

El estado abierto queda identificado sin una dependencia artificial de
MIN1 o MIN5 respecto de unicidad binaria: falta una obstrucción global
que controle puntos dispersos sobre superficies o P3, una cota efectiva
de altura, o un descenso que preserve íntegramente el contrato.

## Referencias primarias de las dependencias estándar

- **[R1]** J. H. Silverman, *Canonical Heights on Abelian Varieties*,
  Arizona Winter School 2024, Lecture 1, primera diapositiva: máquina
  de alturas, functorialidad, aditividad y Northcott.
  https://swc-math.github.io/aws/2024/2024SilvermanLecture1Slides.pdf
- **[R2]** The Stacks Project, lema 33.44.14, tag 0B5X: amplitud y grado
  positivo sobre curvas propias.
  https://stacks.math.columbia.edu/tag/0B5X
- **[R3]** R. Elman, N. Karpenko y A. Merkurjev, *Algebraic and Geometric
  Theory of Quadratic Forms*, versión de autores de 6-II-2007, teorema
  48.8, p. 212 impresa: reciprocidad de Weil.
  https://www.math.ucla.edu/~rse/old_book/Kniga.pdf
- **[R4]** I. Horozov, con apéndice de M. Kerr, *Reciprocity Laws on
  Algebraic Surfaces via Iterated Integrals*, teorema 0.1: formulación
  de reciprocidad de Weil con soportes disjuntos.
  https://www.math.wustl.edu/~matkerr/Reciprocity.pdf
- **[R5]** J.-H. Evertse y H. P. Schlickewei, *The Absolute Subspace
  Theorem and linear equations with unknowns from a multiplicative
  group*, sección 2, formulación (2.11) y discusión de los datos locales.
  https://pub.math.leidenuniv.nl/~evertsejh/98-absolute.pdf

Los resultados estándar se citan como dependencias. No se reclama
prioridad bibliográfica absoluta para los teoremas del contrato sin
una revisión específica adicional.
