# Cuatro orientaciones del atlas: cobertura de factores pequeños

## 1. Definiciones y cobertura

Para `ε,η ∈ {-1,1}`, se definen

\[
a=\gcd(A,E-\varepsilon Q),\quad b=\gcd(A,E+\varepsilon Q),
\quad c=\gcd(C,D-\eta Q),\quad d=\gcd(C,D+\eta Q).
\]

Entonces `A=ab`, `C=cd`, y

\[
E-\varepsilon Q=2ua,\quad D-\eta Q=2wc,\quad s=jb-4u,
\]

\[
D=2\varepsilon Q-sa,\qquad
(2\varepsilon-\eta)Q=sa+2wc.
\]

Se pone `S=εs>0`. La reconstrucción es

\[
a=(2\varepsilon Q-D)/s=(2Q-\varepsilon D)/S,
\quad c=(D-\eta Q)/(2w).
\]

El buscador impone `b<=a` y `d<=c`. Como ambos factores de cada escisión
son coprimos y mayores que uno, no pueden ser iguales. Por tanto cada
núcleo aparece en exactamente una de las cuatro orientaciones: aquella
que elige `b=min(A_-,A_+)` y `d=min(C_-,C_+)`.

| Signo | Factor enumerado | Factor complementario |
|---|---|---|
| `ε=+1` | `b=A_+` | `a=A_-` |
| `ε=-1` | `b=A_-` | `a=A_+` |
| `η=+1` | `d=C_+` | `c=C_-` |
| `η=-1` | `d=C_-` | `c=C_+` |

Así, una caja `b,d<=R` de cuatro cartas cubre también núcleos cuyo `A_+`
o `C_+` sean mucho mayores que `R`. No tiene el mismo dominio que la caja
canónica de la orientación `(+,+)`.

## 2. Rangos finitos exactos que no dependen de la altura

En la orientación `ε=+1` se conservan los rangos originales:

\[
j=1:\ -b<4u<b,\ u\ne0;
\qquad j=-1:\ -2b<4u<-b.
\]

En la orientación `ε=-1` se usa

\[
j=1:\ 5b<4u<8b;
\qquad j=-1:\ 5b<4u<7b.
\]

En efecto `u/b=(E+Q)/(2A)`. Si `j=1`, de `D>2A` resulta `E>3A/2`,
y `Q>A`; además `E,Q<2A`. Si `j=-1`, se tiene `A<E<3A/2` y
`3A/2<Q<2A`.

Para `η=+1`, `0<2w<d`; para `η=-1`, `d<w<2d`, pues en este último
caso `2C<D+Q<4C`. Estos intervalos son abiertos.

## 3. CRT y la excepción del primo 3

Sean `k=2ε-η`, `ell=2ε+η`. Las identidades necesarias son

\[
\gcd(b,d)=\gcd(b,u)=\gcd(d,w)=1,
\]

\[
\gcd(S,d)=\gcd(d,|\ell|),\quad
\gcd(b,w)=\gcd(b,|\ell|),\quad
\gcd(S,w)\mid |k|.
\]

Por ejemplo `sa ≡ (2ε+η)Q (mod d)`, y `a,Q` son unidades módulo `d`.
Para la última identidad, un divisor común de `S,w` divide tanto `kQ`
como `kD`, y `gcd(Q,D)=1`.

El CRT de reconstrucción es

\[
\begin{aligned}
D&\equiv 2\varepsilon Q&&\pmod S,\\
D&\equiv(\eta+2w)Q&&\pmod{4w},\\
D&\equiv-2\varepsilon Q&&\pmod b,\\
D&\equiv-\eta Q&&\pmod d.
\end{aligned}
\]

Se fusionan los módulos de manera generalizada. Si `ε=η`, resulta el
módulo `4bdSw/gcd(bd,3)`. Si `ε≠η`, puede ocurrir `gcd(S,w)=3`; este
caso se conserva. Excluirlo por analogía con la carta original perdería
núcleos posibles.

Para el módulo fusionado `M=lcm(S,4w,b,d)`, todo núcleo tiene
`gcd(Q,M)=gcd(D,M)=1`. Esta afirmación sigue siendo válida cuando
`gcd(S,w)=3`.

## 4. Los mismos dos resultantes

\[
F=d^2S^2-4w^2b^2,\qquad G=d^2S^2-64w^2b^2,
\qquad Q\mid F,\quad D\mid G.
\]

La primera divisibilidad resulta al multiplicar `C²-A²` por `4w²` y
reducir módulo `Q`; la segunda, al multiplicar `C²-4A²` por `16w²`
y reducir módulo `D`. Los factores `a,Q` y `a,D` son coprimos.

Con `X=dS`, `Y=2wb`, se tiene `g0=gcd(X,Y)=gcd(S,w) ∈ {1,3}`. De ahí

\[
\gcd(F,G)\mid15g_0^2.
\]

En particular, en las cartas mixtas el máximo común divisor puede dividir
135, y no necesariamente 15. Si `g0=3`, los divisores `Q` no pueden
contener 3 porque deben ser unidades módulo `M`.

Los dos factores `X-Y,X+Y` son coprimos si `g0=1`, y tienen máximo
común divisor 3 si `g0=3`. Después de retirar el primo 3 en este último
caso, cada divisor admisible de `|F|` se genera de manera única como el
producto de un divisor de cada factor lineal.

La versión v4 precalcula las listas ordenadas de divisores de todos los
enteros impares hasta `13R²`, mediante una criba entera, y forma estos
productos sin factorizar de nuevo en cada celda. La cota es suficiente
porque `S<8b`, `w<2d`, y por tanto `|dS±2wb|<12bd<=12R²`.
No se factoriza `G`.

## 5. Eliminación exacta de los w inviables

Sean `t=S/b`, `y=Q/A`, `δ=D/A`, `z=δ/y=D/Q`. Se tiene

\[
t=2y-\varepsilon\delta,\qquad
2<\delta<3\ (j=1),\quad 3<\delta<4\ (j=-1),
\qquad \delta/2<C/A<y<2.
\]

De aquí se obtienen los extremos abiertos `z_min,z_max` siguientes:

| `ε` | `j` | Intervalo de `t` | `z_min` | `z_max` |
|---|---|---|---|---|
| `+1` | `+1` | `0<t<1` | `4/(2+t)` | `6/(3+t)` |
| `+1` | `+1` | `1<t<2` | `4/(2+t)` | `(4-t)/2` |
| `+1` | `-1` | `0<t<1` | `6/(3+t)` | `(4-t)/2` |
| `-1` | `+1` | `4<t<6` | `4/(t-2)` | `2` |
| `-1` | `+1` | `6<t<7` | `(t-4)/2` | `6/(t-3)` |
| `-1` | `-1` | `6<t<7` | `6/(t-3)` | `2` |
| `-1` | `-1` | `7<t<8` | `(t-4)/2` | `2` |

Los puntos de separación `t=1,6,7` que afectarían una rama del código
no corresponden a cofactores enteros admisibles: `t=1` en `ε=j=1`
sería `u=0`; `S=6b` tiene paridad imposible; `S=7b` en `ε=j=-1`
contradice `S=4u+b` con `b` impar.

Puesto `h=2w/d`, la existencia de `C/A` para un `z` dado equivale a

\[
z-\eta<h<2-2\eta/z.
\]

Si `η=+1`, los dos extremos crecen con `z`, y la unión de los intervalos
es conexa:

\[
z_{\min}-1<h<2-2/z_{\max}.
\]

Si `η=-1`, los intervalos son anidados y se obtiene

\[
z_{\min}+1<h<2+2/z_{\min}.
\]

Estas cotas producen directamente el intervalo entero abierto para `w`.
La versión v4 comprueba también que las siete desigualdades originales,
convertidas de manera independiente en desigualdades lineales en `D/Q`,
definen una ventana no vacía para cada celda que conserva.

## 6. Certificación y límite lógico

El control auténtico expresa el núcleo conocido en las cuatro cartas;
comprueba las identidades, el CRT, las ventanas y ambas divisibilidades.
El núcleo conocido sólo cumple la regla de factores pequeños en la carta
`(+,+)`, con `b=361,d=277`.

La caja 101 produjo exactamente todos los mismos contadores enteros en
la implementación inicial, la implementación con listas de divisores y
la implementación con eliminación del intervalo de `w`. La caja 401
restringida a `(+,+)` recuperó el núcleo conocido. La evidencia principal
del censo de cuatro cartas es la ejecución completa v4 con límite 501:
202.128 pares orientados y 2.683.263.844 celdas reales factibles, con el
núcleo conocido como único candidato de cuatro puertas. Su resultado
contiene `completed:true`.

El verificador Python independiente no importa el código C++ y comprueba
el contrato original, las seis congruencias y las diez aristas racionales
por cada candidato que aparezca, cualquiera sea la orientación.

La auditoría independiente del código v4 confirmó las podas utilizadas en
501. Detectó que su tabla de divisores con índices de 32 bits no sirve para
límites arbitrariamente grandes: el primer límite entero problemático es
7748. El censo 501 utiliza exactamente 13.491.695 entradas y no está
afectado. Se entrega también `four_chart_search_v5_safe_offsets.cpp`, con
índices y cursores de 64 bits; reprodujo todos los contadores enteros de
la caja 101 y los controles en las cuatro orientaciones. La fuente v4 se
conserva intacta para que coincida con la evidencia de 501.

La ausencia de un segundo núcleo en esta caja no es una demostración
global. Un segundo núcleo puede tener `min(A_-,A_+)>501` o
`min(C_-,C_+)>501`, incluso si ninguna de las escisiones grandes se
parece a la del núcleo conocido.
