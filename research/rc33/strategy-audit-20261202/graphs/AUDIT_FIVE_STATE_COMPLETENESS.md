# Auditoría independiente y exhaustiva de los grafos de cinco estados

Fecha: 2 de diciembre de 2026.

## Resultado y alcance

Se reconstruyó el espacio completo de pares ordenados de endomapas sobre cinco vértices, sin asumir las arquitecturas testigo ni el catálogo de formas del proyecto. El censo exacto contiene **21.194 clases de grafos fuertemente conexos con al menos un endomapa no permutativo**. Las reducciones aritméticas necesarias dejan 32 casos orientados con una arista estricta y cuatro casos orientados con dos. Estos últimos se excluyen por una contradicción modular explícita. Los 32 casos restantes están contenidos en las 40 filas orientadas del catálogo histórico; sus otras ocho filas se excluyen ya por colisión de estados.

Por tanto, el catálogo histórico de 40 filas es exhaustivo como supercatálogo, y la unicidad de la arista estricta queda confirmada por una enumeración independiente de todo el espacio funcional. Este resultado no decide la realizabilidad aritmética de las 32 filas restantes ni la unicidad de un núcleo ni una base mínima.

## Definiciones y relaciones exactas

Para un estado reducido x=p/q en (1/2,1), con base entera B>=2, sean

    T_B(x)={Bx},  S_B(x)=1/(1+{B/x}).

Si una arista T sale de i hacia j, su contenido es g_i=gcd(B,q_i), y

    q_i=g_i q_j,   B p_i ≡ g_i p_j  (mod q_i).

Si una arista S sale de i hacia j, su contenido es h_i=gcd(B,p_i), y

    p_i=h_i p_j,   B q_i ≡ h_i q_j  (mod p_i).

Una arista es estricta cuando su contenido supera 1. Los vértices representan fracciones distintas. La orientación de T y S se conserva en todos los censos. El intercambio formal de colores se usa exclusivamente para enlazar con el catálogo histórico; no se supone que sea una conjugación dinámica.

## 1. Censo de todos los grafos

Hay 5^10=9.765.625 pares etiquetados. El algoritmo `count_graphs.cpp` enumera todos y decide conectividad fuerte mediante cierre transitivo de matrices binarias 5x5.

| Clase | Pares etiquetados | Clases por isomorfismo, conservando T/S |
|---|---:|---:|
| Fuertemente conexos | 2.554.344 | 21.291 |
| Fuertemente conexos, ambos endomapas permutaciones | 11.064 | 97 |
| Fuertemente conexos, al menos uno no permutación | 2.543.280 | 21.194 |
| Fuertemente conexos, ambos no permutaciones | 2.194.800 | 18.290 |

El número 21.194 se obtiene tanto por Burnside como por división exacta por 120. Justificación de esta segunda vía: un automorfismo que fija un vértice fija todos los vértices alcanzables mediante palabras en T y S, y por conectividad fuerte es la identidad. Toda permutación no trivial de cinco elementos que puede actuar libremente, junto con todas sus potencias, es un ciclo de longitud cinco. Un endomapa que conmuta con un ciclo de longitud cinco es una traslación de ese ciclo y, por tanto, una permutación. Así, cuando alguno de T o S no es permutación, el grupo de automorfismos es trivial.

## 2. Presupuesto de ciclos

En todo ciclo simple **mixto** de longitud m<=5, si R es el producto de contenidos y m_T,m_S son los números de aristas de cada color,

    R < 2^min(m_T,m_S) <= 4.

La desigualdad se deduce multiplicando las relaciones exactas de numerador y denominador y usando p_i<q_i<2p_i. En un ciclo monocromático, la telescopía da exactamente R=1, por lo que todas sus aristas tienen contenido 1. En particular:

- Todo contenido estricto es 2 o 3.
- Toda arista estricta debe estar en ciclos con al menos dos aristas de cada color.
- Dos aristas estrictas no pueden compartir un ciclo simple.

`filter_graphs.cpp` enumera todos los ciclos simples coloreados de cada grafo y todas las máscaras de aristas estrictas que satisfacen estas condiciones. También impone que cada color no permutativo tenga alguna arista estricta, pues un endomapa finito sin defectos es inyectivo.

El censo deja 878 grafos que admiten alguna máscara: 700 clases de máscaras con una arista estricta y 408 con dos. No sobrevive ninguna máscara con tres o más. Un mismo grafo puede admitir varias máscaras, de ahí que 700+408 no sea 878.

## 3. Inyectividad sin defecto

Dos aristas del mismo color con contenido 1 no pueden tener el mismo destino. Para T, ambas fuentes tendrían el mismo denominador q, y la multiplicación por B sería invertible módulo q. Para S, ambas tendrían el mismo numerador p, y la multiplicación por B sería invertible módulo p; la condición p<q<2p determina un representante único de q módulo p.

Tras este filtro quedan 96 máscaras de una arista estricta y 26 de dos. Asignando los posibles factores 2 y 3 se obtienen respectivamente 192 y 104 casos orientados decorados.

## 4. Fibras, constancia del contenido y cono alto exacto

Las relaciones de conservación determinan los numeradores como p_i=a_i P_root y los denominadores como q_i=b_i Q_root, con pesos racionales positivos. Se comprueba su consistencia por propagación racional exacta.

Se aplican tres filtros necesarios adicionales:

1. **Constancia del contenido.** Si las relaciones de fibra fuerzan q_i=q_j, los contenidos T de i y j deben coincidir, porque ambos son gcd(B,q_i). Análogamente, p_i=p_j fuerza igualdad de contenidos S. Este filtro elimina en particular una arista sin defecto que desemboca en una fuente estricta del mismo color cuando ambas coordenadas primitivas relevantes son iguales.
2. **Cono alto.** Para cada estado, P_root y Q_root deben cumplir a_i P_root < b_i Q_root < 2 a_i P_root. Cada desigualdad se escribe Z_v>c Z_u, con c racional positivo. El sistema es factible exactamente cuando todo ciclo del grafo de desigualdades tiene producto de coeficientes menor que 1. `filter_cones.py` decide esta condición mediante cierre multiplicativo max-product con `fractions.Fraction`; no usa coma flotante ni un optimizador numérico.
3. **No colisión.** Si dos estados comparten ambas raíces de fibra y sus cocientes a_i/b_i son iguales, representan la misma fracción y deben excluirse.

La partición, en el orden de aplicación indicado, es:

| Número de aristas estrictas | Casos iniciales | Contenido inconsistente | Cono alto vacío | Colisión | Supervivientes |
|---|---:|---:|---:|---:|---:|
| Una | 192 | 84 | 52 | 24 | 32 |
| Dos | 104 | 72 | 24 | 4 | 4 |

Todos los cálculos de esta capa son sobre enteros o racionales exactos.

## 5. Exclusión simbólica de los cuatro casos dobles

Dos casos tienen dos aristas estrictas T hacia el mismo destino A/Q; sus fuentes son C/(2Q) y C/(3Q), en uno u otro orden. Las congruencias de transición dan

    BC ≡ 2A (mod Q),  BC ≡ 3A (mod Q).

Luego Q divide A. La reducción de A/Q obliga a Q=1, imposible en (1/2,1).

Los otros dos casos tienen dos aristas estrictas S hacia el mismo destino P/Q; sus fuentes son 2P/C y 3P/C, en uno u otro orden. Ahora

    BC ≡ 2Q (mod P),  BC ≡ 3Q (mod P).

Luego P divide Q. La reducción de P/Q obliga a P=1, también imposible: ningún entero Q satisface 1/2<1/Q<1.

Se excluyen ambas orientaciones directamente; no hace falta postular una dualidad dinámica T/S.

## 6. Cruce con el catálogo existente

`crosswalk.py` compara los 32 supervivientes simples, mediante las 120 permutaciones de vértices y el intercambio formal de colores, con `ROUND015_CLASS_TO_NORMAL_FORM.csv`. Todos aparecen en 16 de las 20 formas históricas; cada una conserva las dos orientaciones en el censo independiente.

Las formas DF015-0013 y DF015-0019 fuerzan la coincidencia de los estados 2 y 3 en su representante archivado. Las formas DF015-0014 y DF015-0020 fuerzan la coincidencia de los estados 3 y 4. Estas cuatro formas, en ambas orientaciones, explican las ocho filas adicionales del supercatálogo de 40.

Los cuatro supervivientes dobles coinciden con los dos certificados históricos de doble T y sus orientaciones intercambiadas; la sección anterior ofrece sus pruebas explícitas.

## Reproducción

Desde este directorio:

    g++ -O3 -std=c++17 count_graphs.cpp -o count_graphs
    ./count_graphs
    g++ -O3 -std=c++17 filter_graphs.cpp -o filter_graphs
    ./filter_graphs
    python filter_cones.py
    python crosswalk.py

El censo y el filtro C++ tardaron aproximadamente uno a dos segundos cada uno en el entorno de ejecución disponible. Es una medición de esta ejecución, no una garantía de rendimiento en otro equipo.

Archivos de salida: `canonical_cycle_injective.txt`, `high_cone_counts.json`, `high_cone_survivors.json`, `independent_catalogue_crosswalk.json`. Los CSV históricos incluidos son copias de fuente y se usan solo después de completar la enumeración independiente; el conteo y las exclusiones no dependen de ellos.

## Procedencia documental

Repositorio consultado: https://github.com/FacundoFirmenich/primitive-radix-mobius-dynamics

Commit de referencia consultado: f74ccaebc1840c4d9d0393e467f3fbfb6fec28a0.

- `proofs/FIVE_STATE_STRICT_EDGE_UNIQUENESS.md` documenta la certificación histórica basada en 840 perfiles y la partición 728+56+50+6.
- `research/five-state/continuation/ROUND015_CLASS_TO_NORMAL_FORM.csv`, blob f7ed9272fbe850d3fd59df680046cfb36e4da59c, contiene el catálogo de 20 formas.
- `research/five-state/certificates/ARITHMETIC_EXCLUSIONS_6.csv`, blob 1600d6514fd4bc7dce787c3aa818effb2c2fa827, contiene las seis exclusiones terminales históricas.
- `research/five-state/continuation/ORIENTED_STATUS.csv` contiene 40 filas: 37 excluidas, 2 realizadas y 1 abierta en el snapshot consultado. La presente auditoría no modifica esos estados de realizabilidad ni declara resuelta la fila abierta.

## Consecuencia estratégica

La enumeración global de grafos y la exclusión de múltiples contracciones ya no constituyen una incertidumbre sin revisar: han recibido un replay independiente completo. El trabajo restante sobre MIN_5 debe concentrarse en los sistemas aritméticos que sobreviven dentro del catálogo, y en la comparación exacta de sus clases CRT de bases; recomenzar una clasificación abstracta de grafos no es la siguiente frontera científica.
