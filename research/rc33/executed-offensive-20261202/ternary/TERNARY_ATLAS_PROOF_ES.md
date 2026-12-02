# RC3.3: atlas completo de factores canónicos en las dos cámaras normales r=3

## Alcance

Este atlas enumera **realizaciones de las cámaras normales r=3**, j=1,2,
con factores canónicos b,d fijados, sin imponer cota de altura. Incluye
las paridades mixtas del portador conocido. Las condiciones de coprimalidad
que siguen son las del contrato completo de realizabilidad; algunas son
más fuertes que las que se deducen de las cuatro puertas cuadráticas solas.
No se declara clasificación de la cámara reflejada, unicidad global o mínimo
absoluto. Los rangos ejecutados se registran en JSON separados.

El contrato utilizado es:

    A<C<Q<2A, 3A<D<2C, A<E<2A, D=3E-jA, j∈{1,2}, E≠Q;
    gcd(3,ACDQE)=1;
    gcd(A,Q)=gcd(C,Q)=gcd(C,D)=gcd(A,D)=gcd(A,E)=1;
    gcd(A,C)|2, gcd(D,Q)|2;
    A|(D²-9Q²), C|(D²-Q²), D|(C²-9A²), Q|(C²-A²).

Se exige después el CRT completo:

    BQ≡E (A), BQ≡D (C), BC≡3A (D), BA≡C (Q), B≡1 (E), B≡0 (3).

Los dos gcd opuestos divisores de 2 se importan del contrato realizable.
Por ejemplo μ=gcd(D,Q) divide 2 porque BA≡C y BC≡3A módulo μ,
B²≡1 módulo μ y gcd(A,μ)=1. No se sustituye este hecho por la
cota más débil μ|8 que dan determinadas combinaciones cuadráticas.

## 1. Coordenadas que conservan las potencias de 2

Definir

    a=gcd(A,E-Q), b=A/a, p=(E-Q)/a;
    c=gcd(C,D-Q), d=C/c, t=(D-Q)/c;
    s=jb-3p.

Se permiten p negativos; no se divide p o t por 2. Esto es esencial
para la paridad mixta. Del contrato resultan

    gcd(p,b)=gcd(t,d)=1, gcd(s,b)=1;
    A=ab, C=cd, 2Q=sa+tc, 2D=sa+3tc.

En particular

    a=(3Q-D)/s, c=(D-Q)/t.

La geometría da exactamente las cotas exteriores necesarias

    3b/2<s<3b, d/2<t<d, s≡jb (mod 3), s≠2b.

En efecto Q/A>3/2 y D<2Q, de donde s/b=(3Q-D)/A>3/2;
Q<2A y D>3A dan s/b<3. Asimismo D-Q>A>C/2 y D-Q<C.
La igualdad s=2b corresponde a j=2,p=0 y E=Q, excluida.
Como b es unidad módulo 3, cada s admisible fija un único j=1 o 2.
Los casos b=1 y d=1 son imposibles: 0<|E-Q|<A y 0<D-Q<C.
Se permite a=1 y c=1; no se introducen cotas falsas sobre esos factores.

## 2. Condiciones de soporte utilizadas antes de factorizar

Las escisiones canónicas satisfacen gcd(a,b)|2 y gcd(c,d)|2.
Para a,b, el divisor común divide 2Q y A, y gcd(A,Q)=1;
el argumento para c,d usa 2Q y C.

Son condiciones necesarias:

    gcd(b,d)|2;
    gcd(s,t)|4, gcd(s,d)|4, gcd(b,t)|4.

La primera sigue de b|A, d|C y gcd(A,C)|2.
Un divisor de s,t divide 2Q y 2D, por lo que divide 4.
Además b|E+Q y d|D+Q. Como

    D+Q=sa+2tc,  D+3Q=2sa+3tc,

un divisor de s,d divide 2tc; gcd(t,d)=1 y gcd(c,d)|2 lo
reducen a un divisor de 4. Un divisor de b,t divide 2sa;
gcd(s,b)=1 y gcd(a,b)|2 lo reducen igualmente a un divisor de 4.
Estos filtros se aplican exclusivamente a realizaciones genuinas bajo
el contrato completo declarado arriba.

## 3. Dos enteros factorizables que incluyen las puertas Q y D

Poner

    F=(ds-bt)(ds+bt), G=(ds-9bt)(ds+9bt).

En toda celda admisible F>0 y G<0. Reduciendo
t²(C²-A²) módulo Q, con tc≡-sa, queda a²F. Como gcd(a,Q)=1,
la puerta Q implica Q|F. Reduciendo 9t²(C²-9A²) módulo D,
con 3tc≡-sa, queda a²G. Como gcd(a,D)=1, la puerta D implica D|G.
No se cancela t ni se supone que sea una unidad módulo Q o D.
Las recíprocas pueden perder información 2-primaria; por eso las cuatro
puertas originales se comprueban al final.

Los factores lineales de F son positivos y menores que 4bd.
El programa primario los factoriza mediante una tabla SPF exacta y
genera todos los divisores positivos de F que son unidades en 3.

## 4. Ventana arquimediana exacta

Escribir α=s/b, β=t/d y z=D/Q. De las reconstrucciones de A,C se obtiene

    L=max(3/2, (ds+3bt)/(ds+bt), 9b/(s+3b), 2d/(2d-t));
    U=min(2, (d+t)/d, (6b-s)/(2b)).

Las desigualdades A<C<Q<2A y 3A<D<2C son equivalentes a L<z<U
cuando a,c se reconstruyen positivos. Las condiciones A<E<2A son
automáticas: 3A<D<4A y E=(D+jA)/3, con j=1,2. Se conservan en
la comprobación final. Una celda sin L<U se descarta antes de factorizar.

## 5. Reconstrucción de D por cuatro congruencias

Todo D realizable satisface

    D≡3Q (s), D≡Q (t), D≡-3Q (b), D≡-Q (d).

Las primeras dos expresan a,c enteros. Las otras dos expresan
b|E+Q y d|D+Q. Sea M=lcm(s,t,b,d).
Las condiciones de soporte del apartado 2 implican que todos los
solapamientos impares de estos cuatro módulos son triviales, y sus
solapamientos binarios dividen 4. Por tanto el CRT para Q=2 siempre
es compatible: las diferencias entre los coeficientes 3,1,-3,-1,
duplicadas, son múltiplos de 4.

Se resuelve una vez el CRT con Q=1 y una vez con Q=2 por celda.
Si existe el primero, D≡R1 Q (M) para cualquier Q. Si falla,
los Q impares son imposibles, y para Q par se usa
D≡R2(Q/2) (M). No se invierte Q módulo un módulo par.

Para cada divisor Q de F se enumeran los términos de esa única progresión
en el intervalo abierto LQ<D<UQ y se exige D||G|. Se reconstruyen
a,c,A,C,E, se recuperan los gcd canónicos y se comprueba íntegramente
el contrato, las cuatro puertas y el CRT de B. El procedimiento es
completo a factores b,d fijados y termina sin corte de altura.

## 6. A lo sumo dos D por divisor Q

El resultado siguiente justifica por qué el algoritmo no enumera pares
de divisores de F y G. Poner ε=bst d/M. Las condiciones de soporte
dan ε∈{1,2,4}: las partes impares de los cuatro módulos son disjuntas;
la coprimalidad de b,s y de d,t permite a lo sumo dos módulos pares,
y el solapamiento de éstos divide 4.

En la ventana no vacía, con 3/2<α<3 y 1/2<β<1,

    (U-L)(α/β-β/α) ≤ 16/45.

Prueba. El término (α+3β)/(α+β) es menor que 9/(α+3), pues
su diferencia tiene numerador α(6-α-3β)>0. También 9/(α+3)>3/2
y 1+β<2. Quedan L=max(9/(α+3),2/(2-β)), U=min(1+β,3-α/2).
Separar las cuatro regiones según α+2β≶4 y 2α+9β≶12.
Para U=1+β,L=9/(α+3), el producto crece con β; para
U=3-α/2,L=9/(α+3), decrece con β. Para
U=1+β,L=2/(2-β), crece con α; para
U=3-α/2,L=2/(2-β), decrece con α.

Las dos primeras derivadas se obtienen directamente al desarrollar
(β+c)(α/β-β/α), c=(α-6)/(α+3)<0; su derivada positiva en β
usa α²(6-α)/(α+3)>2 y β<1. La cuarta derivada es negativa porque
α≥2(2-β) y α³-cα²-cβ²>0 para c=3-2/(2-β). En el extremo
α=2z, z=2-β≥1, multiplicar esta última expresión por z da
8h⁴+17h³+25h²+11h+3>0, h=z-1; luego crece con α.
Estos movimientos llevan, sin disminuir el producto, a α+2β=4.

En esa recta escribir z=2-β, α=2z. Para 1<z≤6/5, la diferencia
entre 16/45 y el producto es

    (6-5z)(27z²+35z-30)/(90z²) ≥ 0.

Para 6/5≤z<3/2 es

    (5z-6)(54z²+43z-122)/(90(2-z)(2z+3)) ≥ 0.

La igualdad ocurre sólo en α=12/5,β=4/5.

Finalmente F/(bst d)=α/β-β/α y Q≤F. Por tanto la longitud del
intervalo de D dividida por su período M no supera 16ε/45≤64/45<2.
Hay a lo sumo dos términos de una progresión de paso M. Si ε≤2,
hay a lo sumo uno. El programa conserva el bucle exacto y no depende
de esta cota para truncar candidatos.

## 7. Control y verificación independiente

El portador auténtico se representa por

    (a,b,p,c,d,t,s)=(58,7,-3,178,4,3,16), j=1.

El atlas recupera (A,C,D,Q,E)=(406,712,1265,731,557),
B=88011536665779, período=223336848698040.
`verify_ternary.py` reconstruye el CRT independientemente y comprueba
las diez aristas racionales exactas con Fraction. Para una caja pequeña,
una segunda enumeración recorre **todos** los divisores de F y |G|,
sin la CRT de D, sin la ventana proyectiva y sin los filtros de soporte;
se comparan los conjuntos completos de realizaciones.

Durante la revisión se detectó una poda incorrecta Q>2d que presuponía
c≥2. Se retiró y se sustituyó por Q>d; se detuvieron las franjas aún
incompletas y se reiniciaron. Sólo los resultados producidos por el código
corregido integran la cobertura registrada. La demostración no supone
c≥2 ni a≥2.

## 8. Reproducción

    g++ -O3 -std=c++17 ternary_atlas.cpp -lgmpxx -lgmp -o ternary_atlas
    ./ternary_atlas 7 4 control_7_4 7 4
    ./ternary_atlas 20 20 box_20
    ./ternary_atlas 100 100 box_100
    ./ternary_atlas 2000 50 stripe_2000_50
    ./ternary_atlas 50 2000 stripe_50_2000 2 101
    ./ternary_atlas 10000 4 tail_d4_b10000 2001 4
    python verify_ternary.py --box 20 --compare box_20.jsonl --records box_100.jsonl

Los nombres BMIN/BMAX en los JSON designan el factor b, no la base B.
Una caja o franja de factores no es una búsqueda exhaustiva hasta
una altura determinada. Los resultados negativos no prueban MIN5.
