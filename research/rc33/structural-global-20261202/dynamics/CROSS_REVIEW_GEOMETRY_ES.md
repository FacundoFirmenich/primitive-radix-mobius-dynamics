# Auditoría separada de geometría simétrica y complementaciones

## Veredicto principal

**Demostrado como está escrito en la revisión fijada abajo**, dentro del
contrato binario declarado. La revisión reconstruyó los argumentos de
racionalidad, menores, no degeneración, finitud en rectas y pares de factores,
obstrucción polinómica y completitud matemática del atlas dual D,Q.

Fuente auditada:

    geometry/SYMMETRIC_GEOMETRY_AND_DUAL_ATLAS_ES.md
    SHA256 bc71b6926e11a30cf1b85b6bc9cb238d88114b435e701fb6686ebf196260e77a

La revisión binaria inicial se fijó al hash
6ee22af31765e7b574ad6fe4b34d847b8e169685aa38090e21a707da4bfa41db.
La revisión final incorpora la extensión normal r=3 del apartado7 y exige
comparabilidad arquimediana bilateral en el enunciado ponderado general.

La primera versión leída tenía un signo erróneo en la fila A. Fue detectado
independientemente por el autor y por esta revisión. La fuente fijada lo
corrige: con s=jb-4u,

    b(D-2 epsilon Q)=-sA,
    fila A=(s,0,b,-2 epsilon b).

También quedó reformulado sin división el paso que generaliza a r=0.
Este dictamen corresponde a la revisión corregida, no a la transcripción
inicial. No se modificaron los archivos del autor desde esta revisión.

## 1. Objetos y dependencias

Se mantienen A,C,D,Q,E enteros positivos impares, A,C,D,Q coprimos dos a dos,
gcd(A,E)=1, A<C<Q<2A, 2A<D<2C, A<E<2A, D=2E-jA, j=+/-1 y E!=Q.
Las puertas utilizadas son

    A|(D²-4Q²), C|(D²-Q²), D|(C²-4A²), Q|(C²-A²).

La cadena lógica examinada es:

    parametrización racional -> dimensión de la incidencia;
    identidades de Plücker + coprimalidad -> divisibilidades por constantes;
    no degeneración -> al menos una constante no nula;
    jaula -> finitud en un plano fijo;
    rangos de cofactores -> finitud a cualquier pareja de factores fijada;
    misma identidad en Q[T] -> obstrucción de dos puertas de una rama;
    Gauss y división euclídea -> aplicación a familias de valores enteros.

Todos los pasos son elementales y están reconstruidos en la fuente; no hay
una dependencia no verificada de teoremas de clasificación de superficies.

## 2. Matriz de obligaciones

| Obligación | Dictamen | Razón decisiva |
|---|---|---|
| Incidencia racional de dimensión 8 | Pasa | Ocho coordenadas no nulas libres; todas las restantes se recuperan racionalmente y la proyección es inversa |
| Aplicación de menores sin invertirlos | Pasa | Se cancela sólo x_k² módulo x_i, permitido por coprimalidad; un menor cero no causa una división |
| No degeneración de las cuatro constantes | Pasa | Dependencia A,Q fuerza rango1; independencia fuerza beta delta=4 alpha gamma |
| Caso general r=0 | Pasa tras reescritura local | La identidad se obtiene multiplicando por r alpha, sin invertirlo |
| Finitud en toda recta proyectiva racional fija | Pasa | Algún x_i divide una constante no nula; A es la menor coordenada y la jaula acota las restantes |
| Extensión normal r=3 con coprimalidad cruzada | Pasa | Cada coordenada tiene compañero coprimo; no degeneración ponderada; paridad mixta conservada |
| Finitud a dos factores de coordenadas distintas | Pasa | Cofactores acotados, filas independientes y al menos una puerta restante no degenerada |
| Cota A<5120 x²y² | Pasa | Cotas de menores32/18/9/4; cada diferencia de cuadrados queda por debajo de5(32xy)² |
| Obstrucción a dos puertas polinómicas de una rama | Pasa | Dos cocientes constantes fuerzan un plano fijo y un polinomio no constante divisor de una constante |
| Paso de infinitos valores enteros a Q[T] | Pasa | Coprimalidad por Gauss; resto euclídeo de menor grado tras limpiar ambos denominadores |
| Atlas dual: resultantes, CRT, paridad y ventana | Pasa en su derivación matemática | Reconstrucción exacta y puertas originales conservadas; no se invierten v o t para deducir F,G |
| Código y cifras de los censos del atlas dual | Fuera de alcance de esta revisión | No se reejecutó ni auditó aquí el enumerador C++ |
| Unicidad global y exclusión de todas las familias racionales | No demostradas, y no afirmadas | Rectas o factores fijados no agotan los parámetros globales |

## 3. Puntos donde era importante conservar la hipótesis

### Incidencia y fibras

La dimensión 8 se refiere a la incidencia con cofactores racionales libres,
en el abierto donde A,C,D,Q y sus factores son no nulos. No es una afirmación
de que toda fibra obtenida fijando cofactores sea racional. Tampoco clasifica
las curvas o superficies que puedan aparecer al imponer parámetros
adicionales. La integralidad y coprimalidad son restricciones aritméticas
adicionales y no se convierten en ecuaciones algebraicas tácitamente.

### Menores y coprimalidad

La identidad

    p_ik L(x) = p_iL x_k modulo x_i

da, tras multiplicar para las dos formas,

    p_iL_minus p_iL_plus x_k² = 0 modulo x_i.

Se elimina x_k² porque gcd(x_i,x_k)=1. Nunca se necesita que p_ik sea
unidad. Por ello la prueba incluye los menores nulos y los primos que
dividen los menores. Éste es el paso central que evita una pérdida de
familias en las celdas degeneradas.

### Dos factores y sus cotas

La forma de las filas permite verificar directamente su independencia;
los cofactores que se requieren no nulos lo son por la jaula. Las cotas
exteriores |s|<8b, 0<2w<4d, 0<v<2e y 0<2t<2f son suficientes.
Por ejemplo, en el par A,C el menor de las columnas A,C tiene módulo
2|sw|<32bd; en A,D el menor A,D tiene módulo menor que18be.
Los otros máximos coinciden con la tabla de la fuente.

La afirmación explícita de la fuente usa factores de dos coordenadas
distintas. Si se fijan las dos mitades de una misma coordenada, su producto
fija esa coordenada y la finitud se sigue directamente de la jaula.

### Familias polinómicas

El teorema supone que los cuatro polinomios son coprimos dos a dos y de
un mismo grado positivo. Si una forma lineal de una puerta se anulara
idénticamente, dos coordenadas serían proporcionales; eso contradice la
coprimalidad de dos polinomios no constantes. Así, los cocientes de las
puertas de una rama son constantes no nulas y sus dos filas son independientes.

Para pasar desde divisibilidad en infinitas evaluaciones se debe elegir L
que elimine los denominadores tanto del cociente H como del resto R en
F=AH+R. Entonces A(T)|LR(T) en las evaluaciones válidas; el límite
|LR(T)|/|A(T)|->0 fuerza R=0. El argumento funciona en cualquier sucesión
no acotada de enteros válidos. Si j varía, se toma una subsucesión infinita
con j fijo. No se concluye nada sobre parametrizaciones que sólo se vuelven
primitivas después de una división no polinómica dependiente del parámetro.

## 4. Auditoría independiente de las dos complementaciones pedidas

En lo que sigue sólo se utilizan las cuatro puertas originales y la
coprimalidad. Las congruencias resultantes son equivalencias para la puerta
indicada, porque todos los factores que se cancelan son unidades.

### Complementar A y C manteniendo D,Q

Definir

    A'=(D²-4Q²)/A,  C'=(D²-Q²)/C.

Son enteros. Módulo Q,

    C'²-A'² = D^4(C^(-2)-A^(-2)) = 0,

porque C²=A² módulo Q. La puerta Q se conserva.

Módulo D,

    C'²-4A'²
      = Q^4(C^(-2)-64A^(-2))
      = -(255/4) Q^4 A^(-2).

Se usa C²=4A² módulo D. Como 4,Q,A son unidades módulo D,

    D | C'²-4A'²  si y sólo si  D | 255.

Así, la complementación simultánea no preserva genéricamente las cuatro
puertas. Además A'<0 en la jaula original, pues D<2Q. Cambiar su signo
no elimina la obstrucción cuadrática.

### Complementar D y Q manteniendo A,C

Definir

    D'=(C²-4A²)/D,  Q'=(C²-A²)/Q.

Módulo A,

    D'²-4Q'²
      = C^4(D^(-2)-4Q^(-2))
      = -(15/4) C^4 Q^(-2),

y módulo C,

    D'²-Q'²
      = A^4(16D^(-2)-Q^(-2))
      = 15 A^4 Q^(-2).

Por tanto las puertas A,C se conservarían simultáneamente sólo si

    A|15 y C|15.

Estas condiciones son incompatibles con un núcleo genuino. Los divisores
positivos de15, la coprimalidad y A<C<2A dejan únicamente (A,C)=(3,5);
pero no hay Q impar con5<Q<6. Por ello esta segunda complementación
simultánea nunca conserva las cuatro puertas de un núcleo del contrato.
También D'<0 por C<2A; tomar valor absoluto tampoco salva las puertas.

## 5. Reescalas racionales constantes

Escribiendo k=a/b y l=c/d, con a,b,c,d enteros no nulos, la mutación

    A'=b(D²-4Q²)/(aA),  C'=d(D²-Q²)/(cC)

que tenga coordenadas enteras y conserve las puertas D,Q debe cumplir

    D | a²d²-256b²c²,
    Q | a²d²-b²c².

Se obtiene multiplicando antes de reducir; no es necesario suponer que
a o c sean unidades módulo D,Q. Las dos constantes no pueden anularse
simultáneamente. Alguna de D,Q queda entonces acotada por una constante
fija, y la jaula acota todo el núcleo. Esto prueba que ninguna reescala
diagonal constante de esa forma preserva una familia no acotada.

El dictamen no se extiende a reescalas que dependan de las coordenadas,
mutaciones que cambien las cuatro coordenadas a la vez ni otros
automorfismos birracionales. Esas posibilidades siguen abiertas.

## 6. Procedencia de la revisión

Revisión separada por el agente encargado de dinámica, mediante derivación
desde el contrato y lectura de la prueba cruda. Se detectó el signo antes
de incorporar la confirmación del autor. No constituye revisión externa
por pares ni formalización en un núcleo de pruebas. No se ejecutó ningún
nuevo barrido de núcleos durante esta auditoría.

## 7. Adenda: finitud en rectas para las cámaras normales r=3

Esta extensión fue solicitada por la coordinación después del dictamen
binario. Se demuestra a continuación desde el contrato, sin trasladar la
cota 5120 ni el atlas binario a paridades mixtas.

### Hipótesis mínima de coprimalidad del lema

Para cada coordenada x_i basta que exista alguna coordenada x_k, k distinto
de i, con gcd(x_i,x_k)=1. En efecto, la identidad de Plücker da

    p_ik L_minus(x) = p_iL_minus x_k modulo x_i,
    p_ik L_plus(x)  = p_iL_plus  x_k modulo x_i.

Si x_i divide el producto de las dos formas, se obtiene
x_i | p_iL_minus p_iL_plus x_k². La única cancelación es x_k², y por
tanto aquella hipótesis individual es suficiente. No se usa coprimalidad
de x_i con todas las otras coordenadas. Tampoco se requiere un único k
que funcione simultáneamente para los cuatro i.

Las cámaras normales r=3 satisfacen

    gcd(A,D)=gcd(A,Q)=gcd(C,D)=gcd(C,Q)=1.

Por tanto pueden elegirse respectivamente k=D,D,A,A al tratar A,C,D,Q.
Se permiten gcd(A,C)=2 y gcd(D,Q)=2, siempre que se conserven las cuatro
coprimalidades cruzadas anteriores.

### Constantes ponderadas y no degeneración

Las puertas normales r=3 son

    A|(D²-9Q²), C|(D²-Q²), D|(C²-9A²), Q|(C²-A²).

Se deducen las divisibilidades por

    κ_A=p_AD²-9p_AQ²,
    κ_C=p_CD²-p_CQ²,
    κ_D=p_DC²-9p_DA²,
    κ_Q=p_QC²-p_QA².

La no degeneración es puramente lineal y no usa coprimalidad aritmética.
Si A,Q son dependientes, κ_A=κ_Q=0 fuerza rango1. Si son independientes,
las cuatro anulaciones, con signos alpha,beta,gamma,delta, implican

    D-r alpha Q=sA, D-beta Q=tC,
    C-r gamma A=uD, C-delta A=vQ.

Comparar coeficientes y multiplicar, sin dividir por r, da

    r alpha(delta-r gamma)=r alpha ut delta
                              =tv delta=(r alpha-beta)delta,

de donde beta delta=r² alpha gamma. Para r=3 es imposible, porque
los módulos de ambos miembros serían1 y9. Algún κ_i es, por tanto,
no nulo.

### Conclusión de finitud

En un plano vectorial racional fijo de dimensión2, las constantes κ_i
son enteros fijos después de elegir menores enteros. Alguna coordenada
positiva divide una constante no nula. La jaula normal r=3 cumple

    A<C<Q<2A, 3A<D<2C<4A, A<E<2A.

Así A<=max_i |κ_i| y todas las coordenadas quedan acotadas. Existen sólo
finitos núcleos de paridad mixta en esa recta proyectiva fija. La afirmación
no impone una cota al conjunto de rectas racionales, ni clasifica la cámara
reflejada pendiente, ni determina MIN5.

### Control exacto del portador conocido

Para

    M=[[16,0,7,-21],[0,-3,4,-4]],
    x=(406,712,1265,731),

se comprueba Mx=0 y rank(M)=2. Los menores complementarios son

    p=[[0,56,63,21],[-56,0,-64,-64],
       [-63,64,0,-48],[-21,64,48,0]].

Las constantes ponderadas y sus cocientes son

    κ=(0,0,-31625,3655),
    κ_i/x_i=(0,0,-25,5).

Las cuatro coprimalidades cruzadas valen1, mientras gcd(A,C)=2. Por
tanto el control utiliza efectivamente la relajación de coprimalidad y no
oculta la paridad mixta. Estos productos, menores, gcd y cocientes fueron
verificados con enteros Python; no se ejecutó un censo adicional.

### Hipótesis arquimediana indispensable

La formulación general debe exigir comparabilidad bilateral de las
coordenadas con A, no únicamente cotas superiores por múltiplos de A.
En las cámaras normales r=2 y r=3 esto está garantizado porque A es la
menor de A,C,D,Q y las otras tres son menores que4A.

Sin esa hipótesis, para r=2 la familia

    A=t, C=1, D=2t+1, Q=(t+1)/2,   t=1 modulo4, t>=5,

está en un plano racional fijo, tiene coordenadas positivas impares coprimas
dos a dos y satisface las cuatro puertas:

    D²-4Q²=A(3A+2),
    C²-4A²=D(1-2A),
    C²-A²=2Q(1-A),

mientras la puerta C=1 es automática. Todas las coordenadas son a lo sumo
3A, pero A es ilimitado. La familia viola A<C y por tanto no es un
contraejemplo al contrato original ni al corolario normal r=3. Sí muestra
exactamente por qué una generalización que sólo conserve las cotas
superiores sería falsa. Esta ambigüedad se señaló al autor antes de
la integración final y quedó corregida en la versión fijada arriba.


## 8. Adenda editorial final: el parámetro j

La versión final de la fuente explicita que la incidencia abierta es
racional de dimensión8 **para cada valor fijo de j**. Si j se conserva
como variable sometida a j²=1, el conjunto tiene dos componentes racionales
de dimensión8. Esta precisión evita describir la unión como una única
variedad irreducible racional; no cambia ninguna parametrización, argumento
aritmético ni dominio computacional revisado.

La revisión con la extensión r=3 y la comparabilidad bilateral se fijó
previamente a la fuente SHA256
290a719db0738281e5da79e65ca9a9e462b46aa894756fb9b2d36f2f2733b6d7.
El vínculo principal de este dictamen se actualiza a la fuente final
bc71b6926e11a30cf1b85b6bc9cb238d88114b435e701fb6686ebf196260e77a,
que incorpora además la precisión sobre j. No se realizaron nuevas
búsquedas, censos ni desarrollos matemáticos durante esta actualización.
