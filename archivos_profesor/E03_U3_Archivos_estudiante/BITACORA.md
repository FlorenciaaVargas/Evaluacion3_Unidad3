# Bitácora

## Fecha

06/12/2026

## Predicción / decisión

Se decidió trabajar mediante GitHub Codespaces debido al espacio de almacenamiento disponible en el computador.

Antes de realizar las simulaciones en ANSYS, se decidió desarrollar una referencia analítica utilizando la teoría de Euler-Bernoulli, con el objetivo de contar con resultados teóricos para comparar posteriormente con el modelo numérico.

Se esperaba obtener reacciones iguales en ambos apoyos, tracción en el centroide de la madera y compresión en el centroide del hormigón.

## Cambio

Se configuró un entorno virtual de Python y se instalaron las bibliotecas requeridas.

Se desarrollaron las funciones del archivo `src/referencia.py` para calcular el eje neutro, la rigidez a flexión, las reacciones, la flecha central y las tensiones longitudinales.

Se creó el archivo `tests/test_referencia.py` con cinco pruebas adicionales para verificar los cálculos analíticos.

Se generó el archivo `requirements-lock.txt` para registrar las versiones de las bibliotecas utilizadas.

## Prueba y evidencia

Las cinco pruebas originales del profesor se ejecutaron correctamente. Después de incorporar las pruebas analíticas, se obtuvo el resultado `10 passed in 0.19s`.

Los resultados analíticos del caso base fueron:

- Eje neutro: 250 mm.
- Rigidez a flexión: 1,7 × 10¹³ N·mm².
- Reacción en cada apoyo: 20.000 N.
- Magnitud de la flecha central: 3,829657 mm.
- Tensión en la madera: +1,470588 MPa.
- Tensión en el hormigón: −4,411765 MPa.

Los resultados coinciden con los cálculos teóricos. Queda pendiente la comparación con las simulaciones de ANSYS.

## Commit
