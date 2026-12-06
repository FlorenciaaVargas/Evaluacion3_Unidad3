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


## Desarrollo del modelo PyMAPDL y verificaciones numéricas

### Predicción / decisión

Se decidió mantener la geometría y la automatización entregadas por el profesor, completando las funciones pendientes del modelo estructural. Además, se separaron las verificaciones matemáticas en un archivo independiente para facilitar su comprobación.

### Cambio

- Se completó el archivo `src/modelo.py`.
- Se creó `src/verificaciones.py`.
- Se creó `tests/test_verificaciones.py`.
- Se incorporaron funciones para comprobar el equilibrio vertical y la convergencia de mallas.

### Prueba y evidencia

Se ejecutó el comando `python -m pytest -q`, obteniendo 16 pruebas aprobadas en 1,76 segundos.

Las pruebas permitieron comprobar las funciones matemáticas mediante valores conocidos. Queda pendiente validar el modelo con el solver de ANSYS y analizar los resultados numéricos reales.

## Postproceso y comprobación de carga nodal

### Predicción / decisión

Se esperaba que la resultante de las fuerzas nodales se mantuviera constante al aumentar la cantidad de elementos de la malla.

### Cambio

Se creó el archivo `src/postproceso.py` para organizar y verificar los resultados según el contrato de entrega.

### Prueba y evidencia

Se ejecutó el postproceso preliminar y se obtuvo una resultante de −40.000 N para las tres mallas, sin diferencias respecto al valor teórico esperado.

Las tres comprobaciones fueron satisfactorias y quedaron registradas en `salidas/verificacion_previa.csv`.

Esta comprobación corresponde a la distribución matemática de las cargas. Queda pendiente verificar su aplicación efectiva en ANSYS.

## Pruebas del postproceso

### Predicción / decisión

Se decidió comprobar las funciones de comparación analítica y escalamiento lineal mediante datos sintéticos antes de utilizar el motor de ANSYS.

### Cambio

Se creó el archivo `tests/test_postproceso.py`, incorporando pruebas con resultados correctos, diferencias conocidas y ausencia de casos de referencia.

### Prueba y evidencia

Se ejecutó el comando `python -m pytest -q`, obteniendo 22 pruebas aprobadas en 0,20 segundos.

Los resultados permiten comprobar el funcionamiento de las funciones de postproceso en los escenarios evaluados. Queda pendiente su aplicación a los resultados reales de las simulaciones.

## Comparación entre APDL y PyMAPDL

### Predicción / decisión

Se espera que ambos modelos entreguen resultados similares al utilizar las mismas propiedades, condiciones de borde, cargas y discretización. Se adoptó una tolerancia porcentual del 0,1 % como criterio propio para evaluar las diferencias numéricas.

### Cambio

Se incorporó una función de comparación entre APDL y PyMAPDL, junto con tres pruebas unitarias para comprobar su funcionamiento.

### Prueba y evidencia

Se ejecutó el comando `python -m pytest -q`, obteniendo 25 pruebas aprobadas en 0,31 segundos.

Las pruebas se realizaron mediante datos sintéticos. La comparación definitiva queda pendiente de la ejecución de los modelos en ANSYS.

## Automatización de gráficos

### Predicción / decisión

Se decidió utilizar Matplotlib para generar automáticamente los gráficos de convergencia y sensibilidad, evitando la transcripción manual de los resultados.

### Cambio

Se creó el archivo `src/graficos.py`, considerando los desplazamientos verticales y las tensiones longitudinales de ambos materiales.

Se seleccionaron los formatos PNG y PDF para facilitar la incorporación de las figuras al informe desarrollado en LaTeX.

### Prueba y evidencia

Queda pendiente comprobar la ejecución completa del programa y generar las figuras definitivas a partir de los resultados reales de ANSYS.

## Pruebas de generación de gráficos

### Predicción / decisión

Se decidió comprobar la generación automática de gráficos antes de disponer de los resultados de ANSYS.

### Cambio

Se creó el archivo `tests/test_graficos.py`, incorporando dos pruebas unitarias con datos sintéticos y utilizando carpetas temporales para no alterar los resultados definitivos.

### Prueba y evidencia

Se comprobó la creación de archivos PNG y PDF para los gráficos de convergencia y sensibilidad. Los datos utilizados fueron exclusivamente de prueba y no representan resultados de la simulación estructural.

