# Obstrucción global de resultantes para familias polinómicas

## Resultado

Sean A,C,D,Q en Q[T], todos de un mismo grado n>0. Basta la coprimalidad
cruzada

    gcd(A,D)=gcd(A,Q)=gcd(C,D)=gcd(C,Q)=1.

Sea r racional con r^(4n) distinto de 1. Entonces es imposible satisfacer
simultáneamente las cuatro divisibilidades polinómicas

    A | D²−r²Q², C | D²−Q²,
    D | C²−r²A², Q | C²−A².

En particular, no existe ninguna familia polinómica de igual grado positivo
del contrato binario r=2 ni de las cámaras normales r=3, independientemente
del número de escisiones no triviales y del grado. No se exige que A,C ni
D,Q sean coprimos. No se exige que sus raíces sean simples o racionales.

## Prueba elemental completa

Escribir R(F,G)=Res_T(F,G). Para polinomios F,G,H de grado n, si
F divide G²−c²H², entonces

    R(F,G)² = c^(2n) R(F,H)².                    (1)

En efecto, si F=a∏(T−alpha_i), contando cada raíz con su multiplicidad,

    R(F,G)=a^n ∏G(alpha_i),
    R(F,H)=a^n ∏H(alpha_i).

La divisibilidad da G(alpha_i)²=c²H(alpha_i)² en cada raíz. Multiplicar
esas n igualdades y el factor a^(2n) demuestra (1). Los coeficientes
líderes están incluidos explícitamente: no se ha supuesto monicidad.
Las raíces múltiples no cambian el argumento.

La simetría R(F,G)=(-1)^(n²)R(G,F) implica simetría de sus cuadrados.
Definir los cuatro números racionales no nulos

    X=R(A,D)², Y=R(A,Q)²,
    Z=R(C,D)², W=R(C,Q)²,

y k=r^(2n). Aplicar (1) a las cuatro puertas, en su orden, da

    X=kY, Z=W, Z=kX, W=Y.

Por tanto Y=k²Y. Como Y es no nulo por la coprimalidad de A,Q,

    r^(4n)=k²=1,

contradicción. Esto demuestra el enunciado.

Equivalentemente, la matriz de estas cuatro ecuaciones en (X,Y,Z,W)
tiene determinante k²−1, con ese orden de ecuaciones. La obstrucción acopla simultáneamente las cuatro
divisibilidades, sin fijar cofactores, un perfil ni una recta proyectiva.

## Interpretación por reciprocidad funcional

Poner f=C/A y g=D/Q. La coprimalidad cruzada hace disjuntos sus divisores.
Como las cuatro coordenadas tienen igual grado, f y g no tienen cero ni
polo en infinito. En los ceros de C, g=±1; en los ceros de A, g=±r; en
los ceros de D, f=±r; en los ceros de Q, f=±1. La identidad de reciprocidad
funcional conduce a la misma incompatibilidad. La prueba anterior por
resultantes es autónoma y no necesita invocar ese teorema externo.

## Transferencia rigurosa a evaluaciones enteras

Supóngase que A(T),C(T),D(T),Q(T) son polinomios enteros y que para
infinitos enteros T producen coordenadas positivas de la jaula normal,
con las cuatro coprimalidades cruzadas y las divisibilidades originales.

Si la familia no es constante, la comparabilidad bilateral de las cuatro
coordenadas en la jaula fuerza un mismo grado n>0: sus cocientes están
acotados superior e inferiormente cuando |T| tiende a infinito dentro del
conjunto admisible.

Un factor común no constante H de dos coordenadas cruzadas puede elegirse
primitivo en Z[T]. Por el lema de Gauss divide ambas en Z[T]; entonces
|H(T)| divide su máximo común divisor numérico. Como |H(T)| crece sin
cota en los enteros T no acotados, esto contradice la coprimalidad. Así,
las cuatro coprimalidades polinómicas cruzadas son necesarias.

Finalmente, sea una puerta F(T) divisible numéricamente por A(T) en esos
infinitos enteros. Dividir F=A U+R en Q[T], con deg R<deg A, y elegir
un entero L que limpie los denominadores. En cada evaluación admisible,
A(T) divide L R(T). Para |T| suficientemente grande, |L R(T)|<|A(T)|,
de modo que R(T)=0. Infinitas raíces obligan a R=0. Cada una de las
cuatro divisibilidades es, por tanto, una divisibilidad polinómica.

El teorema anterior da la contradicción. Queda demostrado:

    Ninguna familia polinómica no constante produce infinitos núcleos
    primitivos normales de factor2 o factor3 en parámetros enteros.

También cubre familias de coordenadas racionales en T que sean enteras
en infinitos parámetros enteros no acotados. Una función racional se
divide como U(T)+R(T)/V(T), con U en Q[T] y deg R<deg V. Tras limpiar
los denominadores de U, la diferencia entre dos enteros tiende a cero
en esas evaluaciones y debe anularse. Por tanto R=0 y la función racional
era un polinomio. Este corolario se refiere a coordenadas efectivamente
enteras; la finitud sobre una curva racional parametrizada por fracciones
de altura variable necesita el argumento adicional del documento de curvas.

## Hipótesis que no pueden omitirse

La igualdad de grados es necesaria. La familia

    A=T, C=1, D=2T+1, Q=(T+1)/2

satisface las cuatro puertas binarias y las coprimalidades cruzadas en
Q[T], pero sus grados son (1,0,1,1). Viola A<C para T>1, de modo que no
da núcleos del contrato. No se usa como evidencia de realizabilidad.

La condición r^(4n) distinto de 1 también está expresada en el enunciado.
Para r=1, por ejemplo, A=T,C=2T+1,D=3T+1,Q=T+1 cumple las cuatro
divisibilidades polinómicas. Ese ejemplo no pertenece al contrato r=2,3.

## Alcance y verificación

La prueba es válida para todo grado n>0 y usa la definición del resultante.
El archivo verify_resultants.py controla exactamente el determinante
simbólico, la simetría y multiplicatividad de resultantes en los dominios
genéricos declarados, un caso de raíz doble con coeficiente líder no unitario
y los dos ejemplos que delimitan las hipótesis. Esos controles finitos no
sustituyen la demostración universal.

No se afirma aquí unicidad global, una cota uniforme sobre todas las curvas,
ni exclusión de puntos enteros esporádicos. El registro no contiene una
familia nueva ni un segundo núcleo.
