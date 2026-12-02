# RC3.3 — Ofensiva estructural: geometría, reciprocidad y potencias primas

## Resultado y procedencia

Este trabajo continúa el diagnóstico del usuario y la ofensiva publicada en
el commit 4a69467b59f0ced21097d84400a8b12b9feeaca2. Se han obtenido
teoremas uniformes y se ha ejecutado un atlas de factores distinto del
anterior. No se encontró un segundo núcleo ni se determinaron los mínimos
absolutos.

La sincronización con la rama continua, commit
d7bc7d2b723bb24d1bf31f9b80bf1a3e2c82b037, recuperó los certificados posteriores
de las bases 279–282. La frontera importada vigente es MIN1≥283;
MIN5 permanece entre 208659198286 y 88011536665779. No se atribuye aquí
el avance de 261 a 283 ni se vuelven a ejecutar esos prefijos.

## 1. Resultado central: finitud en cualquier recta proyectiva racional fija

El enunciado cubre las cámaras normales de factor r=2 y r=3, bajo las
cuatro divisibilidades homogéneas y la primitividad correspondiente.

**Teorema.** Todo plano vectorial racional fijo de dimensión 2 en las
coordenadas (A,C,D,Q) contiene sólo finitos núcleos del contrato. Por
equivalencia, cada recta proyectiva racional fija contiene sólo finitas
clases primitivas de núcleos.

Sea el plano ker_Q M, con M entera 2×4 de rango 2, y sean p_ij los menores
complementarios antisimétricos de M. Las identidades de Plücker dan

    p_ik x_l − p_il x_k + p_kl x_i = 0.

Para cada coordenada basta elegir algún compañero x_k coprimo a ella.
Reduciendo las dos formas lineales de su puerta módulo x_i, se obtiene

    A | κ_A = p_AD² − r²p_AQ²,
    C | κ_C = p_CD² − p_CQ²,
    D | κ_D = p_DC² − r²p_DA²,
    Q | κ_Q = p_QC² − p_QA².

No se invierten menores ni parámetros de una base del plano. Los cuatro
κ no pueden anularse simultáneamente: esa anulación exigiría signos
α,β,γ,δ∈{−1,1} con βδ=r²αγ, imposible cuando r²≠1. Alguna coordenada
divide entonces una constante no nula fijada por el plano, y la comparabilidad
bilateral A≤A,C,D,Q<4A de la jaula normal acota las otras tres.

Para r=3 basta la coprimalidad cruzada de (A,C) contra (D,Q). No se exige
que A,C sean coprimos. En el control auténtico (406,712,1265,731), la matriz

    M = [[16,0,7,-21],[0,-3,4,-4]]

produce κ=(0,0,-31625,3655)=(0,0,-25D,5Q).

La finitud sobre cada recta no prueba finitud en la unión de todas las
rectas. Esa distinción forma parte del enunciado y de su estado lógico.

## 2. Seis atlas binarios y una restricción de crecimiento

Dos escisiones elegidas de coordenadas distintas dan dos filas independientes
de M. La geometría acota sus cofactores cuando se fijan los factores.
El teorema anterior convierte cualquiera de las seis parejas entre A,C,D,Q
en una enumeración finita, con sus cuatro orientaciones.

Para el contrato binario, si x,y son los dos factores elegidos, se demuestra
la cota uniforme suficiente

    A < 5120 x²y².

La constante procede de cotas explícitas de los seis menores; no se
afirma optimalidad. La cota cúbica anterior para A_+,C_+ sigue siendo más
fuerte en esa carta particular.

Sean m_A,m_C,m_D,m_Q los factores menores de cada escisión. Cualquier
pareja satisface m_i m_j>sqrt(A/5120). Por tanto, salvo posiblemente el
menor de los cuatro, los otros tres exceden (A/5120)^(1/4).

Esta es una restricción uniforme sobre cualquier sucesión hipotética de
núcleos de altura creciente. No proporciona una cota superior global.

## 3. Qué geometría se ha clasificado y qué familias se han excluido

Las ocho ecuaciones completas del sistema binario son

    E−Q=2u_A A_−, E+Q=2v_A A_+,
    D−Q=2u_C C_−, D+Q=2v_C C_+,
    2A−C=u_D D_−, 2A+C=v_D D_+,
    C−A=2u_Q Q_−, C+A=2v_Q Q_+,

junto con A=A_−A_+, C=C_−C_+, D=D_−D_+, Q=Q_−Q_+ y D=2E−jA.

Para cada valor fijo de j, con cofactores libres, la incidencia abierta
sobre Q es racional de dimensión 8: se eligen libremente A,C,D,Q y un factor de cada producto;
todo lo demás se recupera racionalmente. La integralidad y primitividad
son condiciones aritméticas adicionales. Para estudiar una superficie K3
o de tipo general hay que especificar primero una fibra concreta.

Además, para una familia polinómica de igual grado positivo, con coordenadas
coprimas dos a dos que satisfagan las cuatro puertas, al menos tres de las
cuatro escisiones deben ser polinómicamente no triviales. Dos puertas que
se concentraran enteramente en una sola rama colocarían toda la familia
en un plano fijo y forzarían que un polinomio no constante dividiera una
constante no nula. En particular, no existe una familia afín no constante
de núcleos primitivos.

La prueba también justifica el paso desde infinitas evaluaciones enteras
admisibles a las divisibilidades polinómicas. No excluye curvas de grado
mayor con tres o cuatro escisiones no triviales ni núcleos esporádicos.

Conviene precisar el uso de Bombieri–Lang: su forma débil afirma no densidad
de Zariski de los puntos racionales de una variedad de tipo general; la
forma fuerte permite un subconjunto excepcional y afirma finitud en un
abierto. No implica, por la mera clasificación de una superficie, finitud
de todos sus puntos racionales. Véase Bresciani, *On the Bombieri-Lang
Conjecture over finitely generated fields*, Algebra & Number Theory 16
(2022), 2409–2414, https://arxiv.org/abs/2012.15765v2.

## 4. Falsación nueva: atlas dual D,Q

Para θ,ζ∈{−1,1}, definir

    e=D/gcd(D,2A−θC), v=e(2A−θC)/D,
    f=Q/gcd(Q,C−ζA), t=f(C−ζA)/(2Q).

La reconstrucción es D=e(2A−θC)/v y Q=f(C−ζA)/(2t). Los resultantes
incorporan las puertas restantes:

    A | F=(fv)²−(et)²,
    C | G=(fv)²−16(et)².

Para cada divisor A se reconstruyen los posibles C por CRT generalizado:

    C≡2θA (v), C≡(ζ+2t)A (4t),
    C≡−2θA (e), C≡−ζA (f).

Se conservan v impar, la paridad libre de t y la ventana arquimediana
abierta. No se supone un máximo común divisor 15 para todas las cartas.
El filtro final comprueba el contrato original y el CRT completo de base.

| Dominio terminado | Pares | Celdas | Divisores A | Posiciones C | Resultado |
|---|---:|---:|---:|---:|---|
| Fibra completa e=337,f=63 |1|13.104|28.062|264|Sólo el núcleo conocido|
| Caja e,f≤21 |74|7.840|11.832|180|Ningún candidato|
| Caja e,f≤151 |4.550|21.737.580|67.239.988|429.619|Ningún candidato|

La caja 21 coincide con una implementación independiente que recorre
798.384 pares de divisores sin CRT ni ventana. La caja 151 fue reproducida
completamente en la verificación final. Los dominios son de factores;
no se presentan como todos los núcleos hasta una altura común ni se suman
como disjuntos a las cajas previas de A,C.

## 5. Reciprocidad y densidad local, calculadas explícitamente

Sea P_+=A_+C_+D_+Q_+. Las cuatro ecuaciones agregadas de caracteres dan

    (2/(AD))·(−1/P_+) = (−1)^(((AC−1)/2)((DQ−1)/2)),

con símbolos de Jacobi. Se deriva multiplicando las cuatro relaciones
de signos y aplicando reciprocidad cuadrática. Sólo depende de clases
módulo 8 y 4. La matriz binaria de esas cuatro ecuaciones tiene rango 3;
esta identidad es su única condición agregada de compatibilidad.
No clasifica todas las relaciones posibles entre los ocho factores.

Para cada primo impar p, con r_p=1−1/p, la medida de Haar del contrato
local, incluida compatibilidad CRT con E, es exactamente

    ρ_p = r_p^4 + (8−2/(p−1)) r_p^3/(p²−1).

La fórmula es independiente de j. La primitividad permite que como máximo
uno de A,C,D,Q sea divisible por p. Las puertas en A,D tienen dos raíces
unidad; en C,Q se elimina la raíz negativa cuando p|E. Sumando las
valuaciones se obtiene la fórmula. El factor corrector local debido al
CRT con E tiene producto convergente positivo; este mecanismo local
aislado no destruye el orden logarítmico de un modelo independiente.

Se comprobaron directamente 22 casos módulo potencias primas, ambos j,
con 13.907.158 residuos, sin usar la fórmula como filtro de aceptación.
La ley de Jacobi se comprobó en el testigo y en las 287 cuádruplas de
las cuatro puertas del dominio pequeño declarado. La prueba escrita es
universal; estos controles conservan su dominio finito.

## 6. Ningún conjunto fijo de primos da la cota global

Para cualquier conjunto finito S de primos y cualquier altura, hay tuplas
primitivas por encima de esa altura que cumplen toda la geometría y todas
las condiciones localizadas en S, a cualquier potencia de sus primos,
pero fallan una divisibilidad global.

Para j=1, tomar t>0 múltiplo de 210 y de todos los primos impares de S:

    (A,C,D,Q,E)=(20t+1,30t+1,44t+1,36t+1,32t+1).

Los cinco módulos son coprimos dos a dos; g=h=1. Las seis congruencias
de base son globalmente compatibles por CRT. En los primos impares de S,
todos los módulos son unidades, y las puertas locales son vacuas a toda
potencia. La condición binaria tampoco obstaculiza la construcción.

Sin embargo 20²(E²−Q²)≡−112 (mod A), y gcd(20,A)=1. La puerta A
exigiría A|112, imposible para t≥210. La construcción j=−1, con su
tratamiento del primo 3, está demostrada en el documento de densidad.

Estas tuplas no son contraejemplos a la unicidad: se construyen precisamente
con una puerta global fallida. Prueban el límite de cualquier conjunto
fijo de filtros locales; no descartan cribas cuyos primos crezcan con la
altura ni argumentos globales entre factores.

## 7. El conteo logarítmico conserva una obligación no demostrada

El promedio individual sobre impares de 2^ω es (4/π²)log H+O(1).
Las integrales arquimedianas exactas son

    I_1=(log³2−log³(4/3))/12,
    I_−1=log³(4/3)/12.

El modelo bruto independiente da (2/π²)^4 I_j (log H)^5/5.
Pero la corrección por coprimalidad debe ponderarse por 2^ω. En el
modelo auxiliar de cuatro módulos independientes su factor por primo es

    R_p=(p−1)^3(p+7)/(p+1)^4.

El producto parcial por primos impares hasta10^6 es 0,07580285987589368.
Para j=1, el valor bruto del modelo es 4,37387 en H=10^6 y 33,21409
en H=10^9; aplicar solamente esa corrección produce 0,33155 y 2,51772.
Son evaluaciones reproducibles de modelos auxiliares, no predicciones
validadas del número de núcleos. No se multiplican entre sí correcciones
que ya incorporan el mismo condicionamiento.

Ni esos números ni el 8–10 propuesto constituyen una estimación demostrada
del conteo real. Falta un resultado uniforme de correlación que conecte
las cuatro divisibilidades, los factores variables, la jaula y la
realizabilidad. El exponente (log H)^5 sigue siendo heurístico; no se
traduce en una probabilidad cuantificada de falsedad de la unicidad.

## 8. Restricciones uniformes en bases potencia de primo

Sea B=ell^e y X finito, alto y cerrado por T,S. Entonces

    U={x∈X: ell∤num(x)},
    S(X)=U, S|U es una permutación, S²(X)=S(X),
    X=Per(T)∪Per(S).

La prueba parte de B∤num(x) para todo superviviente racional de T.
En una potencia prima implica v_ell(num(x))<e, por lo que S elimina
todos esos factores en un paso. Los vértices transitorios para S son
hojas que entran directamente en ciclos. Ningún vértice puede ser
transitorio para las dos letras. Ambos filtros valen para cualquier altura
y cardinalidad, sin suponer fuerte conexión.

Para y=P/Q con ell∤P, sus preimágenes aritméticas son

    x_k=BP/[Q+(B−1+k)P], k=0,...,B−1.

Sólo B/ell de esas ramas pueden pertenecer a un conjunto X; deben cumplir
k≡1−QP^−1 (mod ell). Esto acota cada fibra de S por B/ell.
No prueba que las ramas restantes sobrevivan ni excluye todas las
potencias primas para núcleos desconocidos.

Sí se excluyen todas las potencias primas en las dos fibras conocidas:
la binaria exige B≡−1 (19,277), incompatible con cuadrados y dobles
de cuadrados; la ternaria exige B≡3 (8), B≡1 (557), incompatible
con cuadrados y triples de cuadrados. Por las contracciones respectivas,
una potencia prima tendría que ser de 2 o de 3. Ambas posibilidades
quedan descartadas. Todas las bases de esas dos fibras tienen al menos
dos factores primos distintos.

## 9. Obstrucciones concretas a un descenso directo

El intercambio simultáneo A'=(D²−4Q²)/A, C'=(D²−Q²)/C conservaría
la puerta D sólo si D|255. El contrato elimina ese dominio finito en
siete filas explícitas. El intercambio D'=(C²−4A²)/D, Q'=(C²−A²)/Q
exigiría A|15 y C|15, incompatible con la jaula. Tomar valores absolutos
no cambia esas obstrucciones.

Las reescalas diagonales racionales constantes sólo pueden rescatar
excepciones de altura acotada. Esto descarta esas transformaciones
concretas; no demuestra la inexistencia de cualquier automorfismo
birracional integral entre escisiones.

## 10. Evidencia y frontera

Las pruebas, fuentes, resultados y manifiestos están separados por
`geometry`, `density` y `dynamics`. `MUTATION_OBSTRUCTION_ES.md` aporta
la eliminación completa de las dos transformaciones concretas. La revisión
cruzada geométrica está fijada a la revisión final de la prueba.

`verify.py` comprueba la integridad y reproduce los dominios nuevos y sus
controles en temporales, sin modificar evidencia congelada. No ejecuta
de nuevo el prefijo importado de bases, ni los censos grandes del turno
anterior, ni una formalización Lean nueva.

Queda abierta la unicidad entre rectas y entre factores no acotados, la
posibilidad de curvas de mayor grado, un teorema del conteo global y los
dos mínimos exactos. La nueva evidencia restringe rutas completas y
proporciona un atlas adicional; no convierte finitud por fibra en finitud
global.
