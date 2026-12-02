# Auditoría de una aplicación directa del teorema de Subespacios

Fecha: 2026-12-02. Nota nueva, separada de los paquetes matemáticos congelados.

## Conclusión exacta

La aplicación directa auditada **no demuestra degeneración de dimensión ≤1 ni finitud global**. Las cuatro divisibilidades producen una aproximación p-ádica fuerte al reunir los primos de cada núcleo, pero ese conjunto de primos cambia con el núcleo. Falta demostrar una concentración suficiente en un conjunto finito fijo de lugares, o una estructura sustitutiva que permita controlar conjuntamente los datos locales. Incluso obtenida esa primera aplicación, sus subespacios excepcionales pueden ser planos; habría que resolver además esos planos.

Esto identifica una hipótesis pendiente de esta ruta concreta. No afirma que todos los refinamientos posibles del teorema de Subespacios sean inaplicables.

## 1. La desigualdad local realmente disponible

Consideramos el contrato binario impar, con las cuatro coprimalidades cruzadas y las puertas

\[
A\mid D^2-4Q^2,\quad C\mid D^2-Q^2,\quad
D\mid C^2-4A^2,\quad Q\mid C^2-A^2.
\]

Escribimos \(x=(A,C,D,Q)\), \(H=\max x_i\), \(P=ACDQ\). La jaula bilateral da \(P\asymp H^4\), y las coordenadas primitivas dan \(\|x\|_p=1\) para todo primo.

Si un primo impar \(p\) divide sólo una coordenada, una de las dos escisiones de su puerta contiene toda su valoración. Se puede elegir la base correspondiente de formas lineales:

| Coordenada divisible por \(p\) | Base de formas |
|---|---|
| \(A\) | \(A,\ D\pm2Q,\ C,\ Q\) |
| \(C\) | \(C,\ D\pm Q,\ A,\ Q\) |
| \(D\) | \(D,\ C\pm2A,\ A,\ Q\) |
| \(Q\) | \(Q,\ C\pm A,\ A,\ D\) |

Cada base tiene determinante \(\pm1\), y el producto de los cuatro valores absolutos p-ádicos es a lo sumo \(p^{-2v_p(P)}\). Las coprimalidades cruzadas y las puertas implican \(\gcd(A,C),\gcd(D,Q)\mid3\). En el único caso adicional, \(p=3\) divide dos coordenadas: elegir la de mayor valoración pierde a lo sumo un factor \(3\), pues la valoración menor es como máximo uno. Si se exige coprimalidad dos a dos, ese factor desaparece.

En infinito elegimos las cuatro coordenadas. Para
\(S_x=\{\infty\}\cup\{p:p\mid P\}\), resulta

\[
\Pi_{S_x}(x):=
\prod_{v\in S_x}\prod_{i=1}^{4}
\frac{|L_{v,i}(x)|_v}{\|x\|_v}
\le \frac{3}{PH^4}\ll H^{-8}.                 \tag{1}
\]

Esta estimación es nuestra deducción aritmética; no es todavía una aplicación del teorema.

## 2. El dato que falta para aplicarlo

La formulación cualitativa de Subespacios en [1, §2, (2.11)] exige un conjunto finito **fijo** \(S\), con formas independientes fijadas en esos lugares. Su desigualdad \(\Pi_S(x)\le H^{-4-\delta}\), \(\delta>0\), implica contención en una unión finita de subespacios propios. La formulación paramétrica también fija los datos locales; el artículo explica expresamente la necesidad de controlar la variación de los pesos [1, pp. 6–8].

Para un \(S\) fijo, poner

\[
P_S=\prod_{p\in S\setminus\{\infty\}}p^{v_p(P)}.
\]

El argumento anterior sólo garantiza

\[
\Pi_S(x)\le 3(P/H^4)P_S^{-2}\le3P_S^{-2}.       \tag{2}
\]

Por ejemplo, una condición suficiente sería \(P_S\ge H^{2+\eta}\), con algún \(\eta>0\) fijo: para alturas grandes, (2) satisface Subespacios con exponente \(4+\eta\). Los signos y bases variables no serían un problema para ese \(S\), porque admiten una partición finita. **No se ha demostrado tal concentración para los núcleos del contrato.** Usar \(S_x\) en (1) y unir las conclusiones de infinitas aplicaciones no da una lista finita común de subespacios. Tampoco una cota numérica uniforme sobre su número equivale a fijar los mismos subespacios para datos locales diferentes.

## 3. La dimensión que aún quedaría

En \(\mathbf P^3\), un subespacio propio puede tener dimensión dos. Por ello, incluso una primera aplicación válida no permite invocar directamente la finitud ya demostrada en cada curva fija. Al restringir las formas a un plano excepcional puede perderse independencia; una segunda aplicación exige una verificación nueva.

Las ocho rectas incidentes de las puertas son loci de codimensión dos. No se las puede tratar, sin una construcción adicional, como divisores amplios en posición general. La rigidez crítica de los ideales ya probada tampoco demuestra por sí sola que un divisor de defecto de alturas sea grande al restringirlo a toda superficie excepcional.

## Fuente primaria verificada

[1] J.-H. Evertse y H. P. Schlickewei, *The Absolute Subspace Theorem and linear equations with unknowns from a multiplicative group*, copia alojada por el autor: <https://pub.math.leidenuniv.nl/~evertsejh/98-absolute.pdf>. Consultados §2, Theorem B, (2.5), formulación cualitativa (2.11), discusión de los pesos variables en pp. 6–8 y §3 sobre la versión absoluta. No se invocan conjeturas ni se atribuye al artículo un resultado de finitud para nuestro contrato.
