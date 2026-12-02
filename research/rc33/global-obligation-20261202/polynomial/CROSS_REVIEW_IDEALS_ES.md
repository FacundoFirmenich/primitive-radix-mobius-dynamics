# Revisión independiente de la rigidez multíndice de ideales

Fecha: 2-XII-2026.

Fuente revisada: `global_obligation_20261202/quadratic/conic_powers/CONIC_IDEAL_RIGIDITY_ES.md`.
SHA-256 de la fuente: `c633bfa4a110e5239d82c10e6475b95634c592b27abee36f3f71f0589d6421ef`.

## Dictamen

**Favorable, sin correcciones necesarias.** La demostración establece para
cada multíndice no negativo m, sin cota de tamaño, que la componente de
grado S=sum(m_i) de la intersección de las cuatro potencias ordinarias es
exactamente Q multiplicado por el monomio producto de las coordenadas con
esos exponentes. Las componentes de grado inferior se anulan.

## Puntos auditados independientemente

1. Para I=(X,f), expandir en X demuestra exactamente que el coeficiente
   de X^k, k<m, es divisible por f^(m-k). De ahí
   (I^m:X)=I^(m-1) para m>0. Para otra coordenadaY coprima con f,
   (I^m:Y)=I^m. Se usa coprimalidad en un anillo factorial, no primalidad
   del ideal reducible. Para r>=2, ninguna cuadrática tiene como factor
   alguna de las otras tres coordenadas.
2. Los cuatro ideales, sus potencias y su intersección son bigraduados
   para (A,C)|(D,Q); la reducción a componentes bihomogéneas es válida.
3. Cada desigualdad q<2m_A, q<2m_C, p<2m_D o p<2m_Q fuerza la
   coordenada correspondiente como factor. Su exponente es positivo;
   dividir reduce exactamente ese exponente y el grado total en1.
4. Si no hay factor forzado, comparar la suma de los dos máximos con S
   obliga al caso (a,a,b,b), de bidegrado(2b,2a). No queda otra región.
5. Las cuatro esquinas dan, sin dividir por coeficientes que pudieran
   ser0, c_D=(-r²)^a c_A, c_Q=c_A,
   c_C=(-1)^b c_A y c_C=(-1)^b r^(2(a+b))c_A. Como a+b>0 y r>=2,
   se anulan las cuatro restricciones. Por factorialidad, ACDQ divideF.
6. Si a,b>0, los cuatro colones permiten reducir ambos pares. Si a=0
   o b=0, F es independiente de uno de los pares de variables; ser
   divisible por ACDQ exige F=0. Si a=b=0, es el caso base de constantes.
7. La prueba de grado inferior usando A^(S-d)F y C^(S-d) es correcta:
   ambas cantidades deben ser múltiplos escalares no nulos del mismo
   monomio crítico, lo que forzaría que potencias positivas de A,C
   fueran proporcionales en Q[A,C,D,Q].
8. Cada componente crítica es múltiplo del mismo monomio, que ocupa un
   único bidegrado. Sumar las componentes no introduce otros generadores.

## Alcance aritmético

Para un candidato binario primitivo, pertenecer a I_i^(m_i) certifica
la divisibilidad por x_i^(m_i), después de limpiar un denominador fijo
racional. Las cuatro coprimalidades completas permiten el producto.
En factor3, la coprimalidad cruzada y gcd(A,C),gcd(D,Q)|r²−1 dejan sólo
un denominador acotado: por ejemplo, G^e es suficiente con G=r²−1 y
 e=max(m_A,m_C)+max(m_D,m_Q).

La igualdad de grados y la jaula bilateral dan acotación arquimediana.
El teorema demuestra que todos los cocientes críticos de esta clase de
certificados son constantes. No demuestra que todos los invariantes
racionales posibles pertenezcan a esta clase, ni clasifica estrategias
con cocientes adicionales o relaciones globales aún desconocidas.

La conclusión negativa sobre esta tentativa no establece infinitud,
finitud global ni unicidad de los núcleos. No se convierte la rigidez
formal de auxiliares en una afirmación del número de soluciones.

## Evidencia revisada

Esta revisión es algebraica y universal. No reejecuté ni audité los
menores simbólicos de grados4 y8 del apartado6; esos controles tienen su
propia fuente y manifiesto. La demostración inductiva no depende de ellos.
