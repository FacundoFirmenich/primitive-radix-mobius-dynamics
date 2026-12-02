# Auditoría matemática y reducción por dos factores canónicos

## Contrato usado

Se consideran enteros positivos A,C,D,Q,E, con A,C,D,Q impares y coprimos dos a dos, E impar, gcd(A,E)=1, E distinto de Q, j en {-1,1}, y

    A<C<Q<2A,  2A<D<2C,  A<E<2A,  D=2E-jA.

Las cuatro condiciones aritméticas son

    A | E²-Q²,  C | D²-Q²,  D | C²-4A²,  Q | C²-A².

La realizabilidad exige compatibilidad de las seis congruencias

    BQ=E (mod A), BQ=D (mod C), BC=2A (mod D),
    BA=C (mod Q), B=1 (mod E), B=0 (mod 2).

Los cinco estados son A/Q,C/Q,C/D,2A/D,A/E. Las imágenes por T_B son los índices (1,0,3,2,4); las imágenes por S_B son (4,2,1,0,0), con índices desde cero.

## 1. Escisiones canónicas exactas

Para cada divisor impar, los dos factores lineales tienen gcd coprimo con dicho divisor, porque los términos involucrados son unidades módulo ese divisor. Por ello la separación de todas las potencias primas es única:

    A=a b,  a=gcd(A,E-Q), b=gcd(A,E+Q),
    C=c d,  c=gcd(C,D-Q), d=gcd(C,D+Q).

Análogamente se definen D_-,D_+,Q_-,Q_+ separando 2A-C y 2A+C, y C-A y C+A. El sistema completo es

    E-Q=2u_A A_-,   E+Q=2v_A A_+,
    D-Q=2u_C C_-,   D+Q=2v_C C_+,
    2A-C=u_D D_-,   2A+C=v_D D_+,
    C-A=2u_Q Q_-,   C+A=2v_Q Q_+.

La escisión correspondiente a D no lleva factor 2: ambos factores lineales son impares.

Si todos los factores y cofactores se consideran variables racionales libres, este sistema no es una superficie: es birracional a un abierto racional de dimensión 8. Se eligen A,C,D,Q y un factor no nulo de cada uno de los cuatro pares; los factores opuestos, E y todos los cofactores se recuperan racionalmente. La clasificación K3/tipo general requiere primero una fibra o cociente explícitamente definido. La dificultad aquí es la integridad simultánea.

## 2. Teorema de finitud con dos factores canónicos fijos

Fijemos b=A_+ y d=C_+. Definamos u=u_A, w=u_C y

    t=4u-jb,  s=-t=jb-4u,
    F=d²t²-4w²b²=(dt-2wb)(dt+2wb),
    G=d²t²-64w²b²=(dt-8wb)(dt+8wb).

Todo núcleo del contrato cumple

    Q | F,  D | G,
    a=(D-2Q)/t=(2Q-D)/s,
    c=(D-Q)/(2w),
    A=ba, C=dc, E=(D+jA)/2.

### Demostración

De E-Q=2ua y A=ab se obtiene D=2Q+ta. De D-Q=2wc se obtiene C=d(Q+ta)/(2w). Multiplicar C²-A² por 4w² y reducir módulo Q da F a². Puesto que gcd(a,Q)=1, resulta Q|F.

También C=d(D+ta)/(4w). Multiplicar C²-4A² por 16w² y reducir módulo D da G a². Puesto que gcd(a,D)=1, resulta D|G.

Como b,d,j son impares, t y dt son impares. Por tanto t no es cero, y ni F ni G pueden ser cero: son diferencia de un cuadrado impar y un cuadrado par.

La geometría da Q<D<2Q, así que t<0 y s>0. Los cofactores satisfacen los rangos finitos exactos necesarios:

    j=1:  -b/4 < u < b/4, u distinto de 0;
    j=-1: -b/2 < u < -b/4;
    ambos: 0 < w < d/2.

En efecto, para j=1 se tiene E>3A/2, por lo que E-Q>-A/2, mientras D<2Q implica E-Q<A/2. Para j=-1, E>A y Q<2A implican E-Q>-A, y D<2Q implica E-Q<-A/2. Finalmente D-Q>0 y D-Q<2C-Q<C.

Así, para cada par fijo (b,d) hay finitas parejas (j,u,w), y para cada una finitos pares de divisores positivos (Q,D). Todas las demás variables quedan determinadas. Comprobar el contrato original y las seis congruencias sobre esta lista finita es un algoritmo exhaustivo sin corte de altura para esos dos factores.

### Cotas explícitas

Para cada celda de cuatro parámetros,

    A < min(|F|, b |F| / s, |G| / 2).

Se usan A<Q, 2Q-D<Q y 2A<D. Como 0<s<2b y 0<w<d/2, se tiene |F|<4b²d² y, uniformemente para todos los cofactores,

    A < 4 b² d².

Para j=-1 se tiene además s<b, por lo que |F|<b²d² y A<b²d².

Esto no acota globalmente A porque b,d siguen siendo libres. Es una parametrización exhaustiva mediante dos factores, con una caja finita computable para cada par.

### Filtros de coprimalidad

Son necesarios gcd(b,u)=1 y gcd(d,w)=1 por canonicidad. También gcd(Q,b d w)=gcd(D,b d w)=1: b divide A, d divide C y w divide D-Q. El último hecho usa gcd(D,Q)=1.

No debe imponerse gcd(b,w)=1 en general. La identidad correcta es gcd(b,w)=gcd(b,3): módulo b se tiene E=-Q y D-Q=-3Q, mientras gcd(b,c)=gcd(b,Q)=1. Para b=361 esto sí reduce a gcd(b,w)=1.

## 3. Verificación y enumeración exacta del par conocido

Datos verificados:

    A=1089859, C=1627375, D=3121631, Q=2087631, E=2105745;
    b=361, d=277, a=3019, c=5875, u=3, w=88, j=1;
    t=-349;
    F=5308845633=3²·7·13·2543·2549=2543 Q;
    G=-55243503807=-3·17·59·157·337·347=-17697 D.

La celda tiene 48 divisores positivos de F y 64 de |G|: 3072 pares. De ellos, 103 cumplen Q<D<2Q y solo uno da a entero positivo: el conocido. Las diez aristas se verificaron con aritmética racional exacta.

Además se completó el barrido de todos los cofactores admisibles para b=361,d=277, ambos valores de j:

    37260 celdas dentro de los rangos geométricos;
    35466 tras gcd(b,u)=gcd(d,w)=1;
    70558920 pares de divisores representados;
    1186428 pares efectivos Q<D<2Q tras los filtros necesarios;
    15907 reconstrucciones con a entero;
    un solo núcleo realizable, el conocido; ninguno para j=-1.

Este resultado no impone un corte de altura. La cota derivada para todo el par es A<39997600036.

El CRT para el núcleo conocido produce

    B=2720751096305053288157586672376
      (mod 3245172386374697665101193455750).

El menor representante válido es el mostrado. g=gcd(E,C)=5 y h=gcd(E,Q)=3.

Los scripts y resultados de esta verificación están en el mismo directorio. También se completó el barrido de todos los pares impares coprimos 3<=b,d<=101, ambos j y todos los cofactores admisibles. No apareció ningún núcleo realizable. El archivo factor_box_101_result.json contiene los conteos por par y globales; su campo complete es true. La cota derivada para esta caja es A<416241604, pero esto no constituye un barrido de todos los núcleos hasta esa altura: su alcance es exactamente la caja de los dos factores canónicos.

## 4. Auditoría de la heurística de conteo

La media condicional de 2^omega(n) entre enteros impares tiene término principal (4/pi²) log H. La constante (2/pi²)^4 puede ser coherente con cuatro variables impares: el factor de paridad 1/16 multiplica las cuatro medias condicionales.

Sin embargo, CRT entre módulos coprimos no demuestra independencia estadística de las cuatro divisibilidades con variables y módulos compartidos. Tampoco una densidad positiva de g=h=1 entre tuplas libres demuestra densidad positiva tras imponer las cuatro divisibilidades. Por ello el orden (log H)^5 sigue siendo una heurística, y su constante aritmética no está calculada en el texto auditado.

Se puede calcular exactamente el volumen geométrico ponderado del modelo heurístico. Poniendo C=cA,Q=qA,E=eA, su elemento es

    (dA/A) dc dq de / [c q (2e-j)].

Las integrales de las dos regiones dan

    V_+ = [log³(2)-log³(4/3)]/12 = 0.02576798360311795,
    V_- = log³(4/3)/12 = 0.001984070729292839.

Por ejemplo, para j=1,

    V_+ = (1/2) integral_(1)^(3/2) log(2/c) log(c) dc/c
        + (1/2) log(3/2) integral_(3/2)^(2) log(2/c) dc/c.

Si se asume independencia, el modelo sería

    N_j(H) ~ S_j (2/pi²)^4 V_j (log H)^5 / 5,

donde S_j representa un factor aritmético aún no establecido. Poner S_+=1 da 4.3738725866 a H=10^6 y 33.2140949545 a H=10^9. La predicción de 1 y 8–10 necesita un factor cercano a 0.23–0.30; no se deduce únicamente del volumen. La solución conocida A=1089859 está por encima de 10^6.

La heurística justifica dar prioridad a falsación, pero no asigna por sí sola una probabilidad matemática a que la unicidad sea falsa. Una solución tampoco excluye todas las restricciones locales que podrían operar en otras regiones.

## 5. Complejidad del barrido propuesto en el texto auditado

Enumerar Q=q_-q_+ y 0<u_Q<q_+/4, q_-/2<v_Q<q_- genera del orden de sum_(Q<=2H) Q tau(Q), es decir O(H² log H), antes de obtener los D. Es una reducción real frente a un barrido cuártico, pero no una garantía de ejecución practicable hasta 10^10.

Restringir uno de los factores q_-,q_+ a una cota fija M sigue dejando orden H² (con una constante aproximadamente proporcional a log M), pues para cada factor pequeño queda una suma cuadrática en el factor grande. La etapa de hallar divisores D del producto (2A-C)(2A+C) también requiere contabilizarse.

Para A<=H, A,C,Q<2H pero D<4H. Por tanto el factor pequeño de D solo está universalmente acotado por sqrt(4H), no por sqrt(2H). En una capa A entre H y 2H, las cotas correspondientes se duplican.
