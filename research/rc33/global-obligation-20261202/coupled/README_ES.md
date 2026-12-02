# Matriz simultánea de las cuatro escisiones

Leer `SIMULTANEOUS_SMITH_AND_GROWTH_ES.md` para los teoremas uniformes y sus
límites. La forma de Smith esdiag(1,1,δ,0), conδ divisor del3 o5 que determina
la orientación. La adjugada produce un núcleo izquierdo primitivo con
paridad y coprimalidades explícitas; todas las ternas de filas son
independientes en la jaula y dan nuevas cotas de crecimiento de factores.

No hay cota superior global ni descenso válido deducido de estas identidades.
El intento de transponer la matriz se registra con sus fallos exactos.

Reproducción desde cualquier directorio, sin cambiar archivos de entrada:

```bash
python3 -B /ruta/a/verify_coupled.py --output /tmp/rc33-coupled-verification.json
```

Se requiere Python3 y SymPy. `run_checks.py` regenera los resultados y su
manifiesto dentro de este directorio; conviene ejecutarlo en una copia si
se quiere conservar intacta la evidencia original. Los controles incluyen
4592 matrices de un dominio pequeño explícito,16 orientaciones del testigo,
identidades simbólicas y64 intentos duales. No son un censo global de núcleos.
