# Finitud en toda curva algebraica fija por alturas y reciprocidad

## Resultado y contrato

Sea r un entero fijo con r>=2. Consideramos cuádruplas de enteros positivos
x=(A,C,D,Q), con las cuatro coprimalidades cruzadas

    gcd(A,D)=gcd(A,Q)=gcd(C,D)=gcd(C,Q)=1,

las divisibilidades

    A | D²−r²Q², C | D²−Q²,
    D | C²−r²A², Q | C²−A²,

ya usadas en el contrato, y una jaula bilateral fija: para algún eta>0,

    eta H <= A,C,D,Q <= H,   H=max(A,C,D,Q).

El contrato binario y las cámaras normales de factor3 cumplen estas
hipótesis con eta=1/4. No hacen falta aquí la variable E, su paridad ni las
condiciones CRT adicionales: se demuestra finitud para el conjunto más
amplio de candidatos que cumplen las condiciones anteriores.

**Teorema.** Toda curva algebraica proyectiva fija Gamma definida sobre Q
en P³ contiene sólo finitos puntos [A:C:D:Q] del conjunto anterior.
Las coordenadas son primitivas por la coprimalidad cruzada, por lo que un
punto proyectivo positivo determina una única cuádrupla de enteros positivos.
En particular, hay sólo finitos núcleos del contrato completo sobre Gamma.

La curva puede tener cualquier grado y género. No se restringe a rectas,
cónicas, parametrizaciones racionales ni familias polinómicas evaluadas
en enteros. La finitud vale también para una unión finita de curvas fijas.

La prueba combina una aplicación nueva de las cuatro puertas con tres
resultados clásicos: la máquina de alturas de Weil, la propiedad de
Northcott para divisores amplios y la reciprocidad de Weil en curvas.
Las referencias consultadas se identifican al final. No se afirma una
formalización Lean ni una cota numérica global de altura.

## 1. Coprimalidad acotada para las seis parejas

Si g=gcd(A,C), las dos primeras puertas implican

    g | D²−r²Q²,   g | D²−Q²,

luego g | (r²−1)Q². La coprimalidad cruzada da gcd(g,Q)=1; por tanto

    gcd(A,C) | r²−1.

De forma simétrica, las dos últimas puertas dan

    gcd(D,Q) | r²−1.

Así, para todas las parejas i!=j,

    gcd(x_i,x_j) <= G:=r²−1.

Las cuatro parejas cruzadas tienen máximo común divisor1. Esta cota
uniforme conserva las posibles paridades mixtas de factor3; no se exige
una coprimalidad falsa entre A,C o entre D,Q.

## 2. Dos comparaciones aritméticas de alturas

Para coordenadas enteras primitivas, la altura logarítmica usual es

    h([A:C:D:Q])=log H.

### 2.1. Alturas de las proyecciones a parejas

Para toda pareja i,j, poner g_ij=gcd(x_i,x_j). Entonces

    h([x_i:x_j])=log(max(x_i,x_j)/g_ij).

La jaula y la cota anterior producen

    log eta − log G <= h([x_i:x_j]) − h([A:C:D:Q]) <=0.       (2.1)

La diferencia está uniformemente acotada en todos los candidatos.

### 2.2. Altura de la aplicación que agrega los cocientes

Definir las cuatro funciones homogéneas racionales de grado1

    q_A=(D²−r²Q²)/A, q_C=(D²−Q²)/C,
    q_D=(C²−r²A²)/D, q_Q=(C²−A²)/Q,

junto con la aplicación racional

    Psi=[A:C:D:Q:q_A:q_C:q_D:q_Q] : P³ --> P⁷.

En cada candidato, todos los q_i son enteros. La lista ampliada sigue
siendo primitiva porque contiene la cuádrupla original, cuyo contenido
es1. Además,

    |q_i| <= (1+r²)H/eta.

Si K=max(1,(1+r²)/eta), se obtiene

    0 <= h(Psi(x))−h(x) <= log K.                            (2.2)

No se sustituyó una altura por un tamaño arquimediano de una lista con
contenido variable: ambas listas enteras son efectivamente primitivas.
Esta observación es la conexión aritmética que permite usar las alturas.

## 3. Geometría en la normalización de una curva

Basta probar el teorema para una curva geométricamente integral. Una curva
reducible tiene finitas componentes; si alguna componente no está definida
sobre Q, sus puntos racionales están en sus intersecciones finitas con
componentes conjugadas, salvo que sea estable. Los puntos singulares son
finitos y se pueden retirar al comenzar.

Sea nu:Z->Gamma la normalización suave proyectiva. Todo punto racional
no singular de Gamma se levanta a un punto racional de Z. Poner

    L=nu* O_P³(1),    d=deg L>0.

Las cuatro coordenadas inducen secciones no nulas a,c,d_0,q de L, sin
ceros comunes. Usamos d_0 para la sección D, reservando d para el grado.
Si una coordenada se anulara idénticamente en Gamma, la curva no tendría
ningún candidato positivo, caso ya resuelto.

Sean D_A,D_C,D_D,D_Q los divisores efectivos de ceros de esas secciones.
Cada uno tiene grado d, contando puntos geométricos con multiplicidad.
Elegimos como altura de L precisamente h_L(z)=h(nu(z)); es un representante
válido de la clase de alturas de L por functorialidad.

Los O(1) que siguen pueden depender de Gamma, sus aplicaciones, r y eta,
pero nunca del punto z. Esa dependencia impide convertir el argumento en
una cota uniforme sobre todas las curvas.

## 4. Un cero común de dos coordenadas ya da finitud

Para una pareja i,j, sea

    H_ij=min(D_i,D_j),

el divisor común de ceros, tomando el mínimo de las multiplicidades.
Después de retirar ese divisor, las dos secciones no tienen ceros comunes
y definen un morfismo

    phi_ij: Z -> P¹,    phi_ij=[x_i:x_j],
    phi_ij* O_P¹(1) = L(-H_ij).

La igualdad incluye el caso de un morfismo constante: entonces L(-H_ij)
es trivial. La máquina de alturas da

    h(phi_ij(z))=h_L(z)−h_Hij(z)+O(1).

La comparación aritmética (2.1) implica, sobre los candidatos,

    h_Hij(z)=O(1).                                         (4.1)

Si H_ij es no nulo, es efectivo de grado positivo. En una curva, todo
divisor de grado positivo es amplio. Northcott afirma que el conjunto de
puntos racionales con su altura acotada superiormente es finito. Por (4.1),
la curva contiene entonces sólo finitos candidatos y el teorema termina.

En consecuencia, para que pudiera haber infinitos candidatos en Gamma,
sería necesario que

    H_ij=0 para las seis parejas.                          (4.2)

Los cuatro divisores de ceros tendrían soportes disjuntos dos a dos.

## 5. Un polo de un cociente de puerta también da finitud

Cada q_i del apartado2 es una sección meromorfa de L en Z: el numerador
es sección de L² y el denominador, de L. Definir el divisor efectivo Delta de
polos necesarios para regularizar simultáneamente las cuatro secciones:

    Delta(P)=max(0,−ord_P(q_A),−ord_P(q_C),−ord_P(q_D),−ord_P(q_Q)).

El orden de una sección meromorfa se mide en cualquier trivialización local
regular de L; su valor es independiente de la trivialización. Si alguno
de los q_i es idénticamente0, no aporta polos al máximo.

Las ocho secciones que definen Psi son secciones globales de L(Delta), y no
tienen puntos base:

- donde Delta(P)=0, alguna de las cuatro coordenadas originales no se anula;
- donde Delta(P)>0, al menos un cociente alcanza exactamente ese orden de polo,
  por lo que su sección regularizada en L(Delta) no se anula en P.

Por tanto, la restricción resuelta de Psi es un morfismo

    Psi_Z: Z -> P⁷,    Psi_Z* O_P⁷(1)=L(Delta).

La aditividad y functorialidad de alturas producen

    h(Psi_Z(z))=h_L(z)+h_Delta(z)+O(1).

La comparación aritmética (2.2) da

    h_Delta(z)=O(1)                                           (5.1)

sobre los candidatos. Si Delta es no nulo, tiene grado positivo, es amplio y
Northcott vuelve a dar finitud. Por tanto, cualquier hipotética infinitud
exigiría también

    Delta=0.                                                  (5.2)

En ese caso, los cuatro cocientes son secciones regulares de L en toda
la curva. Se han obtenido las cuatro divisibilidades funcionales globales
sin suponer una parametrización polinómica ni inferirlas a partir de un
barrido finito de parámetros.

## 6. El caso restante es imposible por reciprocidad de Weil

Suponer (4.2) y (5.2). Definir dos funciones racionales en Z:

    f=c/a,    g=d_0/q.

Tienen divisores

    div(f)=D_C−D_A,    div(g)=D_D−D_Q,

con soportes disjuntos. Ninguna es constante, ya que cada D_i tiene grado
d>0 y sus soportes no se intersectan.

La regularidad de los cuatro cocientes obliga a los siguientes valores
sobre los ceros correspondientes:

| Lugar | Valor de la otra función |
|---|---|
| D_A | g=+r o −r |
| D_C | g=+1 o −1 |
| D_D | f=+r o −r |
| D_Q | f=+1 o −1 |

Estas afirmaciones valen en todos los puntos geométricos. Las multiplicidades
se conservan al evaluar una función sobre un divisor. Por consiguiente,

    g(div f)=epsilon_1 r^(−d),
    f(div g)=epsilon_2 r^d,    epsilon_1,epsilon_2∈{−1,1}.

La reciprocidad de Weil afirma que ambos productos son iguales cuando los
soportes son disjuntos. De ahí

    r^(2d)=epsilon_1/epsilon_2 ∈{−1,1},

imposible para r>=2 y d>0. El caso sin ceros comunes ni polos queda eliminado.
Junto con los dos casos de Northcott, esto completa la demostración. QED.

## 7. Consecuencias y límite global

1. La finitud antes demostrada sobre cada recta se extiende a **toda curva
   algebraica fija**, con cualquier género y grado.
2. Ninguna curva racional, elíptica, de Pell o de género mayor fija puede
   contener infinitos núcleos primitivos en la jaula. Una parametrización
   que represente repetidamente un único punto proyectivo no es una
   excepción, porque sólo da una cuádrupla positiva primitiva.
3. Se excluyen infinitas evaluaciones admisibles de cualquier familia
   racional o polinómica uniparamétrica fija, incluso después de reducir
   su contenido. El argumento trabaja directamente con los puntos
   proyectivos primitivos y ya controla esa reducción.
4. Si el conjunto total de núcleos fuera infinito, su clausura de Zariski
   tendría dimensión al menos2. En particular, una prueba de no densidad
   que lo colocara dentro de una unión finita de curvas cerraría la finitud.
5. No se ha demostrado tal no densidad ni una cota uniforme de altura.
   La finitud en cada curva no implica finitud en la unión de todas las
   curvas. No se excluyen conjuntos infinitos de puntos dispersos sobre
   una superficie o sobre P³, ni se afirma unicidad global o mínimo exacto.

El argumento no requiere Bombieri–Lang, Faltings, Siegel ni una hipótesis
abc. Northcott y la reciprocidad de Weil se usan en sus formas clásicas.
No se presenta aquí una cota numérica de altura en función del grado y
los coeficientes de una curva general.

## 8. Referencias verificadas y atribución

Los pasos propios son las comparaciones de alturas (2.1)-(2.2), la
aplicación de los dos divisores efectivos H_ij,Delta al contrato y la
contradicción r^(2d)=±1. Los siguientes resultados estándar son dependencias:

- J. H. Silverman, *Canonical Heights on Abelian Varieties*, Arizona Winter
  School2024, Lecture1, primera diapositiva: normalización, functorialidad,
  aditividad y propiedad de Northcott para un divisor amplio.
  https://swc-math.github.io/aws/2024/2024SilvermanLecture1Slides.pdf
- The Stacks Project, sección33.44, lema33.44.14: en una curva propia, una
  línea invertible es amplia exactamente cuando tiene grado positivo.
  https://stacks.math.columbia.edu/tag/0AYQ
- R. Elman, N. Karpenko y A. Merkurjev, *Algebraic and Geometric Theory of
  Quadratic Forms*, versión de autores de6-II-2007, teorema48.8, p.212
  impresa: reciprocidad de Weil, que para K2 implica la igualdad de los
  productos de evaluación en soportes disjuntos.
  https://www.math.ucla.edu/~rse/old_book/Kniga.pdf

No se reclama prioridad bibliográfica para el teorema del contrato sin
una revisión adicional. La demostración se presenta como desarrollo de
esta investigación, sustentado en los resultados estándar indicados.
