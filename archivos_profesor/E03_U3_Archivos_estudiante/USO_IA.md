# Declaración de uso de IA

**Herramienta utilizada:** ChatGPT.

**Finalidad del uso:** Apoyo en la configuración del entorno de trabajo online, desarrollo del código de referencia analítica y elaboración de pruebas automatizadas. Ayudar a crear el código para realizar los gráficos

**Archivos involucrados:**

- `src/referencia.py`
- `tests/test_referencia.py`
- `BITACORA.md`

**Verificación realizada:** Se ejecutó el código en GitHub Codespaces y se compararon los resultados obtenidos con los valores teóricos del caso base. Además, se ejecutaron las pruebas automatizadas, obteniendo diez pruebas aprobadas.

**Limitaciones:** Los resultados obtenidos hasta esta etapa corresponden a cálculos analíticos y no sustituyen las simulaciones de elementos finitos en ANSYS. La comparación con el modelo numérico se encuentra pendiente.

### Desarrollo de verificaciones, postproceso e informe

**Herramienta:** ChatGPT.

**Propósito:** Apoyo en la implementación de las verificaciones numéricas, procesamiento de resultados, generación de gráficos.

**Contenido incorporado:** Propuestas de código Python, pruebas unitarias, explicaciones de los criterios de convergencia y equilibrio, y borrador de la redacción del informe.

**Comprobación:** Se ejecutaron las pruebas unitarias en GitHub Codespaces, obteniendo 27 pruebas aprobadas. Se verificó la resultante de las cargas nodales y se compiló el informe en Overleaf.

**Limitaciones:** La ejecución de los modelos APDL y PyMAPDL todavía está pendiente. No se consideran los datos de prueba como resultados reales del análisis estructural.