# Las dos fibras CRT conocidas excluyen todas las potencias primas

## Alcance exacto

Se consideran exclusivamente las familias de bases que realizan los dos
portadores conocidos, con sus mapas etiquetados originales. Las bases son

    B = B0 mod M,

con B>=2 y los B0,M indicados abajo. No se afirma que estas sean todas
las realizaciones normales ni que toda potencia prima esté excluida para
cualquier otro portador.

## 1. Familia binaria

    B0=2720751096305053288157586672376,
    M =3245172386374697665101193455750.

Los módulos 19 y 277 dividen M y toda base de la fibra satisface

    B=-1 modulo 19,    B=-1 modulo 277.

El número -1 no es un cuadrado módulo 19. Por tanto B no puede ser un
cuadrado entero.

Módulo 277, 2 es un no residuo cuadrático y -1 sí es un residuo
cuadrático. Así B tampoco puede tener la forma 2z². Si z es múltiplo de
277, 2z² es cero, también incompatible con B=-1. Estas propiedades se
certifican directamente recorriendo todos los residuos de los dos módulos.

Toda potencia de 2 es un cuadrado o el doble de un cuadrado, luego ninguna
potencia de 2 pertenece a esta fibra. Además la congruencia B=0 modulo 2
es parte de la fibra. Una base prima-potencia que perteneciera a ella tendría
por tanto que ser una potencia de 2. Quedan excluidas todas.

La misma contradicción puede expresarse en exponentes: 2^e=-1 modulo 19
exige e impar; 2^e=-1 modulo 277 exige e=46 modulo 92, por tanto e par.
Los órdenes exactos son ord_19(2)=18 y ord_277(2)=92.

## 2. Familia ternaria

    B0=88011536665779,
    M =223336848698040.

Los módulos 8 y 557 dividen M y toda base de la fibra satisface

    B=3 modulo 8,    B=1 modulo 557.

Ningún cuadrado entero es 3 módulo 8. Por tanto B no puede ser cuadrado.
El número 3 es un no residuo cuadrático módulo el primo 557, mientras que
1 es cuadrado. Por ello B tampoco puede ser 3z², incluido z=0 modulo 557.
Toda potencia de 3 es un cuadrado o el triple de un cuadrado; ninguna
pertenece a la fibra. La congruencia B=0 modulo 3 excluye las potencias
de cualquier otro primo.

En exponentes, 3^e=3 modulo 8 exige e impar, mientras que
3^e=1 modulo 557 exige e múltiplo de 556 y por tanto par.

## 3. Consecuencia y frontera

Toda base de cualquiera de estas dos familias tiene por lo menos dos
divisores primos distintos. Se excluyen infinitas bases y clases cuadráticas
completas dentro de cada fibra, sin barrer exponentes ni alturas.

En consecuencia, una realización de cinco estados en una potencia prima
quedaría fuera de estas dos familias etiquetadas conocidas. Esta observación
no convierte la ausencia de tal componente en una prueba de unicidad; tampoco
excluye las otras posibles cámaras o núcleos no clasificados aritméticamente.

## 4. Certificado exacto

`verify_prime_power.py` verifica:

- que los módulos utilizados dividen los períodos;
- las cuatro congruencias de B0;
- primalidad por divisiones enteras para 19,277,557;
- ausencia del residuo objetivo en los conjuntos completos {c z² mod m};
- los órdenes multiplicativos exactos que se citan;
- el contrato dinámico original de los dos portadores conocidos.

El argumento por conjuntos completos de residuos no depende de una llamada
a un sistema de álgebra ni de la estimación numérica de un símbolo de Jacobi.
