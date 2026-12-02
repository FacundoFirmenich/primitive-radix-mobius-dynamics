# Reducción exacta del atlas binario y falsación entre factores

## Alcance

Se estudia el contrato binario indicado en `AUDITORIA_Y_AVANCE_RC33_2026-12-02.md`:

\[
A<C<Q<2A,\quad 2A<D<2C,\quad A<E<2A,\quad D=2E-jA,
\qquad j\in\{-1,1\},
\]

con `A,C,D,Q` impares y coprimos dos a dos, `E` impar, `gcd(A,E)=1`,
`E != Q`, las cuatro puertas originales y la compatibilidad de las seis
congruencias de base. Este documento no demuestra unicidad global.

## 1. Coordenadas canónicas

\[
a=\gcd(A,E-Q),\ b=\gcd(A,E+Q),\quad
c=\gcd(C,D-Q),\ d=\gcd(C,D+Q),
\]

de modo que `A=ab`, `C=cd`, y

\[
E-Q=2ua,\quad D-Q=2wc,\quad s=jb-4u,
\quad Q=sa+2wc,\quad D=sa+4wc.
\]

Los dominios completos son

\[
\begin{array}{c|c|c}
j&u&s\\\hline
1&-b<4u<b,\ u\ne0&0<s<2b,\ s\equiv b\pmod4\\
-1&-2b<4u<-b&0<s<b,\ s\equiv-b\pmod4
\end{array}
\]

y `0<2w<d`, con `b,d` impares, al menos 3 y coprimos. Se conservan las
restricciones anteriores `gcd(b,u)=gcd(d,w)=1`.

### Nuevas identidades de máximo común divisor

\[
\gcd(s,w)=1,\qquad \gcd(s,d)=\gcd(d,3),\qquad
\gcd(b,w)=\gcd(b,3),\qquad \gcd(s,b)=1.
\]

La primera resulta porque un divisor común de `s,w` divide simultáneamente
`Q,D`. Para la segunda, `sa=2Q-D` y `d | D+Q` dan
`sa ≡ 3Q (mod d)`; tanto `a` como `Q` son unidades módulo `d`.
Para la tercera, `D ≡ -2Q (mod b)` y `D-Q=2wc` dan
`2wc ≡ -3Q (mod b)`, y `2c,Q` son unidades módulo `b`.
La cuarta resulta de `s ≡ -4u (mod b)`.

## 2. Un solo CRT por celda, incluida la paridad de c

Todo núcleo verifica

\[
\begin{aligned}
D&\equiv2Q &&\pmod s,\\
D&\equiv(1+2w)Q &&\pmod{4w},\\
D&\equiv-2Q &&\pmod b,\\
D&\equiv-Q &&\pmod d.
\end{aligned}
\]

La segunda congruencia equivale a que `c=(D-Q)/(2w)` sea impar, pues `Q`
es impar. La tercera codifica `b | E+Q`: multiplicando `Q+ua` por `s`
y usando `s ≡ -4u (mod b)` se obtiene
`s(Q+ua) ≡ -u(2Q+D) (mod b)`; `s,u` son unidades módulo `b`.

Las únicas intersecciones entre los cuatro módulos son el factor 3 entre
`s,d` o entre `b,w`. No pueden darse ambas, porque `gcd(b,d)=1`. El CRT
generalizado produce una clase `r` tal que

\[
 D\equiv rQ\pmod M,
 \qquad M=\frac{4bdsw}{\gcd(bd,3)}.
\]

El código hace las fusiones generales y comprueba el valor de `M`; no supone
que los módulos sean coprimos.

## 3. Resultantes y sus cuatro factores lineales

Poniendo `X=ds` e `Y=2wb`, se tiene `gcd(X,Y)=1`, `X` impar e `Y` par.

\[
F=(X-Y)(X+Y),\quad G=(X-4Y)(X+4Y),\quad Q\mid F,\quad D\mid G.
\]

Además

\[
\gcd(F,M)=\gcd(G,M)=1,
\quad \gcd(X-Y,X+Y)=\gcd(X-4Y,X+4Y)=1,
\]

y

\[
\boxed{\gcd(F,G)\mid15}.
\]

En efecto `G-F=-15Y²=-60w²b²`, y `F` es coprimo a `wb` y es impar.
Esto incluye las excepciones con 3: si `3 | b,w`, entonces `3` no divide
`ds`, y por tanto tampoco divide `F`. La valuación común en 3 o en 5 es
como máximo uno.

Más precisamente,

\[
\begin{array}{c|cc}
&X-4Y&X+4Y\\\hline
X-Y&\gcd\mid3&\gcd\mid5\\
X+Y&\gcd\mid5&\gcd\mid3
\end{array}
\]

Las ocho escisiones quedan relacionadas sin perder las puertas pesadas:

\[
Q_+=\gcd(Q,X-Y),\ Q_-=\gcd(Q,X+Y),\qquad
D_+=\gcd(D,X-4Y),\ D_-=\gcd(D,X+4Y).
\]

Por ejemplo `2w(C-A)=dQ-a(X+Y)` y `gcd(2wa,Q)=1`, de donde
`gcd(Q,C-A)=gcd(Q,X+Y)`. La identidad para `D` es
`4w(C-2A)=dD-a(X+4Y)`.

Estos hechos no acotan los primos individuales de los cuatro factores
lineales. Por ello no autorizan aplicar un teorema de S-unidades con un
conjunto fijo de primos a todas las celdas.

## 4. Ventana arquimediana exacta

Escribiendo `t=s/b`, `k=2w/d` e `y=Q/A`, las coordenadas normalizadas son

\[
C/A=(y-t)/k,\quad D/A=2y-t,\quad E/A=y+(j-t)/2.
\]

Para `j=1`, `1+t/2 < y < min(2,(3+t)/2)`; para `j=-1`,
`(3+t)/2 < y < 2`. Una vez fijado `y`, las restricciones restantes equivalen a

\[
1-\frac{t}{y}<k<1-\frac{t}{2y-t}.
\]

Los dos extremos son estrictamente crecientes en `y`, y sus intervalos
forman una unión conexa. Por tanto una celda tiene puntos reales si y sólo si

\[
\begin{array}{c|c}
j=1,\ t<1 &(2-t)/(2+t)<k<1-t/3\\
j=1,\ t>1 &(2-t)/(2+t)<k<2(2-t)/(4-t)\\
j=-1 &(3-t)/(3+t)<k<2(2-t)/(4-t).
\end{array}
\]

El caso `j=1,t=1` sería `u=0`, ya excluido.

Para generar `D` se usa una ventana todavía más directa. Defínanse

\[
L_D=\max\!\left\{1,\frac{ds+4bw}{ds+2bw},\frac{4b}{s+2b},
\frac d{d-w},\frac{2(2-j)b}{s+(2-j)b}\right\},
\]

\[
U_D=\min\!\left\{2,\frac{d+2w}{d},\frac{4b-s}{2b},
\frac{2(4-j)b}{s+(4-j)b}\right\}.
\]

Las siete desigualdades del contrato original son exactamente
`L_D Q < D < U_D Q`. El buscador calcula sus extremos con productos enteros
de 128 bits y conserva las desigualdades estrictas; no usa punto flotante.
Para cada divisor positivo `Q` de `|F|` solamente visita los enteros de esa
ventana en la clase `rQ (mod M)` y comprueba `G % D == 0`. No factoriza `G`.

## 5. Compatibilidad con E

Después de la primitividad y las cuatro puertas, las seis congruencias de
base son compatibles si y sólo si

\[
\boxed{\gcd(E,dQ_+)=1}.
\]

En los módulos `A,D` no hay solapamiento con `E`. En `C=cd`, la parte `c`
ya tiene `D ≡ Q`; una parte común con `d`, donde `D ≡ -Q`, impediría
`B ≡ 1 (mod E)` porque `E,D,Q` son coprimos en ese primo. Análogamente,
en `Q=Q_-Q_+` la parte `Q_-` satisface `C ≡ A`, y una parte común con
`Q_+` contradice la congruencia de base.

Como `E=Q+2ua` y `gcd(a,Q)=1`,

\[
\gcd(E,Q)=\gcd(u,Q),\qquad
\gcd(E,Q_+)=1\iff\gcd(u,Q_+)=1.
\]

Y `3E ≡ (jb+2u)a (mod d)` da el filtro necesario

\[
\gcd(d,jb+2u)=\gcd(d,3).
\]

Este último no es suficiente en el caso `v_3(d)=1`: debe comprobarse todavía
que `3` no divida `E`. El buscador v2 no usa estos dos filtros nuevos como
exclusiones, y comprueba el CRT completo de manera independiente en Python.

## 6. Cotas de altura canónicas auditadas

La coordinación principal obtuvo las dos mejoras siguientes; aquí se
contrastaron algebraicamente todos sus pasos. En esta sección `b=A_+`,
`d=C_+` y las orientaciones son las originales, no las cartas cambiadas.

### Cota cuadrática en el producto de factores

\[
\boxed{A<b^2d^2.}
\]

Para `j=-1`, se tiene `0<t=s/b<1` y `0<k=2w/d<1`, por lo que
`Q<=|F|=(bd)²|t²-k²|<(bd)²` y `A<Q`.

Para `j=1`, supóngase `A>=(bd)²`. Si `F<0`, de nuevo
`Q<=|F|<(bd)²`, imposible. Si `F>0` y `f=F/Q>=2`, poniendo `y=Q/A`,

\[
A=\frac{F}{fy}<(bd)^2\frac{t^2}{2+t}<(bd)^2,
\]

pues `y>1+t/2` y `0<t<2`. Resta `Q=F`. Ahora `G<0`: de ser positivo,
`0<G<F=Q<D` contradiría `D|G`. De `A>=(bd)²` se deduce

\[
t^2-k^2\ge y>1+t/2,
\quad
0<16k^2-t^2<(3t-4)(5t+4),
\]

de modo que `t>4/3`. La jaula da
`k<2(2-t)/(4-t)<1/2`, por lo que

\[
|G|<(20/9)(bd)^2,
\qquad
0<|G|/D<10/9.
\]

Como `D|G`, necesariamente `G=-D`. Pero `G ≡ F=Q (mod b)` y
`D ≡ -2Q (mod b)` implican `b|Q`, contrario a la primitividad.

### Cotas cúbicas y coordenadas de cocientes

Sean `f=F/Q` y `g=G/D`, enteros impares con signo. Entonces

\[
b\mid f+2g,\quad d\mid g+16f,\quad
s\mid g-8f,\quad \frac{f-g}{2w}\text{ es impar}.
\]

Se obtienen reduciendo `F=fQ`, `G=gD` en los cuatro módulos del CRT.
Los dos primeros numeradores son impares y, por tanto, distintos de cero.
Con `R=(bd)²/A`, `y=Q/A`, `z=D/A`,

\[
f=R(t^2-k^2)/y,\qquad g=R(t^2-16k^2)/z.
\]

Usando `y>1+t/2`, `z>2`, `t<2`, `k<1`, las partes positivas y negativas
de `f+2g` están acotadas respectivamente por `6R` y `17R`; las de
`g+16f`, por `34R` y `24R`. Así,

\[
\boxed{A<\min\{17bd^2,\ 34b^2d\}.}
\]

También se tienen los signos estrictos

\[
f-g>0,\qquad 8f-g>0,
\]

pues, con `X=ds,Y=2wb`,

\[
QD(f-g)=X^2(D-Q)+Y^2(16Q-D)>0,
\]

\[
QD(8f-g)=X^2(8D-Q)+8Y^2(2Q-D)>0.
\]

Por tanto `(f-g)/(2w)` y `(8f-g)/s` son enteros impares positivos.
Además `gcd(f,g)|15`. En el núcleo conocido, `f=2543`, `g=-17697`, y
los cuatro cocientes firmados anteriores son `-91,83,-109,115`.

Estas cotas disminuyen la altura máxima de cada par `(b,d)`. No acotan los
pares `(b,d)` globalmente.

## 7. Reproducibilidad y límite lógico

La versión usada para la caja 701 y el anillo 1501 menos 701 se congela como
`atlas_crt_search_v2.cpp`. Genera todos los candidatos primitivos que pasan
las cuatro puertas en esos dominios. `verify_candidates.py`, que no importa
el código de búsqueda, verifica de nuevo el contrato original, las seis
congruencias mediante CRT generalizado y las diez aristas racionales exactas.

La cobertura de una caja de factores canónicos no es un censo completo de
todos los núcleos hasta una altura elegida. Toda conclusión negativa conserva
la restricción explícita sobre `b=A_+` y `d=C_+`. La finitud de cada celda o
caja no acota el conjunto global de pares `(b,d)`.
