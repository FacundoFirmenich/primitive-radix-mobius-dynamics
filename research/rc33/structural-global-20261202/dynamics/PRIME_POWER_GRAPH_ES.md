# Restricciones uniformes de grafos para bases que son potencias primas

## Contrato y alcance

Sea B=ell^e, donde ell es primo y e>=1. Sea X un conjunto finito no vacío
de fracciones reducidas x=p/q en H=(1/2,1), cerrado bajo

    T_B(x)={Bx},   S_B(x)=1/(1+{B/x}).

No se necesita fuerte conexión para los resultados de este documento. No se
afirma que existan componentes no permutacionales en estas bases, ni que todas
las potencias primas estén excluidas. Los resultados valen para cualquier
cardinalidad y altura racional.

La proposición B no divide p para un superviviente racional de T ya figura
en el documento público de bases primas del commit
4a69467b59f0ced21097d84400a8b12b9feeaca2. Se usa como dependencia previa;
no se atribuye aquí como resultado nuevo. Las consecuencias de estabilización
de S y de su grafo se derivan a continuación.

## 1. Periodicidad monocromática exacta

Para cualquier base entera B>=2 y cualquier conjunto finito cerrado X:

    x es T-periódico si y sólo si gcd(B,q)=1;
    x es S-periódico si y sólo si gcd(B,p)=1.

Prueba. Bajo T, el denominador reducido pasa a q/gcd(B,q). En un ciclo
no puede disminuir, así que un punto periódico tiene gcd(B,q)=1.
Recíprocamente, cuando gcd(B,q)=1 existe m con B^m=1 módulo q; entonces
T_B^m(p/q)=p/q. La conclusión no depende de finitud para esta dirección.

Bajo S, el numerador reducido pasa a p/gcd(B,p). En un ciclo no puede
disminuir. Si gcd(B,p)=1, la coordenada phi(x)=1/x-1=(q-p)/p es puramente
periódica bajo multiplicación por B módulo uno, por el mismo argumento.
Esto demuestra las dos equivalencias.

## 2. Toda S-imagen tiene numerador ell-unitario

Si x=p/q es un superviviente racional de T_B, entonces v_ell(p)<e.
En efecto, si ell^e divide p, primitividad implica gcd(B,q)=1. Existe
m>=1 con q|(B^m-1). La expansión puramente periódica en base B tiene
entero de dígitos N=p(B^m-1)/q divisible por B, y por tanto último dígito
cero. Sin embargo cada iterado alto tiene primer dígito
floor(B T_B^i(x))>=floor(B/2)>=1. Contradicción.

Puesto que gcd(B,p)=ell^{v_ell(p)}, la reducción de S elimina todos los
factores ell de p en un solo paso. Así S_B(x) tiene numerador coprimo a ell.

## 3. Teorema de estabilización en un paso

Definir U={x en X: ell no divide num(x)}. Entonces

    S(X)=U,   S|U es una permutación,   S^2(X)=S(X).

Prueba. El apartado anterior da S(X) contenido en U. El numerador se
conserva bajo S para los puntos de U, de modo que U es S-cerrado.
Para numerador fijo p, S actúa sobre q módulo p por multiplicación por B.
Como gcd(B,p)=1, esta acción es inyectiva. Fracciones distintas de U
con numeradores distintos tampoco pueden tener la misma imagen, pues
S conserva su numerador reducido. Por tanto S|U es inyectiva y, siendo
U finito, es una permutación. De ahí U=S(U) contenido en S(X), que cierra
la igualdad. La estabilización resulta inmediatamente.

Consecuencias combinatorias uniformes:

1. Los vértices periódicos de S son exactamente U.
2. Todo vértice fuera de U carece de preimagen S dentro de X.
3. Cada componente del grafo funcional de S es un ciclo con hojas que
   desembocan directamente en él; no hay colas de longitud >=2.
4. rank(S^m)=rank(S) para todo m>=1.
5. Si S no es permutacional, todos sus arcos estrictos salen de hojas
   y entran directamente en ciclos.

Para e=1, el apartado 2 ya da U=X, recuperando la permutación de S en
bases primas. Para e>1 no se puede sustituir S(X)=U por U=X.

## 4. Todo vértice pertenece a algún ciclo monocromático

Por primitividad, p y q no pueden ser simultáneamente divisibles por ell.
Usando el apartado 1,

    X=Per(T) union Per(S).

En particular, todo vértice no periódico para S es periódico para T.
Todo vértice no periódico para T pertenece a un ciclo S.

Así, un grafo funcional bicolor que tenga un vértice transitorio para
ambas letras no puede realizarse en ninguna base que sea potencia prima.
Un grafo con una cola S de longitud >=2 queda también excluido en todas
esas bases. Las dos prohibiciones son independientes de la altura y del
número de vértices.

Para una base compuesta arbitraria, un vértice transitorio para ambas letras
requiere gcd(B,p)>1 y gcd(B,q)>1. Los soportes primos son disjuntos por
primitividad, luego B necesita por lo menos dos divisores primos distintos.

## 5. Número exacto de preimágenes aritméticas y cota de indegree

Sea y=P/Q en H, reducido y con ell no dividiendo P. Las B preimágenes
de y bajo S_B que pertenecen a H son exactamente

    x_k = B P / [Q+(B-1+k)P],   k=0,...,B-1.

Se obtiene aplicando phi: phi(x_k)=(phi(y)+k)/B, que pertenece
estrictamente a (0,1). Las fracciones son distintas. Su denominador
D_k=Q+(B-1+k)P satisface gcd(P,D_k)=1. En consecuencia

    v_ell(num(x_k))=e-min(e,v_ell(D_k)).

Como P es unidad módulo ell^e, los D_k recorren todos los residuos
módulo ell^e una sola vez. Por tanto:

- exactamente una preimagen tiene numerador ell-unitario;
- para cada u=1,...,e-1, exactamente phi(ell^u)=ell^u-ell^{u-1}
  preimágenes tienen v_ell(num)=u;
- exactamente ell^e-ell^{e-1} preimágenes tienen v_ell(num)=e.

Las últimas están excluidas del superviviente T por el apartado 2.
Quedan como máximo

    1+sum_{u=1}^{e-1} phi(ell^u)=ell^{e-1}=B/ell

preimágenes que podrían pertenecer a X. Así, cada fibra de S|X tiene
cardinalidad <=B/ell. Cada y en U posee exactamente una preimagen en U;
las demás preimágenes que efectivamente estén en X son hojas.

Equivalentemente, todas las ramas inversas posibles para X satisfacen

    k = 1-Q P^{-1} modulo ell.

Esta es una criba exacta de ramas, no una prueba de que las B/ell ramas
restantes sobrevivan a T. Las cotas de los estratos son aritméticamente
exactas, pero no se afirma que se alcancen en una componente admisible.

Como corolario de cardinalidad, |X| <= (B/ell)|U| y por tanto
|U| >= ceil(ell |X|/B). La cota es secundaria frente a la forma del grafo.

## 6. Por qué la afirmación prima no se extiende literalmente

En B=4,

    14/15 ->_T 11/15 ->_T 14/15,
    S_4(14/15)=7/9.

El numerador 14 sí es divisible por 2. La órbita T permanece alta y
el primer paso S también. Sin embargo T_4(7/9)=1/9, de modo que este
ejemplo no es una componente común admisible.

En B=9,

    51/80 ->_T 59/80 ->_T 51/80,
    S_9(51/80)=17/19,
    T_9(17/19)=1/19.

Ambos ejemplos son objetos racionales exactos que separan la obstrucción
prima de su generalización correcta. No se usan como sustitutos de una
componente genuina ni como evidencia de existencia de tales componentes.

## 7. Alcance y controles

`verify_prime_power.py` comprueba las dos órbitas anteriores, enumera
todas las ramas inversas de fracciones genuinas en cuatro bases que son
potencias primas y contrasta exactamente los estratos de valuación.
Comprueba también los dos testigos genuinos conocidos para las obstrucciones
de fibras del documento complementario.

Las demostraciones uniformes de los apartados 1–5 no dependen de la cota
finita del control. No se ha clasificado la existencia en ninguna potencia
prima nueva, ni mejorado aquí MIN1 o MIN5.
