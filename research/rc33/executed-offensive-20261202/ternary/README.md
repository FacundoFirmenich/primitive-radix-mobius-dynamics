# RC3.3: atlas ternario y auditoría del atlas binario de cuatro cartas

Este paquete conserva los nuevos resultados, las pruebas, el código y los
registros exactos finalizados. **No declara unicidad global ni un cierre de
MIN5.** Las fuentes históricas consultadas se identifican en PROVENANCE.json
mediante commits, URLs fijadas y hashes de objetos Git; su contenido no se
distribuye. Los ejecutables históricos se identifican por hash en
BINARY_PROVENANCE.json y tampoco se distribuyen.

## Resultado ternario

Para las dos cámaras normales r=3, j=1,2, incluidas las paridades mixtas,
el atlas es completo a factores canónicos b,d fijados, sin cota de altura.
Usa Q|F, D|G y un CRT con paridad para reconstruir D. La desigualdad
exacta de anchura proyectiva tiene constante 16/45 y deja, por cada
divisor Q, **como máximo dos candidatos D**; con ε≤2, como máximo uno.
La prueba completa, con el contrato original explícito, está en
TERNARY_ATLAS_PROOF_ES.md.

Los cuatro dominios finalizados son la caja b,d≤100; la franja
b≤2000,d≤50; la franja b≤50,101≤d≤2000; y d=4,2001≤b≤10000.
Se restó el solapamiento 100 × 50. La unión contiene 79.087 pares,
698.627.179 celdas, 140.052.300 ventanas, 3.167.124.903 divisores Q y
24.251.119 posiciones D. Aparece un único núcleo realizable, el conocido:
(A,C,D,Q,E)=(406,712,1265,731,557), B=88011536665779.
RESULTS.json conserva los resultados y alcances. Los JSON y JSONL de
evidence/ son los registros de ejecución finalizados, no estimaciones.
Una caja de factores no es una búsqueda exhaustiva hasta una altura.

Una poda inicial incorrecta Q>2d fue retirada. Las franjas incompletas se
detuvieron y se reiniciaron con Q>d; sólo los resultados del código
corregido integran la cobertura exportada. La prueba y el manifiesto
original registran esta corrección expresamente.

## Auditoría binaria de cuatro cartas

AUDIT_FOUR_CHARTS_ES.md contiene la derivación independiente del CRT,
las ventanas, la paridad y los filtros de gcd de la versión v4. El
dictamen es favorable para la caja 501 ejecutada. Se conserva la excepción
gcd(S,w)=3 y la posibilidad gcd(F,G)=135 en cartas mixtas.

El guard genérico de v4 permite límites demasiado grandes para sus
offsets CSR uint32: el primer límite entero inseguro es 7748. El límite 501
usa 13.491.695 entradas y no resulta afectado. V4 se conserva congelada como
fuente de la evidencia 501; no se sustituye retrospectivamente por una
versión posterior. Su código y sus registros están en four_charts/.

Las rutas originales mencionadas en el dictamen identifican la revisión
histórica. Dentro de este paquete, la copia del código revisado es
four_charts/four_chart_search_v4.cpp y los recibos de revisión están en
evidence/. No hace falta el árbol de trabajo original para verificarlos.

## Verificación portátil sin repetir los censos grandes

Desde cualquier directorio de trabajo:

    python3 -B /ruta/al/paquete/verify_export.py --output /tmp/rc33_verification.json

Sin --output se imprime el recibo JSON completo en stdout. La salida debe
ubicarse fuera del paquete, para no alterar ningún archivo manifestado.
Se usan rutas relativas a __file__ y un directorio temporal para compilar.

El verificador realiza estas comprobaciones:

1. Verifica tamaño y SHA-256 de todos los archivos de EXPORT_MANIFEST.json.
2. Compila el atlas ternario y recupera el control auténtico (b,d)=(7,4).
3. Rehace únicamente la caja pequeña b,d≤20 y compara todos sus resultados.
4. Enumera esa misma caja por el método independiente de pares completos
   de divisores de F y G, sin CRT de D, sin ventana ni filtros de soporte.
5. Comprueba las aristas con Fraction y las identidades simbólicas de 16/45.
6. Rehace la aritmética de la auditoría binaria y sus cuatro orientaciones
   auténticas; verifica el candidato final 501 y sus diez aristas.
7. Vuelve a verificar los hashes para confirmar que el paquete no cambió.

**No vuelve a ejecutar las cajas/franjas grandes ni el censo binario 501.**
La repetición completa de esos cálculos se describe en las pruebas, pero
queda fuera de verify_export.py.

Se verificó con Python 3.12.16, SymPy 1.14.0, g++ 14.2.0 y las bibliotecas
GMP/GMPXX disponibles en el entorno. BUILD_ENVIRONMENT.json registra los
datos observados. Se requieren Python, SymPy, un compilador C++17 y GMPXX;
el verificador no descarga dependencias ni usa red.

## Integridad y lectura de los registros

EXPORT_MANIFEST.json es el manifiesto de distribución. Los binarios se
recompilan en temporal y su identidad binaria no se confunde con los hashes
de los ejecutables históricos: rutas y configuración del compilador pueden
cambiar los bytes. Las pruebas comparan enteros exactos y conjuntos de
resultados. Los campos BMIN/BMAX de los registros ternarios designan el
factor b, no la base B. El tiempo de ejecución se excluye al comparar
replays, y las entradas de evidence/ se conservan sin modificación.
