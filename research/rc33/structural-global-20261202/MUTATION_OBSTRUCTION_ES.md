# Obstrucción a dos intercambios directos de divisores y cofactores

## Contrato

Sean A,C,D,Q,E enteros positivos impares, con A,C,D,Q coprimos dos a dos,
A<C<Q<2A, 2A<D<2C, A<E<2A y D=2E-jA, j∈{−1,1}. Se mantienen las
cuatro puertas originales, escritas de forma homogénea como

    A | D²−4Q², C | D²−Q², D | C²−4A², Q | C²−A².

El argumento estudia dos transformaciones concretas. No excluye otros
automorfismos birracionales ni una secuencia de transformaciones diferentes.
Tomar valores absolutos en las coordenadas nuevas no cambia las puertas
cuadráticas que se examinan.

## 1. Intercambio simultáneo de A,C

Definir

    A'=(D²−4Q²)/A, C'=(D²−Q²)/C,

con D,Q fijos. Son enteros. Módulo Q, la puerta C'²−A'² sigue cumpliéndose,
pues A'≡D²/A y C'≡D²/C, con C²≡A².

Módulo D,

    A'≡−4Q²/A, C'≡−Q²/C,
    C'²−4A'²≡−255 Q⁴/(4A²).

Las inversas existen por primitividad. Por tanto, la nueva puerta D se
cumple si y sólo si D|255. Esta condición nunca ocurre para un núcleo
genuino del contrato, como demuestra la eliminación finita siguiente.

Los divisores positivos de 255 son 1,3,5,15,17,51,85,255. La geometría da
D/4<A<D/2, por lo que todas las posibilidades de A,C,E,j están acotadas.
Imponiendo sus paridades, la primitividad de A,C,D y la puerta D, quedan
exactamente las siete filas de esta tabla:

| D | A | C | j | E | Parte impar de C²−A² |
|---:|---:|---:|---:|---:|---:|
|15|7|11|1|11|9|
|51|23|29|1|37|39|
|85|33|49|1|59|41|
|255|103|151|1|179|381|
|255|107|211|1|181|2067|
|255|127|169|1|191|777|
|255|127|239|1|191|1281|

Q debe dividir la última columna, cumplir C<Q<2A y ser coprimo a D.
Sólo la segunda fila tiene un divisor en ese intervalo, Q=39, pero
gcd(39,51)=3. Las otras seis no tienen ninguno. No queda ninguna tupla
de las cuatro puertas, antes incluso de exigir el CRT completo.

`verify_mutation.py` reconstruye exhaustivamente la tabla desde el contrato,
sin introducir sus siete filas como filtro. Registra 16 posibilidades
(D,A,j,E), siete supervivientes (D,A,j,E,C) y 94 posiciones geométricas Q.

En consecuencia, el intercambio indicado, incluso seguido de valores
absolutos, nunca conserva las cuatro puertas de un núcleo binario genuino.

## 2. Intercambio simultáneo de D,Q

Ahora definir

    D'=(C²−4A²)/D, Q'=(C²−A²)/Q,

con A,C fijos. Módulo A se tiene

    D'²−4Q'² ≡ −15 C⁴/(4Q²),

y módulo C,

    D'²−Q'² ≡ 15 A⁴/Q².

Por primitividad, preservar esas dos puertas exigiría A|15 y C|15.
Con A,C>1 impares, coprimos y A<C<2A, sólo podría ser A=3,C=5.
Pero entonces no existe Q impar con 5<Q<6. Por tanto, este segundo
intercambio tampoco puede conservar las cuatro puertas de un núcleo genuino.

## 3. Reescalas constantes

El documento geométrico demuestra una extensión para

    A'=(D²−4Q²)/(kA), C'=(D²−Q²)/(lC),

con k,l racionales no nulos fijados. Escribir k=a/b, l=c/d.
Si A',C' son enteros y se conservan las puertas D,Q, necesariamente

    D | a²d²−256b²c²,
    Q | a²d²−b²c².

Los dos enteros de la derecha no pueden anularse simultáneamente.
La altura de cualquier excepción queda, por tanto, acotada para cada
reescalado fijo. No hay un reescalado diagonal constante que repare
genéricamente este intercambio a alturas no acotadas.

Esto precisa una obstrucción a una tentativa natural de descenso.
No demuestra que todo descenso entre perfiles sea imposible.
