# Revisión independiente del teorema de finitud en curvas

## Documento revisado y dictamen

Se revisó la prueba íntegra `../polynomial/CURVE_FINITENESS_ES.md`.
SHA-256 de la versión revisada:

    e6127cb3ab88d37694d9f4d7f6d8d173e07634b926148dae86a468230925b105

Dictamen: **favorable para el enunciado de finitud sobre cada curva
algebraica proyectiva fija**, bajo las cuatro coprimalidades cruzadas,
las cuatro puertas y la jaula bilateral con constante fija eta>0.

La revisión es matemática; no es una formalización Lean ni una búsqueda
de todos los puntos enteros. Las dependencias estándar de alturas y
reciprocidad se usan con sus hipótesis explícitas en el documento fuente.

## Puntos críticos contrastados

1. **Contenido de las coordenadas.** La coprimalidad cruzada implica
   gcd(A,C,D,Q)=1. Añadir los cuatro cocientes enteros mantiene contenido1.
   Por eso ambas alturas proyectivas coinciden con el logaritmo del máximo
   de los valores absolutos de sus listas enteras. No se pierde un factor
   de contenido dependiente del punto.
2. **Control arquimediano uniforme.** La jaula garantiza min x_i>=eta H.
   Cada cociente de puerta tiene valor absoluto como máximo
   (1+r²)H/eta. Así h(Psi(x))−h(x) es acotado por una constante fija.
3. **Parejas que no son cruzadas.** Las puertas y la coprimalidad cruzada
   implican gcd(A,C)|r²−1 y gcd(D,Q)|r²−1. Esto justifica controlar las
   alturas de las seis proyecciones a parejas, incluso con paridad mixta.
4. **Retirada del divisor común H_ij.** Las dos secciones de L, después
   de retirar el mínimo de sus divisores de ceros, generan L(−H_ij)
   sin puntos base. Esto incluye la proyección constante. Functorialidad
   y aditividad identifican la diferencia de alturas con h_Hij+O(1).
5. **Divisor polar E.** Los cuatro cocientes son secciones meromorfas
   de L, no funciones elegidas con una trivialización global inexistente.
   El máximo de los polos produce E>=0. Fuera de E, las secciones
   originales generan L. En un punto de E, algún cociente alcanza el
   orden máximo de polo y su sección en L(E) es no nula. Por tanto las
   ocho secciones generan efectivamente L(E) sin puntos base.
6. **Northcott.** Si H_ij o E es no nulo, es un divisor efectivo de grado
   positivo en la curva suave proyectiva; por ello es amplio. Su altura
   está acotada en los candidatos, cuyos grados sobre Q son1 fuera de
   los puntos singulares retirados. Northcott da finitud en esos casos.
7. **Caso restante.** Si todos los H_ij y E son cero, los cuatro divisores
   de coordenadas son disjuntos, cada uno de grado d=deg L>0. Los cocientes
   regulares fuerzan exactamente los valores ±r y ±1 indicados. La
   reciprocidad de Weil para f=C/A,g=D/Q tiene soportes disjuntos; contar
   todas las multiplicidades da r^(2d)=±1, imposible para r>=2.
8. **Curvas singulares o reducibles.** La normalización sólo retira un
   número finito de puntos singulares; los puntos racionales suaves se
   levantan racionalmente. La reducción a componentes geométricamente
   integrales no introduce una familia infinita oculta de puntos.

## Alcance que debe conservarse

La demostración establece finitud para cualquier curva fija, de cualquier
grado o género. Cubre curvas racionales, elípticas y de Pell; también
familias racionales uniparamétricas después de primitivizar sus valores.

No establece una cota numérica uniforme sobre todas las curvas. Las
constantes de comparación de alturas dependen de la curva y de sus
aplicaciones. Tampoco establece finitud global, unicidad, un mínimo de
base ni no densidad de Zariski en dimensión2 o3.

Si el conjunto total fuera infinito, la conclusión legítima es que su
clausura de Zariski tiene dimensión al menos2. La unión de todas las
curvas racionales no es una unión finita y no permite concluir lo contrario.

La prueba polinómica por cuatro resultantes de este mismo directorio
proporciona una derivación independiente del caso funcional de igual
grado. Retiene coeficientes líderes y multiplicidades y obtiene
r^(4n)=1; no se usó como sustituto de los pasos de alturas sobre curvas.
