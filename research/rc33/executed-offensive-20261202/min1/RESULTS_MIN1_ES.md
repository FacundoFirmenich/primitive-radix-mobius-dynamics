# MIN1: censo completo 207–260, expansión común y falsación de cardinalidad libre

## Resultado certificado

Se excluyen todas las bases 207..260 para componentes altas, finitas, cerradas,
fuertemente conexas y no permutacionales, sin cota de altura ni de cardinalidad.
Importando el prefijo canónico B<=206, queda **MIN1>=261**. No se afirma
existencia en 261 ni se determina el mínimo absoluto.

Se completaron 54 enumeraciones racionales GMP. La profundidad máxima fue 4
y el mayor nivel tuvo 2077539 celdas abiertas. En 20 bases quedó algún
superviviente común; todas sus SCC terminales fueron permutacionales, con
tamaño máximo 2. La lista completa, cada historia de refinamiento,
los núcleos finales y sus fracciones exactas figuran en los resultados.

## Aporte analítico

En la coordenada z=log x, ambas ramas altas expanden uniformemente:
para y=T_B(x), la derivada logarítmica es Bx/y>B/2; para y=S_B(x), es
By/x>B/2. Vale para toda base entera B>=3. En consecuencia, basta que cada
celda viva tenga alguna letra con único sucesor vivo; la elección puede
variar entre celdas. El superviviente común tiene entonces a lo sumo un
punto por celda. Al ser finito y T-cerrado, es enteramente racional.

Los ciclos del selector se resuelven por ecuaciones Möbius cuadráticas
exactas, y el mayor subconjunto de candidatos cerrado bajo ambas letras
es exactamente el superviviente común. La prueba completa, incluidas las
aristas espurias, las fronteras abiertas y el descarte de raíces irracionales,
está en PROOF_MIXED_LOG_ES.md. El selector mixto no es necesario para los
números de este prefijo: sus núcleos finales ya permiten elegir T en todas
las celdas. Se verificó un ciclo realmente mixto T,S,T,S sobre el testigo
canónico de cinco estados para comprobar el mecanismo cuadrático.

## Búsquedas positivas completadas

Se exploraron todas las 20000 bases 261..20260 con todos los denominadores
reducidos <=2000 y sin fijar cardinalidad. Se clasificaron 67478217 incidencias
de racionales supervivientes de T. No apareció una SCC no permutacional.
En 56 bases compuestas seleccionadas 270..2310 se amplió la cota a 20000,
también sin testigos. Estos resultados no excluyen globalmente esas bases.

Se probaron además 3861 bases menores que 88011536665779, liberando uno o
dos bloques primarios de su período CRT, con denominadores<=4000. Ninguna
produjo un testigo dentro de esa cota. Las bases van de 21095591859 a
87785715787419. Se intentó insertar una contracción en 79 SCC permutacionales
genuinas: las 52 puertas geométricas consideradas no produjeron un CRT
realizable bajo las condiciones suficientes de esa construcción.

El buscador alternativo recuperó el testigo conocido en B=88011536665779:
{406/557,406/731,712/731,1218/1265,712/1265}. Sus diez aristas se verificaron
con Fraction; T es permutación y S no lo es. Es un control positivo, no un
nuevo hallazgo ni una mejora de la cota superior.

## Qué comprueba cada control

1. mixed_scan.cpp realiza el refinamiento completo desde H, la poda del
   grafo y el criterio de terminación en cada base 207..260.
2. verify_mixed_core.py verifica con Fraction la geometría del núcleo
   informado, todos sus candidatos racionales, el cierre y las SCC.
   No reconstruye las celdas descartadas del censo completo.
3. En B207 se repitió el censo con la poda síncrona alternativa; la salida
   fue idéntica byte por byte. Ambas variantes comparten el enumerador
   de intervalos y aristas, por lo que no son dos pruebas totalmente
   independientes.
4. El control B54 reconstruye toda la partición con un motor independiente
   por puntos de corte. Es una comprobación del método, no nueva cobertura:
   B54 pertenecía ya al prefijo canónico importado. La exportación pública
   comparte auxiliares racionales; no afirma independencia total de código.
5. El censo de denominadores acotados se contrastó con una enumeración
   independiente de toda la cuadrícula racional en seis bases con Q=200.
   Este control tampoco convierte los barridos acotados en exclusiones
   a toda altura.

## Reproducción

Compilar `g++ -O3 -std=c++17 mixed_scan.cpp -lgmpxx -lgmp -o mixed_scan`.
Ejecutar el enumerador para una base con `./mixed_scan 207 > fresh.txt` y
verificarlo con `python3 verify_mixed_core.py --base 207 --input fresh.txt --output fresh.json`.
El lanzador run_mixed_range.py automatiza rangos y sólo escribe un resultado
PASS después de una enumeración completa con retorno 0 y su verificación.

Para el censo acotado: `g++ -O3 -std=c++17 bounded_scc.cpp -o bounded_scc`;
`./bounded_scc --range 2000 261 20260`.
Las fórmulas, el argumento inductivo de exhaustividad y los límites están
en PROOF_BOUNDED_SCC_ES.md. Los tiempos pueden variar; los conjuntos de
fracciones y las clasificaciones son exactos.

## Límites

El cierre absoluto de MIN1 sigue pendiente: falta determinar el mínimo dentro
de [261,88011536665779], y una cota de denominadores no sustituye una
exclusión global. Tampoco se ha demostrado una reducción de toda componente a cinco
estados. No se obtiene aquí un nuevo resultado de MIN5, ni unicidad global
del núcleo binario. El manifiesto excluye los barridos antiguos cancelados
55..100 y 187; ningún resultado de ellos se incorpora al prefijo nuevo.
