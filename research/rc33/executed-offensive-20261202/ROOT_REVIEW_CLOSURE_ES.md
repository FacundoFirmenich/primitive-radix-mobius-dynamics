# RC3.3 — Auditoría de las nuevas reducciones

2 de diciembre de 2026. Este documento registra argumentos y controles de la
coordinación, independientes de las implementaciones de búsqueda. No declara
la unicidad global, el valor de MIN1 ni el valor de MIN5.

## 1. Cota de altura del atlas binario canónico

Usamos la notación de BILINEAR_CRT_REDUCTION.md. Sean

    t=s/b, k=2w/d, y=Q/A, z=D/A,
    R=(bd)^2/A,
    F=(bd)^2(t^2-k^2), G=(bd)^2(t^2-16k^2).

La geometría da 0<t<2, 0<k<1, y>1+t/2 y z=2y-t>2. Los enteros
F,G son impares y no nulos, y Q|F, D|G. Además Q,D son unidades módulo b.

### Teorema 1

Todo núcleo binario del contrato satisface A<(bd)^2, también cuando j=1.

Supongamos A>=(bd)^2. Si F<0, entonces Q<=|F|<(bd)^2, imposible.
Por tanto f=F/Q es un entero positivo. Si f>=2,

    A=F/(fy)<(bd)^2*t^2/(2+t)<(bd)^2,

pues 0<t<2 implica t^2<2+t. Luego f=1 y Q=F.
No puede ser G>0: tendríamos 0<G<F=Q<D, contra D|G.
Así G<0. De A>=(bd)^2 se obtiene

    t^2-k^2=Q/(bd)^2>=y>1+t/2,
    0<16k^2-t^2<15t^2-8t-16=(3t-4)(5t+4).

En consecuencia t>4/3. En esta región la ventana geométrica exacta da

    k<2(2-t)/(4-t)<1/2.

Por tanto |G|<(20/9)(bd)^2, mientras que D>2A>=2(bd)^2. El entero
positivo h=|G|/D cumple h<10/9, luego h=1 y G=-D.
Pero G=F módulo b y D=-2Q módulo b. Como F=Q, resulta Q=2Q módulo b,
contradiciendo gcd(b,Q)=1 y b>1. Esto cierra la contradicción.
Para j=-1 también bastaba t<1 y Q<=|F|<(bd)^2.

## 2. Cocientes firmados y cota cúbica

Definir f=F/Q y g=G/D. Ambos son enteros impares, con signo. Reduciendo
las identidades y el CRT de D se obtienen las divisibilidades exactas

    b | f+2g,
    d | g+16f,
    s | g-8f,
    (f-g)/(2w) es un entero impar.

Para la segunda se usa G=16F módulo d y D=-Q módulo d; no se usa
la falsa igualdad G=F módulo d. Para la tercera se usa G=16F módulo s,
D=2Q módulo s y que 2Q es una unidad módulo el impar s.
Para la cuarta, G=F módulo 4w y D=(1+2w)Q módulo 4w, luego
f-g=2w módulo 4w porque g es impar.

Los numeradores f+2g y g+16f son impares, así que ninguno es cero.
Por tanto b<=|f+2g| y d<=|g+16f|. Ahora

    (f+2g)/R = t^2(1/y+2/z)-k^2(1/y+32/z),
    (g+16f)/R = t^2(1/z+16/y)-16k^2(1/z+1/y).

Se tienen t^2/y<2, t^2/z<2, k^2/y<1 y k^2/z<1/2.
Las partes positiva y negativa de la primera diferencia son menores que
6 y 17; las de la segunda, menores que 34 y 24. En consecuencia

    A < 17 b d^2,
    A < 34 b^2 d.

Junto al Teorema 1:

    A < min(b^2 d^2, 17 b d^2, 34 b^2 d).

Las constantes son cotas analíticas uniformes; no fueron ajustadas a los
datos de una búsqueda. Las divisibilidades también dan gcd(f,g)|15.
Además f-g>0 y 8f-g>0, porque sus numeradores sobre QD son respectivamente

    d^2 s^2(D-Q)+4w^2 b^2(16Q-D),
    d^2 s^2(8D-Q)+32w^2 b^2(2Q-D),

ambos positivos por Q<D<2Q. No se presupone que f o g sean positivos.

El núcleo conocido tiene (f,g)=(2543,-17697), y los cuatro cocientes
(f+2g)/b, (g+16f)/d, (g-8f)/s, (f-g)/(2w) son -91,83,-109,115.
Estos controles numéricos no sustituyen las pruebas anteriores.

## 3. Auditoría independiente de las ventanas binarias

Partiendo de las siete desigualdades originales, y sin usar la función
real_cell del C++, se eliminó Q/A mediante

    L=max(t+k,1+t/2,t(2-k)/(2(1-k)),1+(t-j)/2),
    U=min(2,t/(1-k),2+(t-j)/2).

La condición racional L<U se comparó con la fórmula por regiones del
enumerador en 334800 celdas, ambos signos y b,d impares de 3 a 61.
Todas las comparaciones coincidieron. Esto audita la implementación en ese
dominio; la equivalencia general se demuestra por eliminación algebraica
en BILINEAR_CRT_REDUCTION.md.

La versión inicial de un informe pequeño tenía contadores tomados antes
de cambiar el orden de los filtros. No se mezcla ese informe con la fuente
v2 congelada. La caja 701 se repitió íntegramente con la misma fuente v2 que
el anillo posterior; sólo esas versiones fijadas integran la evidencia nueva.

## 4. Auditoría del atlas ternario

La reconstrucción correcta es 2Q=sa+tc, 2D=sa+3tc. En particular
a=(3Q-D)/s y c=(D-Q)/t. Los filtros gcd(A,C)|2 y gcd(D,Q)|2 exigen
realizabilidad completa; no se deducen sólo de las cuatro puertas cuadráticas.
La paridad mixta se conserva al no dividir p ni t artificialmente por 2.

Se revisó el rescate CRT para Q par. Los pares b,s y d,t son coprimos;
todos los restantes solapamientos dividen 4, y gcd(b,d) divide 2. El CRT
de coeficientes para Q=1 sólo puede fallar en gcd(s,t)=4, porque los
coeficientes 3 y 1 difieren en 2. En tal caso Q debe ser par, y duplicar
los cuatro coeficientes da exactamente la clase compatible, sin invertir Q.

También se revisó la prueba del máximo 16/45. Los movimientos monótonos
de las cuatro regiones alcanzan alpha+2 beta=4; si antes se cruza la
frontera del máximo L, se continúa con el movimiento de la región contigua.
La función es continua y no disminuye. Las dos factorizaciones de la recta
tienen denominadores positivos y factores del signo indicado. La cuarta
derivada se controla por 8h^4+17h^3+25h^2+11h+3>0, h>=0.

La conclusión es como máximo dos D por divisor Q, y como máximo uno si
el solapamiento binario epsilon es 1 o 2. El programa no usa esta cota para
truncar el bucle: recorre la progresión completa en la ventana estricta.

Se detectó y corrigió una poda inicial Q>2d que no tenía prueba para c=1.
Las ejecuciones afectadas no se certificaron; los dominios finales se
recalcularon con Q>d. El verificador independiente por pares de divisores
no usa esa poda, la ventana proyectiva ni los filtros de soporte.

## 5. Auditoría del selector dinámico mixto

En z=log x, las derivadas de ambas ramas altas son Bx/T_B(x) y
B S_B(x)/x, respectivamente. Son mayores que B/2 para todo B>=3.
En una cubierta finita de celdas que no cruzan discontinuidades, un selector
local de una letra con sucesor único fuerza un único itinerario por celda.
La expansión prueba que hay a lo sumo un superviviente común por celda.

El superviviente común resultante es finito y T-cerrado; cada órbita T es
eventualmente periódica, por lo que todos sus puntos son racionales. Esto
justifica descartar las raíces cuadráticas irracionales de los ciclos del
selector, pero no afirma que esos itinerarios aislados carezcan de raíces
irracionales. Tras resolver ciclos y árboles, el mayor subconjunto cerrado
bajo ambos mapas es exactamente el superviviente común.

La existencia de un selector en una cubierta concreta debe certificarse.
No se ha demostrado que toda base alcance el criterio en una profundidad
finita. Las búsquedas con denominador acotado y la búsqueda de nuevas bases
por CRT son rutas de falsación separadas, no sustitutos de esa certificación.

## 6. Frontera lógica

Las cotas de los apartados 1 y 2 no acotan los pares (b,d) globalmente.
El atlas ternario tampoco clasifica la cámara reflejada. Los certificados
dinámicos sólo excluyen las bases que realmente se completaron. Por tanto
ninguno de estos teoremas, ni su conjunción con los censos aquí auditados,
determina la unicidad global, MIN1 o MIN5.
