# RC3.3: auditoría estratégica y avances exactos

Facundo Firmenich · 2 de diciembre de 2026.

## Resultado principal y alcance

La crítica recibida justifica separar la búsqueda de unicidad global, la falsación y los mínimos de base. La revisión no justifica convertir la heurística de ocho o diez soluciones en una predicción establecida. Tampoco confirma que falte una clasificación combinatoria exhaustiva: esta ya tenía un catálogo y recibió aquí una reconstrucción completa desde los pares de funciones.

Se obtuvieron tres resultados verificables:

1. Una reducción completa del núcleo binario a divisores de dos enteros, con solo dos factores canónicos como parámetros externos. Para cada par de factores hay un conjunto finito completo de candidatos, sin imponer una cota previa de altura.
2. La exclusión simbólica de todas las bases primas para componentes no permutacionales de cinco estados. Combinada con el certificado previo de exclusión de las bases 2 a 53, implica que una componente prima no permutacional tendría al menos catorce estados.
3. La reconstrucción exhaustiva de la cobertura del catálogo orientado de cinco estados, partiendo de los 5^10 pares de funciones y sin usar el catálogo como entrada del censo.

La nueva búsqueda no encontró otro núcleo binario. No se demuestran unicidad global, MIN_1 exacto ni MIN_5 exacto.

## 1. Contrato recuperado

Se trabaja con j en {-1,1}, enteros positivos A,C,D,Q,E, y

\[
A<C<Q<2A,\quad 2A<D<2C,\quad A<E<2A,\quad D=2E-jA.
\]

Los cuatro enteros A,C,D,Q son impares y coprimos dos a dos; E es impar, gcd(A,E)=1 y E≠Q. Las cuatro condiciones cuadráticas son

\[
A\mid E^2-Q^2,\quad C\mid D^2-Q^2,\quad
D\mid C^2-4A^2,\quad Q\mid C^2-A^2.
\]

La realizabilidad exige una base común B para

\[
BQ\equiv E\pmod A,\quad BQ\equiv D\pmod C,\quad
BC\equiv2A\pmod D,\quad BA\equiv C\pmod Q,
\]
\[
B\equiv1\pmod E,\qquad B\equiv0\pmod2.
\]

Los estados, en este orden, son

\[
X=(A/Q,C/Q,C/D,2A/D,A/E),
\]

y las funciones de destino son T=(1,0,3,2,4), S=(4,2,1,0,0). El verificador ejecuta las diez aristas racionales, además de comprobar divisibilidades, primitividad, geometría y CRT.

La fuente pública recuperada corresponde al commit f74ccaebc1840c4d9d0393e467f3fbfb6fec28a0. Los desarrollos de perfil posteriores citados en el mensaje se evalúan según el texto suministrado; no se presenta ese commit de noviembre como una sincronización de todos los hilos de diciembre.

## 2. Reducción completa por dos factores canónicos

Definimos

\[
a=\gcd(A,E-Q),\quad b=\gcd(A,E+Q),\quad
c=\gcd(C,D-Q),\quad d=\gcd(C,D+Q).
\]

La primitividad y la imparidad implican A=ab y C=cd. Existen enteros u≠0 y w>0 tales que

\[
E-Q=2ua,\qquad D-Q=2wc.
\]

Puesto que D=2E-jA, poniendo s=jb-4u,

\[
D=2Q-sa,\qquad Q=sa+2wc,\qquad D=sa+4wc.
\]

Como D<2C<2Q, s>0. Las desigualdades originales dan todos los rangos necesarios:

\[
\begin{array}{ll}
j=1:&-b/4<u<b/4,\quad u\ne0,\quad 0<s<2b,\\
j=-1:&-b/2<u<-b/4,\quad 0<s<b,
\end{array}
\qquad 0<w<d/2.
\]

En particular, fijados b y d, u y w recorren conjuntos finitos. La escisión canónica también obliga a b,d≥3, impares y coprimos. No se descarta u negativo.

Definimos los dos enteros

\[
F=d^2s^2-4w^2b^2=(ds-2wb)(ds+2wb),
\]
\[
G=d^2s^2-64w^2b^2=(ds-8wb)(ds+8wb).
\]

Son impares, luego no pueden ser cero. Las dos divisibilidades restantes fuerzan

\[
\boxed{Q\mid F,\qquad D\mid G.}
\]

Para la primera, de 2wc=Q-sa se obtiene

\[
4w^2(C^2-A^2)=d^2(Q-sa)^2-4w^2a^2b^2.
\]

Reduciendo módulo Q y usando gcd(a,Q)=1 resulta Q|F. Para la segunda, 4wc=D-sa da

\[
16w^2(C^2-4A^2)=d^2(D-sa)^2-64w^2a^2b^2,
\]

y gcd(a,D)=1 da D|G. No se invierten w, 2w ni 4w en estas deducciones.

Por tanto, el procedimiento completo para cada b,d es enumerar los u,w de sus rangos, los divisores positivos Q de |F| y D de |G|, y reconstruir

\[
a=\frac{2Q-D}{s},\quad c=\frac{D-Q}{2w},\quad
A=ab,\quad C=cd,\quad E=\frac{D+jA}{2}.
\]

Se retienen solo los enteros que satisfacen el contrato completo. La deducción prueba cobertura: ninguna solución de esos factores canónicos queda fuera del enumerador. Los dos filtros de divisores son necesarios; por sí solos no son suficientes.

Además, A<Q≤|F| proporciona una cota derivada:

\[
\boxed{j=1:\ A<4b^2d^2;\qquad j=-1:\ A<b^2d^2.}
\]

La cota uniforme A<4b²d² no se utiliza como un corte arbitrario del buscador. Se sigue de las ecuaciones y permite saber de antemano que cada par de factores cubre todas sus alturas.

### Resultados completos ejecutados

| Dominio exacto | Cobertura | Resultado |
|---|---|---|
| b=361, d=277; ambos signos de j | Todos los u,w y divisores compatibles | Un único núcleo realizable: el conocido |
| 3≤b,d≤101, impares y coprimos; ambos signos | Todos los 2.006 pares de factores, todos sus u,w y divisores | Ningún núcleo |

En el primer dominio se cubrieron 37.260 celdas geométricas, 35.466 tras las dos condiciones canónicas de coprimalidad. Sus listas representan 70.558.920 pares de divisores; la jaula Q<D<2Q deja 1.186.428 pares que se examinan en la reconstrucción. Hay un único superviviente completo.

En la caja hasta 101 se cubrieron 1.960.441 celdas geométricas y 1.437.346 canónicas. Las listas representan 594.916.284 pares de divisores; 14.257.907 satisfacen Q<D<2Q. Quedan 104 candidatos geométricos y 30 primitivos, pero ninguno satisface simultáneamente las cuatro divisibilidades. Los conteos de pares representados no se presentan como evaluaciones explícitas de todos ellos.

Las cotas derivadas son A<39.997.600.036 para los factores del testigo y A<416.241.604 en la caja hasta 101. Estos resultados no son censos de todos los núcleos hasta esas alturas: cubren los factores especificados, a todas las alturas que pueden alcanzar.

El núcleo recuperado es

\[
(j,A,C,D,Q,E)=(1,1089859,1627375,3121631,2087631,2105745).
\]

En su celda u=3,w=88,s=349,

\[
F=5308845633=2543Q,\qquad
G=-55243503807=-17697D.
\]

La base mínima de su progresión CRT sigue siendo 2720751096305053288157586672376, con período 3245172386374697665101193455750. Se verificaron directamente las diez aristas. Esto no establece que esa sea la base mínima global de cinco estados.

## 3. Exclusión simbólica de bases primas para cinco estados

Sea X una componente racional alta, finita y fuertemente conexa, y n=|X|. Una arista T de x=p/q tiene contenido gcd(B,q), y una S tiene contenido gcd(B,p).

Si alguno de los mapas no es permutativo, existe una arista de contenido mayor que uno, incluida en un ciclo simple. El ciclo es mixto: en un ciclo exclusivamente T los denominadores no pueden contraerse y luego recuperarse; en uno exclusivamente S ocurre lo mismo con los numeradores.

Para un ciclo mixto C, sea R(C) el producto de todos los contenidos. Las relaciones exactas de numerador y denominador dan

\[
R(C)=\prod_{e\in T(C)}\frac{x_{e,+}}{x_{e,-}}
=\prod_{e\in S(C)}\frac{x_{e,-}}{x_{e,+}}.
\]

La estructura de las ramas mejora la cota trivial de cada cociente:

\[
\frac{T_B(x)}x<\rho_B,\qquad
\frac{x}{S_B(x)}<\rho_B,\qquad
\rho_B=\frac{2B}{B+1}<2.
\]

En efecto, para k=floor(Bx), el primer cociente es B-k/x<B/(k+1)≤ρ_B. Para h=floor(B/x), el segundo es B-(h-1)x<2B/(h+1)≤ρ_B.

Si B=ℓ es primo, una contracción tiene índice ℓ. Para r=floor(n/2), el ciclo simple contractivo satisface

\[
\ell\le R(C)<\rho_\ell^r
=\left(\frac{2\ell}{\ell+1}\right)^r.
\]

La expansión binomial implica

\[
\boxed{\ell<2^r-r.}
\]

Para n≤5, r≤2, la desigualdad exige ℓ<2. No hay ninguna base prima posible. Esta conclusión no depende del censo de bases pequeñas.

Para n≤13 exige ℓ<58, de modo que solo pueden quedar primos≤53. Al combinarlo con el certificado archivado que excluye todas las bases 2 a 53, se obtiene n≥14. Esta última combinación depende de ese certificado previo; aquí no se reejecutó su dominio completo.

### Auditoría del argumento de dígitos

La obstrucción propuesta para bases primas es correcta. Una generalización válida es: si p/q pertenece al superviviente alto de T_B, entonces B no divide p. Si B|p, la fracción es puramente periódica porque gcd(B,q)=1, y el último dígito del período sería cero. Esto contradice que todos los desplazamientos sean mayores que 1/2.

Así, S_B nunca contrae por el índice B entero. Para B primo, S_B conserva el numerador reducido y es inyectivo en cada fibra de numerador, luego permuta cualquier conjunto finito cerrado. No hace falta fuerte conexión para esta última afirmación.

La identificación de K_3 con «racionales sin dígito cero» necesita corregirse por el intervalo abierto y la convención de expansión. Por ejemplo, 5/6=0.2(111...)_3 no tiene ceros y llega a 1/2. En la expansión greedy se requieren cifras 1,2 y excluir colas eventualmente constantes en 1. El informe de dinámica contiene las pruebas y los ejemplos exactos, incluidos transitorios admisibles para T_3.

## 4. Auditoría exhaustiva de grafos

Sobre cinco vértices hay 9.765.625 pares ordenados de funciones. Exactamente 2.543.280 son fuertemente conexos y tienen al menos un mapa no permutativo. Al conservar los colores T y S, dan 21.194 clases de isomorfismo, no unos pocos cientos.

Un censo separado del catálogo histórico aplicó el presupuesto de ciclos, la inyectividad sin defecto, la constancia de contenidos en fibras iguales, la factibilidad racional exacta de p_i<q_i<2p_i y la exclusión de colisiones.

Quedaron 32 casos orientados con una arista estricta y cuatro con dos. Los cuatro dobles se excluyen por congruencias: dos fuentes T de denominadores 2Q y 3Q y numerador común C, con destino A/Q, fuerzan BC≡2A≡3A mod Q y por tanto Q|A. La orientación S fuerza análogamente P|Q. Ambas contradicen primitividad y altura.

Los 32 casos simples pertenecen a 16 de las 20 formas históricas, con ambas orientaciones. Las otras cuatro formas ya se excluyen por colisión. Así, las cuarenta filas son un supercatálogo exhaustivo. Esto confirma la cobertura combinatoria y la unicidad de la arista estricta, sin decidir la realizabilidad de todos los casos ni la unicidad del núcleo.

Se corrigió una salvedad de enunciado: R<2^min(m_T,m_S) corresponde a ciclos mixtos. En ciclos monocromáticos R=1. El enumerador trata ambos casos correctamente.

## 5. Qué se sostiene de la heurística y qué debe corregirse

La cancelación formal H^4·H^-4 es una alerta útil. Bajo una independencia adicional, las medias de 2^ω llevarían a una tasa por capa proporcional a log^4 H y a un acumulado proporcional a log^5 H. La coprimalidad de los módulos no demuestra esa independencia, porque los módulos son funciones de las mismas incógnitas.

Se calculó el volumen ponderado de ambas cámaras. Poniendo C=cA,Q=qA,E=eA,

\[
V_j=\int_{\mathcal P_j}\frac{dc\,dq\,de}{c q(2e-j)},
\]

se obtiene

\[
V_+=\frac{\log^3 2-\log^3(4/3)}{12},\qquad
V_-=\frac{\log^3(4/3)}{12}.
\]

El modelo formal, antes de calcular un factor aritmético conjunto, da

\[
N_j(H)\approx\mathfrak S_j\left(\frac2{\pi^2}\right)^4
\frac{V_j}{5}(\log H)^5.
\]

Con S_+=1, produce aproximadamente 4,37 a H=10^6 y 33,21 a H=10^9. Para afirmar una solución y ocho o diez se necesita determinar un factor adicional cercano a 0,23–0,30 y justificar el modelo. El texto recibido no proporciona ese cálculo. Además, el testigo A=1.089.859 queda por encima de 10^6.

Una solución entera descarta una obstrucción local que prohibiera todas las soluciones del contrato. No descarta obstrucciones en subregímenes, condiciones globales de finitud ni una posible unicidad. El estado correcto de la heurística es no demostrada; no aporta una probabilidad calibrada de falsedad de la unicidad.

## 6. Correcciones de algoritmo y geometría

La escisión de Q permite generar candidatos en O(H² log H), pero no incluye automáticamente el coste de obtener D. Fijar un factor pequeño de Q deja, en general, un espacio de orden cuadrático en H. De ahí no se sigue una ejecución en horas hasta 10^10. El nuevo enumerador usa factores de cuatro expresiones lineales, de tamaño menor que 6bd, y divisores exactos para cada par b,d.

Las ocho ecuaciones bilineales completas son útiles como representación de integridad. Con factores y cofactores libres sobre Q, sin embargo, no determinan por sí solas una superficie K3. Se pueden elegir libremente los ocho factores no nulos, definir A,C,D,Q como sus productos, E=(D+jA)/2 y despejar racionalmente los ocho cofactores. Ese abierto es racional de dimensión ocho. Para estudiar una superficie de tipo K3 o de tipo general es preciso fijar primero parámetros, cocientes y una familia concreta.

Las técnicas de S-unidades requieren un conjunto de primos S fijado y condiciones efectivas verificadas. No se obtiene una cota uniforme entre perfiles invocándolas mientras el soporte primo permanece libre.

## 7. Frontera real y decisión de estrategia

La documentación recuperada ya establece MIN_1≥54 mediante certificados válidos a toda cardinalidad. También existe un testigo de cinco estados en base 88.011.536.665.779, muy por debajo de la base binaria de orden 10^30. Se reejecutaron aquí las diez aristas de ese testigo ternario. Por tanto, encontrar un segundo núcleo binario no garantiza mejorar la cota superior de MIN_5: debe calcularse y compararse su menor base CRT.

El certificado previo también reduce la búsqueda de MIN_5 por debajo de esa base a una ventana necesaria finita H≤11.750.908 y 13≤λ≤523.225 en las cámaras clasificadas. Esa ventana no se ha agotado en este trabajo. No es necesario demostrar unicidad global para decidir un mínimo dentro de una ventana que se haya demostrado exhaustiva.

El avance nuevo convierte las divisibilidades omitidas en restricciones generadoras y permite excluir pares de factores completos a todas sus alturas. La limitación restante está identificada: b y d siguen sin una cota global. El cierre de un par o una caja de factores no resuelve esa infinitud. La estrategia queda orientada hacia el control entre pares, el uso de las cotas finitas para mínimos y la búsqueda verificable de contraejemplos, conservando la unicidad intra-perfil como resultado local.

## Fuentes y reproducción

Los subdirectorios `divisor_cells`, `graphs` y `prime` conservan pruebas completas, código, resultados y procedimientos. `replay.py` reejecuta los dominios nuevos y compara sus resultados; `RUN_MANIFEST.json` registra versiones, comandos, hashes y estado. La revisión matemática y de cobertura se realizó entre tareas separadas de esta sesión; no equivale a una revisión externa por terceros.

Fuentes anteriores consultadas en el repositorio primitive-radix-mobius-dynamics:

- `research/five-state/continuation/EXCEPTIONAL_CRT_REDUCTION.md`.
- `research/five-state/continuation/SQUARE_CYCLE_PRIME_PATTERNS.md`.
- `research/five-state/continuation/ORIENTED_STATUS.csv`.
- `research/rc33/minima/RESULTS.md` y `certificate/FINITE_TRAP_PROOF_ES.md`.
- `proofs/FIVE_STATE_STRICT_EDGE_UNIQUENESS.md` y `proofs/CYCLE_REDUCTION_BUDGET.md`.
- `certificates/STATES_AND_ACTIONS.csv`.

Identidad analítica de referencia: D. Burde, notas de teoría analítica de números, sección 3.1, p. 96, https://homepage.univie.ac.at/dietrich.burde/papers/burde_27_analytic_nt_course.pdf. La serie de Dirichlet de 2^ω(n) es ζ(s)²/ζ(2s); esta identidad no prueba el conteo conjunto del núcleo.
