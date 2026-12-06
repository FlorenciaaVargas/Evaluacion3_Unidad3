## Análisis estructural de una viga bicapa mediante APDL y PyMAPDL

### Integrantes

- Violeta Ormazábal Leiva
- Florencia Vargas Garrido

Departamento de Ingeniería en Obras Civiles  
Universidad de Santiago de Chile

## 1. Descripción del proyecto

El objetivo de este trabajo es analizar el comportamiento estructural de una viga simplemente apoyada, compuesta por una capa inferior de madera y una capa superior de hormigón, sometida a una carga uniformemente distribuida.

Se desarrolla un modelo bidimensional mediante APDL y PyMAPDL, considerando un análisis de convergencia de malla y un estudio paramétrico de la carga aplicada y del módulo de elasticidad del hormigón.

Además, se utiliza la teoría de Euler-Bernoulli como referencia analítica independiente para comparar los resultados numéricos.

## 2. Datos del modelo

| Parámetro | Valor |
|---|---:|
| Longitud de la viga | 5000 mm |
| Ancho de la sección | 200 mm |
| Altura de la madera | 300 mm |
| Altura del hormigón | 100 mm |
| Módulo de elasticidad de la madera | 10000 MPa |
| Módulo de elasticidad del hormigón | 30000 MPa |
| Coeficiente de Poisson de la madera | 0.30 |
| Coeficiente de Poisson del hormigón | 0.20 |
| Carga distribuida del caso base | 8 N/mm |

Se considera un comportamiento elástico lineal, pequeñas deformaciones y adherencia perfecta entre ambos materiales. No se incluye el peso propio.

El modelo utiliza elementos PLANE182 con KEYOPT(1)=2 y KEYOPT(3)=3, considerando un estado de tensión plana con espesor de 200 mm.

El sistema de unidades utilizado es N-mm-MPa.

## 3. Requisitos para la reproducción

Para ejecutar el proyecto se requiere:

- Python 3.12.
- Git.
- Visual Studio Code o GitHub Codespaces.
- NumPy.
- Matplotlib.
- Pytest.
- PyMAPDL.
- ANSYS Mechanical APDL instalado y con licencia disponible.
- Overleaf o una distribución de LaTeX para compilar el informe.

Las versiones de las bibliotecas de Python se encuentran registradas en `requirements-lock.txt`.

El entorno de programación y las pruebas unitarias se desarrollaron utilizando GitHub Codespaces.

La instalación de PyMAPDL no incluye el motor de cálculo de ANSYS.

## 4. Estructura del proyecto

```text
Evaluacion3_Unidad3/
├── README.md
└── archivos_profesor/
    └── E03_U3_Archivos_estudiante/
        ├── apdl/
        ├── datos/
        ├── src/
        ├── tests/
        ├── salidas/
        ├── informe/
        ├── defensa/
        ├── BITACORA.md
        ├── USO_IA.md
        ├── CONTRATO_RESULTADOS.md
        ├── entrega.json
        ├── requirements.txt
        ├── requirements-lock.txt
        └── verificar_entrega.py
```

- `apdl/`: modelo base y generación de la malla en APDL.
- `datos/`: parámetros geométricos, materiales, mallas y casos de estudio.
- `src/`: modelo PyMAPDL, referencia analítica, verificaciones, postproceso y gráficos.
- `tests/`: pruebas unitarias del código.
- `salidas/`: resultados, verificaciones y registros de ejecución.
- `informe/`: fuentes LaTeX, bibliografía y figuras.
- `BITACORA.md`: registro de decisiones, cambios y pruebas realizadas.
- `USO_IA.md`: declaración del uso de inteligencia artificial.

## 5. Instalación y configuración

### 5.1. Clonar el repositorio

Desde una terminal, ejecutar:

```bash
git clone https://github.com/FlorenciaaVargas/Evaluacion3_Unidad3.git
cd Evaluacion3_Unidad3
cd archivos_profesor/E03_U3_Archivos_estudiante
```

Si se utiliza GitHub Codespaces, no es necesario volver a clonar el repositorio.

Todos los comandos siguientes deben ejecutarse desde la carpeta `E03_U3_Archivos_estudiante`.

### 5.2. Crear el entorno virtual

```bash
python -m venv .venv
```

Activar el entorno en Linux o GitHub Codespaces:

```bash
source .venv/bin/activate
```

En Windows, utilizando PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5.3. Instalar las dependencias

```bash
python -m pip install -r requirements-lock.txt
```

En caso de incompatibilidad entre plataformas, se puede utilizar:

```bash
python -m pip install -r requirements.txt
```

Si se utiliza un entorno diferente, se deben registrar las versiones instaladas.

## 6. Ejecución de las pruebas unitarias

```bash
python -m pytest -q
```

Durante el desarrollo se obtuvieron 27 pruebas unitarias aprobadas.

Estas pruebas permiten comprobar la geometría, la referencia analítica, las funciones de verificación, el postproceso y la generación de gráficos.

Las pruebas unitarias no reemplazan la ejecución del modelo en ANSYS.

## 7. Referencia analítica

La referencia analítica se desarrolla mediante la teoría de Euler-Bernoulli para una sección compuesta.

Para reproducir los cálculos del caso base:

```bash
python -c "import json; from src.referencia import seccion, referencia; p=json.load(open('datos/modelo.json')); print('Seccion:', seccion(p,p['Ec_MPa'])); print('Referencia:', referencia(p,p['q_N_mm'],p['Ec_MPa']))"
```

Los resultados analíticos obtenidos son:

| Magnitud | Resultado |
|---|---:|
| Eje neutro | 250 mm |
| Rigidez equivalente | 1.7e13 N mm² |
| Magnitud de la flecha central | 3.829657 mm |
| Reacción vertical en A | 20000 N |
| Reacción vertical en B | 20000 N |
| Tensión longitudinal en madera | 1.470588 MPa |
| Tensión longitudinal en hormigón | -4.411765 MPa |

El desplazamiento vertical central es negativo debido a que la carga actúa hacia abajo.

Estos valores corresponden a la solución analítica y no a resultados del motor de ANSYS.

## 8. Verificación previa de las cargas

```bash
python src/postproceso.py
```

Se verifica que la suma de las fuerzas nodales aplicadas corresponde a -40000 N para las tres discretizaciones del caso base.

Los resultados se guardan en:

`salidas/verificacion_previa.csv`

## 9. Ejecución del modelo numérico

### 9.1. Verificar la instalación de ANSYS

```bash
python src/verificar_instalacion.py
```

Se requiere una instalación funcional de MAPDL y una licencia disponible.

Si el ejecutable no se detecta automáticamente, se debe configurar la variable de entorno `MAPDL_EXECUTABLE` con la ruta correspondiente a la instalación local.

### 9.2. Ejecutar el modelo base APDL

```bash
python src/ejecutar_apdl_base.py
```

Este comando ejecuta el caso base correspondiente a la malla M1.

### 9.3. Estudio de convergencia

```bash
python src/estudio.py --fase convergencia
```

Se consideran las siguientes discretizaciones:

| Malla | nx | nym | nyc | Elementos |
|---|---:|---:|---:|---:|
| M1 | 40 | 6 | 2 | 320 |
| M2 | 80 | 12 | 4 | 1280 |
| M3 | 160 | 24 | 8 | 5120 |

Se comparan los desplazamientos y las tensiones obtenidas mediante las distintas mallas.

Los criterios de aceptación son:

- Error de equilibrio de reacciones: máximo 0.1 %.
- Variación del desplazamiento entre M2 y M3: máximo 2 %.
- Variación de las tensiones entre M2 y M3: máximo 5 %.

### 9.4. Estudio paramétrico

Una vez justificada la elección de la malla mediante los resultados de convergencia, ejecutar el estudio paramétrico.

Por ejemplo, si se justifica la elección de M2:

```bash
python src/estudio.py --fase parametrico --malla M2
```

Se estudian nueve combinaciones considerando:

- Cargas distribuidas: 6.4, 8.0 y 9.6 N/mm.
- Módulos de elasticidad del hormigón: 24000, 30000 y 36000 MPa.

La malla definitiva debe seleccionarse a partir de los resultados numéricos y no de forma arbitraria.

## 10. Postproceso y generación de gráficos

Los resultados numéricos se procesan mediante:

```bash
python src/postproceso.py --help
```

```bash
python src/graficos.py --help
```

Para ejecutar el postproceso completo, se deben indicar las rutas de los resultados generados por APDL, el estudio de convergencia y el estudio paramétrico.

Las verificaciones consideran:

- Resultante de las fuerzas nodales.
- Equilibrio de las reacciones.
- Comparación entre APDL y PyMAPDL.
- Convergencia de malla.
- Escalamiento lineal respecto a la carga.
- Comparación con la referencia analítica.

Los casos fallidos no se consideran resultados válidos y deben mantenerse registrados con su mensaje de error.

## 11. Compilación del informe

El informe se encuentra en la carpeta `informe/`.

Puede compilarse utilizando Overleaf, seleccionando `main.tex` como archivo principal.

También se puede compilar localmente mediante:

```bash
cd informe
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
cd ..
```

Se conserva el formato solicitado de tamaño A4, letra de 11 puntos, márgenes de 2.4 cm y un máximo de tres páginas.

## 12. Verificación de la entrega

Desde la carpeta principal de la actividad:

```bash
python verificar_entrega.py .
```

Este comando permite comprobar la presencia de los archivos solicitados para la entrega.

Para consultar el identificador de la versión del repositorio:

```bash
git rev-parse HEAD
```

## 13. Estado del desarrollo

Actualmente se cuenta con:

- Referencia analítica implementada y comprobada.
- Modelo APDL programado.
- Modelo PyMAPDL programado.
- 27 pruebas unitarias aprobadas.
- Verificación previa de las cargas nodales.
- Funciones de postproceso y generación de gráficos.
- Borrador del informe en LaTeX.

Se encuentra pendiente la ejecución efectiva del motor ANSYS, la obtención de resultados numéricos, la selección definitiva de la malla y la incorporación de los gráficos y verificaciones al informe final.

## 14. Uso de inteligencia artificial

Se utilizó ChatGPT como herramienta de apoyo para comprender la metodología, desarrollar y revisar el código, proponer pruebas unitarias y organizar la redacción del informe.

Los cálculos analíticos fueron contrastados con las expresiones teóricas y se ejecutaron pruebas unitarias en Python.

El registro detallado se encuentra en `USO_IA.md`.

## 15. Referencias

- [Documentación oficial de PyMAPDL](https://mapdl.docs.pyansys.com/)
- [Documentación de ANSYS PLANE182](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_elem/Hlp_E_PLANE182.html)

Las referencias bibliográficas del informe se encuentran en `informe/referencias.bib`.
