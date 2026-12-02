# Rigidez de todos los cocientes polinomiales críticos del sistema de puertas

## Teorema multíndice

Trabajamos en R=Q[A,C,D,Q]. Fijar r racional con r>=2 y los cuatro
ideales homogéneos de las cónicas de puerta

    I_A=(A,D²−r²Q²),  I_C=(C,D²−Q²),
    I_D=(D,C²−r²A²),  I_Q=(Q,C²−A²).

Para un multíndice m=(m_A,m_C,m_D,m_Q) de enteros no negativos, poner

    S=m_A+m_C+m_D+m_Q,
    J_m=I_A^(m_A) ∩ I_C^(m_C) ∩ I_D^(m_D) ∩ I_Q^(m_Q),
    M_m=A^(m_A) C^(m_C) D^(m_D) Q^(m_Q).

Se interpreta I^0=R. Para todo multíndice, sin cota sobre S,

    (J_m)_S = Q·M_m,                                    (T)

y (J_m)_d=0 para todo grado d<S. Aquí el subíndice denota la componente
homogénea de ese grado.

En particular, para cualquier n>=0,

    [I_A^n ∩ I_C^n ∩ I_D^n ∩ I_Q^n]_(4n)=Q·(ACDQ)^n.

No aparece un segundo generador en ninguna potencia de ese sistema crítico.
El enunciado trata las potencias de los ideales de cónica indicados; no
deduce su alcance suponiendo equivalentes otros esquemas de multiplicidad.

## 1. Criterio exacto de pertenencia y colones

Sea I=(X,f), donde f es independiente de X. Escribir un polinomio como

    F=Σ_k X^k F_k,

con F_k independiente de X. Entonces

    F∈I^m  <=>  f^(m-k) divide F_k para cada 0<=k<m.       (1)

Esto se obtiene directamente de los generadores X^k f^(m-k) de I^m.
En particular,

    (I^m:X)=I^(m-1) para m>=1.                           (2)

Si Y es otra coordenada y gcd(Y,f)=1, (1) también da

    (I^m:Y)=I^m.                                        (3)

Cada cuadrática de nuestras puertas es coprima a las tres coordenadas
distintas de la que genera su ideal: para los dos factores de su diferencia
de cuadrados se usa r!=0. Así, dividir por una coordenada X_i reduce
exactamente en1 el exponente m_i cuando es positivo y no cambia los otros
tres exponentes. Esta justificación no requiere una hipótesis implícita de
primalidad de I_i, que es un ideal reducible.

## 2. Bigraduación

Dar grado(1,0) a A,C y grado(0,1) a D,Q. Los cuatro ideales son
bihomogéneos; lo mismo vale para sus potencias y su intersección. Por ello
cada componente bihomogénea de F∈J_m pertenece a J_m.

Basta demostrar (T) para F bihomogéneo de bidegrado(p,q), con p+q=S.
La prueba es por inducción en S. Para S=0 sólo hay constantes y el
enunciado es inmediato. Supongamos S>0.

Si q<2m_A, la restricción F|_(A=0) debe ser divisible por
(D²−r²Q²)^(m_A), de grado2m_A en D,Q, pero sólo tiene grado q en esas
variables. Por tanto se anula y A divide F. Del mismo modo:

    q<2m_C => C|F,
    p<2m_D => D|F,
    p<2m_Q => Q|F.                                      (4)

Cuando se cumple alguna de estas desigualdades, el correspondiente m_i
es positivo. Escribir F=X_i G y aplicar (2)-(3). G pertenece a J_(m-e_i)
y tiene grado S−1. La hipótesis inductiva da G∈Q·M_(m-e_i), y entonces
F∈Q·M_m. Esto resuelve todos los casos con algún factor forzado por (4).

## 3. El único caso sin factor forzado

Si no ocurre ninguna desigualdad de (4),

    q>=2max(m_A,m_C),  p>=2max(m_D,m_Q).

Pero p+q=S y

    2max(m_A,m_C)+2max(m_D,m_Q)>=S.

La igualdad de los extremos obliga a

    m_A=m_C=a, m_D=m_Q=b,
    p=2b, q=2a, a+b>0.                                 (5)

Las restricciones a las cuatro coordenadas nulas tienen entonces
necesariamente la forma

    F|_(A=0)=c_A C^(2b)(D²−r²Q²)^a,
    F|_(C=0)=c_C A^(2b)(D²−Q²)^a,
    F|_(D=0)=c_D Q^(2a)(C²−r²A²)^b,
    F|_(Q=0)=c_Q D^(2a)(C²−A²)^b,                      (6)

con c_A,c_C,c_D,c_Q racionales. Las fórmulas también valen si a=0 o
b=0: en ese caso el grado correspondiente es0 y la forma de la restricción
queda fijada por el bidegrado, aunque la potencia del ideal sea trivial.

Comparar las restricciones (6) en las cuatro intersecciones A=D=0,
A=Q=0, C=D=0, C=Q=0 proporciona, respectivamente,

    c_D=(-r²)^a c_A,
    c_Q=c_A,
    (-1)^a c_C=(-r²)^b c_D,
    c_C=(-1)^b c_Q.

Por eliminación,

    [r^(2(a+b))−1]c_A=0.

Como r>=2 y a+b>0, c_A=0 y también los otros tres coeficientes. Las
cuatro restricciones se anulan; por tanto ACDQ divide F.

Si a,b>0, escribir F=ACDQ G. Los colones del apartado1 dan

    G∈J_(a-1,a-1,b-1,b-1),
    deg G=S−4.

La inducción concluye nuevamente F∈Q·A^a C^a D^b Q^b.

Si a=0 o b=0, (5) hace que F tenga grado0 en uno de los dos pares de
variables, incompatible con divisibilidad por ACDQ salvo F=0. Este caso
también pertenece al espacio anunciado.

Cada componente bihomogénea es, por tanto, un múltiplo de M_m. Como ese
monomio sólo ocupa un bidegrado, la suma de las componentes también lo es.
La inclusión inversa M_m∈J_m es inmediata: contiene X_i^(m_i) para cada
puerta. Esto prueba (T) para todos los multíndices. QED.

## 4. No hay grado inferior al crítico

Supóngase F no nulo, homogéneo de grado d<S, en J_m. Sea e=S−d>0.
Los dos polinomios A^e F y C^e F pertenecen a (J_m)_S, por lo que

    A^e F=alpha M_m,  C^e F=beta M_m,

con alpha,beta racionales no nulos. Cancelar F y M_m en el dominio R
obligaría a beta A^e=alpha C^e, imposible. No existe tal F.

## 5. Consecuencia para la tentativa global de alturas

En un candidato binario primitivo, cada puerta garantiza que F(x) es
divisible por X_i^(m_i) cuando F pertenece a I_i^(m_i), después de
limpiar un denominador constante de sus coeficientes. La coprimalidad
de las cuatro coordenadas permite multiplicar esas divisibilidades.

Por ello, si F∈(J_m)_S, el cociente F(x)/M_m(x) tiene denominador
acotado independientemente del núcleo. La jaula bilateral y la igualdad
de grados acotan también su valor arquimediano. Esta es una fuente válida
de posibles invariantes enteros acotados, sin altura límite del núcleo.

El teorema demuestra que **todos esos cocientes son constantes como
funciones racionales**, en todas las potencias y con cualquier multíndice:

    F/M_m∈Q.

Por tanto, esta clase completa de auxiliares polinomiales críticos no
produce un mapa no constante ni una familia de niveles de dimensión menor.
Para normal factor3, la coprimalidad acotada de las parejas no cruzadas
sólo añade denominadores constantes; la rigidez polinómica es la misma.

Esto no prueba que fracase cualquier argumento global de alturas, que
no existan otros invariantes racionales o que los núcleos sean infinitos.
Tampoco demuestra unicidad. Identifica y cierra una tentativa concreta
para transferir la finitud sobre curvas a una finitud global.

## 6. Certificado simbólico de los primeros grados

El constructor de matrices usa exactamente el criterio(1). Para n=1
obtiene una matriz36×35; para n=2, una matriz180×165. Las columnas son
todos los monomios de grados4 y8, respectivamente. Sus núcleos son
Q·ACDQ y Q·A²C²D²Q².

El archivo SYMBOLIC_MINORS.json fija índices de filas y columnas de
menores por clases de paridad, con sus determinantes factorizados en r.
Todos los factores de esos determinantes son no nulos para r>=2; en
particular r²−2 y r²−3 son positivos en ese dominio. Esto certifica
rangos34 y164 para todos esos r, no sólo evaluaciones r=2,3.

La anulación de alguno de los menores seleccionados fuera del dominio
no caracteriza por sí sola el descenso de rango. El control r=1 tiene
dimensiones4 y9 y está separado de las hipótesis del teorema.

La demostración inductiva establece todos los multíndices; estos controles
exactos no se usan para inferir el paso a exponentes ilimitados.
