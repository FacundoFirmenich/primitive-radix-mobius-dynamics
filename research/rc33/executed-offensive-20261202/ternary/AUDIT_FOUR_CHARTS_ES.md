# Auditoría independiente del atlas binario de cuatro cartas

## Dictamen y versión

**Dictamen favorable para la cobertura declarada de la caja 501, con la
fuente v4 congelada.** No encontré una poda que pierda núcleos del contrato
binario original en las cartas de signos mixtos o negativos. Derivé de
nuevo las congruencias, las siete desigualdades, los intervalos de w y las
restricciones de gcd. No repetí el censo 501.

Fuente revisada: `cierre_unicidad/four_chart_search_v4.cpp`, idéntica a
`four_chart_search.cpp` al comienzo de la revisión. SHA-256:

    49ee942915ab9c4cec725a5ce1fc90d84e94b0a1b51091c932e3f5137656d57d

La copia de revisión `four_chart_review_v4.cpp` conserva esos mismos bytes.
Leí además `cierre_unicidad/FOUR_CHARTS.md`, cuya versión revisada tenía
SHA-256 `6a5dc0785b6ebfdeb1870a711508cd7e4a8a889b922741c5000a2ddf8cce9107`.

Detecté un defecto de capacidad en el límite genérico aceptado por el
programa: los offsets CSR de v4 son `uint32_t` y pueden desbordarse para
límites muy superiores a los ejecutados. **No afecta a 501, 701 ni 1501.**
Se informó inmediatamente al coordinador y al autor. Éste conservó v4
congelada y preparó una v5 separada con offsets de 64 bits. La evidencia
501 se evalúa contra v4, sin reemplazar retrospectivamente su fuente.

## 1. Contrato y cuatro cartas

Se audita exclusivamente el contrato binario impar:

    A<C<Q<2A, 2A<D<2C, A<E<2A, D=2E-jA, j∈{−1,1}, E≠Q;
    A,C,D,Q impares y coprimos dos a dos; E impar y gcd(A,E)=1;
    A|(E²-Q²), C|(D²-Q²), D|(C²-4A²), Q|(C²-A²).

Para ε,η∈{−1,1}, las definiciones canónicas dan

    A=ab, C=cd, E−εQ=2ua, D−ηQ=2wc,
    s=jb−4u, S=εs>0,
    sa=2εQ−D, (2ε−η)Q=sa+2wc.

Por tanto las reconstrucciones del código son correctas, incluso cuando
s<0:

    A/Q=b(2−εz)/S, C/Q=d(z−η)/(2w), z=D/Q∈(1,2).

Los cuatro factores a,b,c,d son mayores que uno. Para a,b, el caso que
absorbe la diferencia contradice 0<|E−Q|<A; el caso que absorbe la suma
exigiría un múltiplo par de A estrictamente entre 2A y 4A. Para c,d,
0<D−Q<C y 2C<D+Q<4C producen las contradicciones análogas. Son
impares y los dos factores de cada pareja son coprimos, por lo que tampoco
pueden ser iguales. Elegir b≤a y d≤c selecciona exactamente una carta
por núcleo. La poda Q>max(b²,d²) es necesaria porque A≥b², C≥d² y
Q>A,C. No se presupone que los factores grandes estén acotados por 501.

## 2. Rangos exteriores y excepción del primo 3

Para ε=1 se recuperan los rangos originales de u. Para ε=−1,
u/b=(E+Q)/(2A): j=1 da 5b<4u<8b; j=−1 da 5b<4u<7b.
Los límites se deducen de E>3A/2 cuando j=1, y de
A<E<3A/2, 3A/2<Q<2A cuando j=−1. Para η=1 se tiene
0<2w<d; para η=−1, d<w<2d. Todos los extremos son estrictos.

Poner k=2ε−η y ℓ=2ε+η. La canonicidad y la coprimalidad original dan

    gcd(b,u)=gcd(d,w)=gcd(S,b)=gcd(b,d)=1;
    gcd(S,d)=gcd(ℓ,d), gcd(w,b)=gcd(ℓ,b), gcd(S,w)|k.

La primera identidad cruzada se obtiene de sa≡ℓQ (mod d), cancelando
las unidades a,Q. La segunda se obtiene de 2wc≡−ℓQ (mod b), cancelando
2,c,Q. Si g|S,w, entonces g|kQ y g|kD; gcd(Q,D)=1 obliga g|k.
En las cartas mixtas |k|=3: **gcd(S,w)=3 está permitido y v4 lo conserva.**

No encontré una cancelación ilícita de ese primo ni una condición
gcd(S,w)=1 heredada indebidamente de la carta (+,+).

## 3. CRT completo de reconstrucción, incluida la paridad

Las cuatro congruencias implementadas son necesarias:

    D≡2εQ (S),
    D≡(η+2w)Q (4w),
    D≡−2εQ (b),
    D≡−ηQ (d).

La segunda conserva que c=(D−ηQ)/(2w) sea impar. Es equivalente a
D−ηQ≡2w (mod 4w); como Q es impar, puede sustituirse 2w por 2wQ.
La tercera procede de b|E+εQ y D=2E−jA. La cuarta procede de
d|D+ηQ. Las fusiones se hacen con el CRT generalizado, sin presuponer
coprimalidad de los módulos.

Todo núcleo tiene Q y D unidades módulo M=lcm(S,4w,b,d). Para S,
la igualdad sa=2εQ−D y las coprimalidades originales excluyen un primo
común con Q o D. Para w se usa D−ηQ=2wc. Para b,d la afirmación
es inmediata. El coeficiente CRT R también es unidad módulo M:
2ε,−2ε,−η son unidades en sus módulos impares, y η+2w es unidad
módulo 4w. Así D≡RQ preserva la unidad cuando Q lo es.

## 4. Resultantes y generación de divisores

Multiplicar C²−A² por 4w² y reducir módulo Q da a²F, con
F=d²S²−4w²b². Multiplicar C²−4A² por 16w² y reducir módulo D
da a²G, con G=d²S²−64w²b². Se cancelan a², que sí son unidades.
Los signos no alteran las divisibilidades ni justifican tomar sólo F>0
o G<0; el código utiliza los valores absolutos para los divisores y
conserva ambos signos en la comprobación D|G.

Para X=dS,Y=2wb se tiene g0=gcd(X,Y)=gcd(S,w)∈{1,3}.
Tras dividir X,Y por g0, sus gcd son uno, con X/g0 impar e Y/g0 par.
De G−F=−15Y² se deduce

    gcd(F,G)|15g0².

Si g0=1, X−Y y X+Y son coprimos. Si g0=3, su gcd es exactamente 3.
La unidad Q modulo M excluye en ese caso el primo 3 por completo.
Al omitir los divisores de cada factor lineal que sean múltiplos de 3,
las dos partes restantes son coprimas: cada divisor admisible de |F|
se genera una vez. No se pierden potencias primas distintas de 3.

Se comprobó independientemente esta celda del dominio real:

    j=1, ε=1, η=−1, b=7, d=17, u=1, S=3, w=24;
    28/17 < D/Q < 7/4;
    F=−110295, G=−1803735, gcd(F,G)=135;
    M=11424, R=6767.

Sus divisores Q libres de 3 y superiores a max(b²,d²) son 817 y 4085;
ambos son unidades módulo M y ninguno produce un D en su ventana.
Es una celda aritmética factible, **no un nuevo núcleo**. Confirma que
usar gcd(F,G)|15 en todas las cartas sería una poda incorrecta; v4 no
la emplea.

## 5. Derivación independiente de la geometría

Con t=S/b, y=Q/A, δ=D/A, se tiene t=2y−εδ y z=δ/y. Para j=1,
2<δ<3; para j=−1, 3<δ<4. Eliminando y se obtienen exactamente los
extremos z_min,z_max de `oriented_w_interval`:

| ε | j | t | z_min | z_max |
| --- | --- | --- | --- | --- |
| 1 | 1 | 0<t<1 | 4/(2+t) | 6/(3+t) |
| 1 | 1 | 1<t<2 | 4/(2+t) | (4−t)/2 |
| 1 | −1 | 0<t<1 | 6/(3+t) | (4−t)/2 |
| −1 | 1 | 4<t<6 | 4/(t−2) | 2 |
| −1 | 1 | 6<t<7 | (t−4)/2 | 6/(t−3) |
| −1 | −1 | 6<t<7 | 6/(t−3) | 2 |
| −1 | −1 | 7<t<8 | (t−4)/2 | 2 |

Los puntos de cambio excluidos por el código no pierden soluciones:
t=1 en la primera orientación implica u=0, S=6b es par y por tanto
imposible, y S=7b en ε=j=−1 obligaría 4u=6b con b impar.

Como D/2>A, las condiciones que faltan sobre C son D/2<C<Q. Para
h=2w/d esto equivale a z−η<h<2−2η/z. Si η=1, ambos extremos son
crecientes y los intervalos abiertos forman una unión conexa. Si η=−1,
el extremo inferior crece y el superior decrece: los intervalos son
anidados. Se obtienen exactamente las dos ramas implementadas para w,
con floor+1 en el extremo inferior y floor((numerador−1)/denominador)
en el superior.

También sustituí directamente A/Q=b(2−εz)/S y
C/Q=d(z−η)/(2w) en las siete desigualdades originales. Los pares
de coeficientes (α,β) de αz+β>0 son exactamente los de
`oriented_interval`, incluyendo los casos α<0 de η=−1 y ε=−1.
No encontré una desigualdad invertida al usar s<0.

## 6. Seguridad numérica y defecto del guard genérico

En todo el dominio declarado con límite R:

    S<8R, w<2R, |F|<64R⁴, |G|<256R⁴, M<64R⁴,
    |dS±2wb|<12R².

Para R=501, estos límites caben holgadamente en int64. Los productos
de extremos racionales por Q y las cuatro puertas usan int128 donde
corresponde. Las fusiones CRT tienen residuos menores que el nuevo
módulo, también dentro de int64. El signo negativo de s o F/G no
produce un cambio de dirección ni una pérdida en `% == 0`.

La tabla de divisores contiene T(n) entradas, n=13R², donde

    T(n)=2 Σ_{p impar≤floor(sqrt(n))} floor((floor(n/p)+1)/2)
         − ceil(floor(sqrt(n))/2)².

Es la identidad hiperbólica exacta para pares ordenados de factores
impares. Da:

| R | Entradas T(13R²) | ¿Cabe el offset uint32? |
| ---: | ---: | --- |
| 501 | 13491695 | Sí |
| 701 | 27486364 | Sí |
| 1501 | 137171046 | Sí |
| 7747 | 4294225896 | Sí |
| 7748 | 4295385008 | No |
| 9999 | 7319536362 | No |

Así, `lim*lim<100000000` no es un guard suficiente para v4. La primera
cota entera insegura es 7748. El defecto no contamina el resultado 501;
debe corregirse antes de usar v4 en un dominio que rebase la capacidad.
La corrección futura separada a uint64 evita alterar la procedencia de
las ejecuciones congeladas.

## 7. Verificaciones realizadas y límite del dictamen

Compilé la copia v4 sin modificarla, con CHECK_ALL_Q_UNITS, y ejecuté
únicamente el control auténtico en sus cuatro orientaciones. Las cuatro
reconstrucciones, CRT, ventanas y resultantes pasan. Ese control tiene
gcd(S,w)=1 en las cuatro cartas; la excepción 3 se audita algebraicamente
y mediante la celda explícita del apartado 4, sin inventar un portador
auténtico para ella.

Reejecuté `verify_candidates.py` sobre el archivo de candidatos 501:
un único candidato y un único núcleo realizable, el conocido; las seis
congruencias y diez aristas racionales pasan. La salida está en
`four_chart_review_candidate_verification.json`.

Contrasté los JSON 101 inicial, v2, v3, v4 y v5: todos los contadores
enteros coinciden, excluidos tiempo e hilos. No se presenta ese cotejo
como repetición independiente de las cinco ejecuciones ni del censo 501.

Resultado 501 revisado: 202128 pares orientados, 2683263844 celdas
reales, 29873625092 divisores Q, 656574270 candidatos CRT de D,
una puerta D, un núcleo primitivo y una realización conocida.

La validación de la reducción y del código respalda **la caja de factores
pequeños declarada**. No prueba unicidad global, una cota universal de
altura ni un mínimo de base. La cobertura de otras cartas o límites
no debe inferirse de esta auditoría sin identificar su fuente y dominio.
