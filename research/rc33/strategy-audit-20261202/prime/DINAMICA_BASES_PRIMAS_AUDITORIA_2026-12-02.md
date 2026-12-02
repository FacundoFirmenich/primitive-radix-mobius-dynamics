# Auditoría exacta de dinámica B-ádica y bases primas

Fecha: 2 de diciembre de 2026. Documento de trabajo para integración.

## 1. Contrato

Sea B un entero, B >= 2, e I = (1/2,1). Se definen

\[
T_B(x)=\{Bx\},\qquad S_B(x)=\frac1{1+\{B/x\}}.
\]

Se llama componente admisible a un conjunto finito no vacío X de racionales de I, cerrado bajo ambos mapas, cuyo digrafo con arcos etiquetados T y S es fuertemente conexo. Una componente es no permutacional si al menos una de las dos funciones restringidas a X no es una permutación. Los resultados sobre supervivencia bajo T no necesitan finitud ni fuerte conexión. Los resultados sobre ciclos usan ambas propiedades donde se indica.

La notación

\[
K_B^T=\{x\in I:T_B^j(x)\in I\text{ para todo }j\ge0\}
\]

separa el superviviente de T del conjunto de puntos que sobreviven simultáneamente a todas las palabras en T y S.

## 2. Identidad de Möbius

Para phi(x)=1/x-1, que lleva I a (0,1), se tiene

\[
\phi(S_B(x))=\{B/x\}=\{B\phi(x)\}.
\]

Por tanto S es conjugado a la multiplicación por B módulo uno en la coordenada phi. Esta conjugación cambia el intervalo a (0,1); no identifica sin más el superviviente de T en I con un superviviente de S en I.

## 3. Coordenadas reducidas e índices contractivos

Escribamos x=p/q, con p,q positivos, coprimos y p<q<2p. Si T_B(x) pertenece a I, poniendo k=floor(Bp/q) y a=gcd(B,q), sus coordenadas reducidas son

\[
 p_T=(Bp-kq)/a,\qquad q_T=q/a.
\]

Si S_B(x) pertenece a I, poniendo h=floor(Bq/p) y b=gcd(B,p), se tiene

\[
 p_S=p/b,\qquad q_S=(Bq-(h-1)p)/b.
\]

Las fórmulas se siguen de gcd(Bp-kq,q)=gcd(B,q) y gcd(p,Bq-(h-1)p)=gcd(B,p). Así a y b son exactamente los índices de contracción; no son estimaciones.

Si todos los índices T de un conjunto finito cerrado valen uno, T es inyectivo: conserva cada denominador q y multiplica los numeradores módulo q por una unidad B. Por finitud, es una permutación. Lo mismo vale para S si todos sus índices valen uno: conserva p y multiplica q módulo p por la unidad B. En consecuencia, una componente no permutacional contiene al menos un arco con índice mayor que uno.

## 4. Obstrucción del numerador: forma válida para cualquier base

**Proposición.** Si p/q pertenece a K_B^T y está reducido, entonces B no divide p.

**Prueba.** Si B dividiera p, entonces gcd(B,q)=1. Existe m>=1 con q|(B^m-1), por lo que T_B^m(p/q)=p/q. El punto tiene una expansión puramente periódica en base B. Poniendo c=(B^m-1)/q, el entero de sus m dígitos es N=cp. Su último dígito d es N módulo B. La divisibilidad B|p daría d=0. Pero toda cifra de cualquier punto de K_B^T es floor(Bx_j)>=floor(B/2)>=1. Contradicción. QED.

**Consecuencia.** En cualquier conjunto admisible, S_B solamente puede contraer por divisores propios de B; nunca por el índice B entero.

**Caso primo.** Para B=ell primo, ell no divide p en ningún estado. Por tanto todos los índices S valen uno y S es una permutación. No se necesita fuerte conexión para esta conclusión. Una cámara cuya contracción ocurra en S queda excluida en toda base prima.

### Generalización de congruencia y su hipótesis indispensable

Si gcd(B,q)=1 y p/q pertenece a K_B^T, para el último dígito de cualquier período se cumple

\[
d\equiv -p q^{-1}\pmod B,\qquad \gcd(d,B)=\gcd(p,B),
\qquad \lfloor B/2\rfloor\le d\le B-1.
\]

En particular, ell|B,p implica ell|d bajo la hipótesis gcd(B,q)=1. Esta hipótesis no se puede suprimir al pasar a bases compuestas. Contraejemplo exacto:

\[
B=6,\quad x=14/15=0.5\overline3_6,\quad T_6(x)=3/5,\quad T_6(3/5)=3/5.
\]

El numerador inicial es divisible por 2, pero el dígito periódico 3 no lo es. La racional es preperiódica, no puramente periódica.

## 5. Presupuesto exacto de contracción en un ciclo

Considérese un ciclo dirigido C de estados primitivos. En un arco T usemos a=gcd(B,q), y en un arco S usemos b=gcd(B,p). Definamos

\[
R(C)=\prod_{e\in T(C)}a_e\prod_{e\in S(C)}b_e.
\]

Multiplicar los cocientes de numeradores a lo largo del ciclo da

\[
1=\prod_{e\in T(C)}\frac{x_{e,+}/x_{e,-}}{a_e}
  \prod_{e\in S(C)}\frac1{b_e},
\]

y multiplicar los cocientes de denominadores da la segunda igualdad de

\[
\boxed{R(C)=\prod_{e\in T(C)}\frac{x_{e,+}}{x_{e,-}}
             =\prod_{e\in S(C)}\frac{x_{e,-}}{x_{e,+}}.}
\]

Esta identidad es válida para toda base, sin asumir que una letra sea permutacional.

Todo arco contractivo de una SCC finita pertenece a un ciclo simple de longitud m<=|X|. Ese ciclo es mixto: un ciclo formado únicamente por T no puede contraer un denominador, y uno formado únicamente por S no puede contraer un numerador. Por ello, en el ciclo elegido, R>1 y aparecen ambas letras.

Agrupar T consecutivas en bloques da también R<2^k, donde k es el número de bloques T (igual al de bloques S). Es una cota por alternancias, diferente de la cota más fina por arco que sigue.

## 6. Cota por arco y nuevo corolario de cardinalidad para bases primas

Pongamos rho_B=2B/(B+1), que es mayor que uno y menor que dos. Para toda arista admisible:

\[
\frac{T_B(x)}x<\rho_B,\qquad \frac{x}{S_B(x)}<\rho_B.
\]

Para T, sea k=floor(Bx)>=floor(B/2). Como x<(k+1)/B,

\[
\frac{T_B(x)}x=B-\frac{k}{x}<\frac{B}{k+1}
\le\frac{B}{\lfloor B/2\rfloor+1}\le\rho_B.
\]

La última desigualdad es igualdad en la cota intermedia cuando B es impar. Para S, sea h=floor(B/x)>=B. Como x>B/(h+1),

\[
\frac{x}{S_B(x)}=B-(h-1)x<\frac{2B}{h+1}\le\rho_B.
\]

Si el ciclo simple tiene t arcos T y s arcos S, las dos expresiones exactas de R dan

\[
R<\rho_B^{\min(t,s)}\le\rho_B^{\lfloor m/2\rfloor}
\le\rho_B^{\lfloor n/2\rfloor},\qquad n=|X|.
\]

**Teorema.** Si una base prima ell admite una componente no permutacional de n estados, y r=floor(n/2), entonces

\[
\boxed{\ell<\left(\frac{2\ell}{\ell+1}\right)^r.}
\]

**Prueba.** Elija un arco contractivo y un ciclo simple que lo contenga. En base prima todo índice contractivo es ell, luego R>=ell. Aplique la cota anterior. QED.

**Corolario algebraico.** Bajo las mismas hipótesis,

\[
\boxed{\ell<2^r-r.}
\]

En efecto, la desigualdad anterior implica (ell+1)^r<2^r ell^(r-1). La expansión binomial da (ell+1)^r>=ell^r+r ell^(r-1), de donde ell+r<2^r. Los casos r=0 o r=1 son incompatibles con un ciclo contractivo mixto.

| Cardinalidad máxima n | Condición necesaria sobre una base prima |
|---|---|
| 5 | Ninguna base prima es posible |
| 7 | Solamente ell=3 podría superar esta condición necesaria |
| 9 | ell<=11 |
| 11 | ell<=23 |
| 13 | ell<=53 |

La tabla contiene condiciones necesarias, no afirmaciones de existencia. El caso ell=2 está excluido además por el argumento directo de supervivencia.

**Integración con el certificado archivado MIN1>=54.** El archivo público research/rc33/minima/RESULTS.md informa de un certificado exacto para todas las bases 2..53 y toda cardinalidad. Si se usa ese resultado ya archivado, cualquier base prima no permutacional debe ser al menos 59. El teorema anterior entonces exige

\[
\boxed{n\ge14.}
\]

Esta combinación no requiere un nuevo barrido de bases. En esta auditoría se leyó el resultado y su alcance; NO se reejecutó el certificado completo 2..53. La afirmación n>=14 depende de ese resultado archivado. La exclusión de todas las bases primas para n=5 se desprende del nuevo lema por sí sola, sin depender del certificado MIN1>=54.

Fuente del resultado archivado: https://github.com/FacundoFirmenich/primitive-radix-mobius-dynamics/blob/main/research/rc33/minima/RESULTS.md . El contenido leído mediante el conector de GitHub tenía SHA de blob 47ec5bc37c7585bc367ff7f42efce526d8264ae6.

## 7. Base dos y descripción precisa del superviviente ternario

Si x y T_2(x) están en I, T_2(x)=2x-1. Mientras la órbita permanezca en I,

\[
T_2^j(x)=1-2^j(1-x).
\]

Para x<1 esto sale de I en tiempo finito, de modo que K_2^T es vacío.

Para B=3, decir solamente «racionales sin dígito cero» omite fronteras. En la expansión ternaria greedy, K_3^T consiste exactamente en las secuencias con dígitos 1 o 2 que no son eventualmente todas 1. La convención greedy ya impide colas infinitas 2. Equivalentemente, puede describirse usando secuencias de 1 y 2 donde ambas cifras aparecen infinitamente.

Ejemplos exactos:

* 5/6=0.2 overline(1)_3 no tiene cero en su expansión, pero T_3(5/6)=1/2: no pertenece al superviviente abierto.
* 2/3=0.1 overline(2)_3 es una representación alternativa engañosa: su expansión greedy es 0.2000..., y T_3(2/3)=0.
* Sí hay supervivientes racionales preperiódicos con 3|q: 13/24=0.1 overline(12)_3 y 13/24 -> 5/8 -> 7/8 -> 5/8.
* 4/9 está fuera de I desde el inicio; no es un ejemplo de estado alto.

## 8. Alcance de la comprobación

Se verificaron con fractions.Fraction las órbitas de 13/24, 5/6, 2/3 en base 3 y de 14/15 en base 6, así como sus primeras doce cifras y los límites primos de la tabla. Esas comprobaciones ilustran los enunciados; las demostraciones anteriores no dependen de un barrido numérico ni de una cota de altura.

No se afirma novedad bibliográfica del presupuesto de ciclos. El refinamiento con rho_B y su combinación n>=14 constituyen una derivación de esta auditoría; antes de presentarlo como aportación nueva del manuscrito debe compararse con los lemas internos ya existentes.
