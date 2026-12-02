# Asistencia Ágil: más tiempo para enseñar

Ejemplo docente de Emprendimiento e Innovación, grado 10. Autor: docente de seminario. Grupo: **Ejemplo docente**. Actualizado el **2 de diciembre de 2026**.

## Abrir el proyecto

Abrir `index.html` en el navegador. Descargar o copiar **toda esta carpeta**, conservando su estructura. Las descargas, estilos y recursos de lectura son locales; no requieren servidor, cuentas, bibliotecas remotas ni el resto del repositorio. La bibliografía enlaza publicaciones externas y requiere conexión para consultarlas. Para una revisión por HTTP: `python -m http.server 8765 --directory seminars/src/pages/teacher_project` desde la raíz del repositorio y abrir `http://127.0.0.1:8765/`.

La página sigue tipografía, azul de grado 10, tarjetas y tablas del sitio existente con CSS local. Explica el reto, los contenidos evaluados, las escalas, los procedimientos y los requisitos de entrega sin códigos internos ni consultas obligatorias a otros documentos. Las tablas se apilan con sus encabezados en móvil; cinco apartados desplegables reúnen las explicaciones más extensas. No añade framework, integración de hardware, reconocimiento facial ni captura de datos. No se publicó ni se conectó a sistemas escolares.

## Entregables

- `evidencias/periodo-1/trabajo-acumulado.tex` y `.pdf`: síntesis pedagógica de siete páginas, periodo 1 C1–C10.
- `evidencias/periodo-1/anexos/`: seis mediciones **simuladas** CSV, resultados JSON, diccionario y procedencia; instrumento **vacío** PDF/LaTeX y CSV de encabezados.
- `evidencias/propuesta/propuesta-asistencia.tex` y `.pdf`: comparación, estudio de tiempos, funcionamiento conceptual, privacidad, costos y plan de prueba sin ejecutar. `fuentes.html` registra consultas y límites de acceso.
- `evidencias/periodo-2/ejemplos/`: dos guías **digitales simuladas**, PDF/LaTeX; Excel de demostración y JSON con sus doce registros ficticios.
- `evidencias/periodo-2/plantillas/`: copias sin modificar de las dos fuentes institucionales y de la plantilla XLSX, separadas de los ejemplos.
- `evidencias/presentacion/asistencia-agil.tex` y `.pdf`: **presentación docente nueva**, tres diapositivas: problema, cámara y NFC.
- `assets/`: preámbulo local, CSS, constructores y verificadores. `assets/verificacion/` contiene resultados y vistas de revisión.

Todos los productos académicos y anexos se localizan desde `index.html`. No hay enlaces vacíos ni botones para archivos pendientes.

## Qué es real, simulado, propuesto o pendiente

**Experiencia suministrada:** el docente relata interrupciones y atención administrativa al registrar asistencia. No suministró cronometrajes.

**Documentación externa:** publicaciones oficiales y técnicas. No demuestran eficacia escolar ni compatibilidad del carné. Las limitaciones de acceso íntegro a algunas páginas y la discrepancia de precio indexado se declaran en `fuentes.html`; no son cotizaciones instaladas.

**Simulación:** seis sesiones de 30 estudiantes y 50 minutos, sin fechas de observación; identificadores de proyectos SIM y perfiles FIC en coevaluación; todas las letras y retroalimentaciones de las guías. Se crearon para enseñar el método. No se presentan como respuestas reales, escaneos ni transcripción auténtica. Los SIM de mediciones son sesiones; los SIM de guías son proyectos de otro conjunto.

**Propuesto:** recorrido de usuario, preguntas sin respuestas, matriz, reglas de operación, fases, responsabilidades por rol y condiciones de éxito. No hubo entrevistas, colaboradores, sesiones de trabajo ni piloto real.

**Pendiente:** mediciones auténticas, experiencia de estudiantes y administración, procedimientos institucionales, tecnología y permisos de carnés, cotización instalada, base jurídica y autorización institucional aplicables. No existe un sistema de asistencia validado. La búsqueda incluyó texto extraído de los 45 PDF accesibles del área de seminarios; las coincidencias de asistencia fueron ejemplos instructivos de C2. `assets/revisar_fuentes.py` reproduce esa búsqueda cuando está disponible el repositorio completo, sin copiar datos al ejemplo.

## Excepciones solo para el ejemplo docente

> Ejemplo docente: el documento del periodo 1 es una síntesis pedagógica. Los estudiantes deben conservar y entregar su trabajo original completo y sus anexos, según la guía.

Las guías docentes incluyen: **«Ejemplo digital simulado; no es un escaneo de una guía real.»** Los estudiantes deben entregar sus dos guías auténticas diligenciadas y escaneadas, además del Excel fiel a la segunda. Esta plantilla XLSX se pobló con datos de demostración, no con originales auténticos. Las filas 14–133 no tienen registro de demostración. Los integrantes 2 y 3 no aplican a perfiles ficticios individuales. No se usaron E/P/A/N para representar datos faltantes.

La presentación es nueva; el estudiante debe enlazar la que realmente utilizó. La autoría única adapta los requisitos de colaboración con transparencia: no demuestra las ideas colaborativas ni acuerdos reales exigidos a un equipo. No se modificó la actividad institucional.

## Reconstruir

Requisitos: Python 3, TeX Live con `pdflatex`, Babel español, Latin Modern, microtype, geometry, tabularx, booktabs, enumitem, xcolor, tcolorbox, TikZ, fancyhdr, hyperref y Beamer. Todo el texto docente y los recursos LaTeX están dentro de la carpeta.

Desde la raíz de este proyecto:

```text
python assets/generar_anexos.py
python assets/compilar.py
```

El primer comando vuelve a generar los datos ficticios y las guías desde las copias locales. Si falta alguna copia institucional, intenta recuperarla de la ruta del repositorio; con las copias entregadas no necesita ese acceso. El segundo compila dos veces cada uno de los seis documentos desde su directorio. También se puede ejecutar `pdflatex -interaction=nonstopmode -halt-on-error archivo.tex` dos veces dentro de la carpeta de cada fuente.

Las fuentes institucionales sin modificar conservadas en `plantillas/` requieren el preámbulo original del repositorio para recompilarse. **No se usan para compilar las fuentes docentes:** las guías simuladas tienen preámbulo autónomo y los otros documentos usan `assets/documento.tex`.

Para reconstruir el Excel, usar Node.js con `@oai/artifact-tool` del entorno de documentos de Codex:

```text
node assets/crear_excel.mjs
```

Si la biblioteca no está en la resolución local de módulos, definir `ARTIFACT_RUNTIME_ROOT` con la carpeta Node del runtime de documentos, que contiene `node_modules`. No es una dependencia del sitio web. El constructor importa la plantilla, rellena las celdas y conserva hojas, tablas, validación E/P/A/N, encabezados y campos. Agrega avisos solo en las tres filas vacías finales de Instrucciones. Preserva 132 espacios de evaluación y solo completa doce. Renderiza las tres hojas y reabre el XLSX para comprobar los datos.

El constructor aplica la configuración de cálculo con `assets/ajustar_calculo.py`, que usa únicamente la biblioteca estándar de Python y modifica el atributo de cálculo del paquete XLSX, sin cambiar celdas ni estilos.

Para validación estática: Python con `pypdf` y `openpyxl` (este último se usa solo para lectura/verificación), luego `python assets/verificar.py`. Para renderizar todos los PDF: Poppler (`pdftoppm`) y Pillow, luego `python assets/renderizar.py`. Para prueba de navegador: Node, Playwright y Chrome; ejecutar `node assets/verificar_web.mjs`. Por defecto prueba la apertura local. Para probar HTTP con un servidor disponible, definir `PROJECT_URL=http://127.0.0.1:8765/`. La variable `ARTIFACT_RUNTIME_ROOT` también permite localizar Playwright en el runtime; `CHROME_PATH` permite indicar otro Chrome. Ningún constructor necesita credenciales escolares.

## Antes de un piloto real

Reemplazar las simulaciones en un espacio **separado y restringido**, conservando este ejemplo intacto. Recoger observaciones autorizadas con intervalos, corregir hallazgos y medir exactitud frente a una referencia independiente, además de esperas y esfuerzo por rol. Acordar umbrales antes de puntuar, completar bandas de comparación y obtener costos instalados. Revisar actualidad normativa, finalidad, base aplicable, protección de menores, acceso, conservación, borrado y alternativa manual. La compatibilidad del lector no se deduce de la apariencia del carné.

La dirección provisional es medir y ensayar una rutina preparada sin biometría. NFC requiere comprobación documental y técnica antes de considerarse; la cámara exige justificar especialmente el tratamiento biométrico. **El ejemplo educativo está completo; la solución operativa está sin validar.**

## Verificaciones

Consultar `assets/verificacion/resultados.json` para las comprobaciones de los documentos y `web.json` para la revisión actual de la página. En la creación de los materiales, los PDF se compilaron y revisaron visualmente página por página; el Excel se reabrió y se comparó con la segunda guía y se inspeccionaron sus tres hojas mediante el motor de hojas de cálculo, sin afirmar apertura en la aplicación Microsoft Excel. La actualización de textos de la página no modifica esos documentos.

La página actual se comprobó en Chrome a 1440 × 1000, 768 × 1024, 390 × 844 y 320 × 740. Se verificaron apertura local, salto al contenido, los seis enlaces de navegación, los cinco apartados desplegables con ratón y teclado, 35 recursos locales, identificadores y referencias accesibles, y ausencia de códigos internos en textos y etiquetas. No se detectaron desbordamientos con los apartados abiertos ni cerrados. Se revisaron visualmente las capturas de escritorio y móvil; para las capturas móviles de gran altura el verificador une vistas de la ventana, evitando el límite de textura del navegador.

También se comprobó el acceso por HTTP con un servidor temporal limitado a los archivos del proyecto y a la dirección local: los 35 recursos respondieron correctamente y las 24 descargas coincidieron byte por byte con sus archivos. El servidor se cerró al terminar. Los primeros intentos encontraron restricciones de red; la prueba final se ejecutó con servidor y navegador en el mismo entorno autorizado. La comprobación no certifica compatibilidad de hardware, eficacia ni cumplimiento de un tratamiento real.
