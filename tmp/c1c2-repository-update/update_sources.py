from pathlib import Path

root = Path(__file__).resolve().parents[2]
tex = root / 'book/seminars/term_2/C1C2-Activity.tex'
original = tex.read_text(encoding='utf-8')
prefix = original[:original.index('\\hypersetup{pdftitle=')]
body = r'''\hypersetup{pdftitle={Creen con IA el repositorio del seminario},pdfsubject={Emprendimiento e Innovación, Grado 10, Periodo 2}}

\begin{document}
\begin{center}
{\Large\bfseries\color{HeadingColor} Creen con IA el repositorio del seminario\par}
\vspace{3pt}
Emprendimiento e Innovación \enspace|\enspace Grado 10 \enspace|\enspace Periodo 2
\end{center}

\section*{Propósito y criterios C1--C2}
\textbf{C1.} Propone alternativas de solución variadas frente al reto de innovación definido.\\
\textbf{C2.} Selecciona una solución según valor para el usuario, viabilidad y coherencia con el problema.

\textbf{Las dos primeras sesiones y la presentación del proyecto ya se realizaron.} Ahora creen, con ayuda de inteligencia artificial, un repositorio compartido para conservar el trabajo del seminario y organicen sus evidencias de C1 y C2 mediante una página \texttt{index.html}. Reúnan cuatro componentes: trabajo acumulado del periodo 1; escaneos completos de las dos guías diligenciadas; segunda guía también en Excel con la plantilla del docente; e hipervínculo a la presentación utilizada. El contenido académico debe proceder del trabajo real del equipo. \instruction{No deben rehacer las presentaciones, repetir las guías ni elaborar una investigación nueva.}

\section*{Materiales institucionales de consulta}
\guidelink{https://nolopez338.github.io/global_economics/seminars/src/G10_T2.html\#actividad-c1-c2}{Abrir la página del periodo 2: actividad C1--C2}. Esta página institucional proporciona instrucciones y plantillas; el repositorio de su equipo reunirá las evidencias entregadas.
\begin{itemize}
\item \guidelink{https://nolopez338.github.io/global_economics/book/seminars/term_2/checklist_evaluativo_feria.pdf}{Primera guía de coevaluación (PDF): sesión 1}, realizada en grupos mixtos.
\item \guidelink{https://nolopez338.github.io/global_economics/book/seminars/term_2/checklist_evaluativo_feria2.pdf}{Segunda guía de coevaluación (PDF): sesión 2}, realizada dentro del grupo de seminario.
\item \guidelink{https://nolopez338.github.io/global_economics/book/seminars/term_2/registro_coevaluacion_feria2.xlsx}{Descargar la plantilla Excel de la segunda guía (.xlsx)}.
\item \guidelink{https://nolopez338.github.io/global_economics/seminars/src/term_2/first_class.html}{Consultar las instrucciones de la primera sesión}; \guidelink{https://nolopez338.github.io/global_economics/book/seminars/term_1/second_learning_evidence/seminars_summary.pdf}{consultar el resumen institucional de proyectos del periodo 1} y \guidelink{https://nolopez338.github.io/global_economics/book/seminars/term_1/second_learning_evidence/seminars_summary_table.pdf}{abrir la tabla institucional de resúmenes (PDF)}. Sirven como contexto: no son entregables adicionales ni sustituyen el trabajo acumulado de su equipo.
\end{itemize}

\section*{1. Creen un único repositorio compartido}
Elijan un nombre que permita identificar el proyecto y el grupo. Usen ese único repositorio para empezar a conservar y organizar la información de su proyecto durante el seminario. Den al docente acceso de consulta al repositorio y a todas sus evidencias.

\textbf{Requisitos obligatorios:} coloquen un archivo llamado exactamente \texttt{index.html} en la raíz; separen el trabajo del periodo 1, las guías escaneadas y el Excel mediante carpetas; y \textbf{carguen efectivamente los documentos}. Mencionar sus nombres en la página no equivale a entregarlos.

\textbf{Ejemplo mínimo de organización:}
\begin{verbatim}
index.html
evidencias/
  periodo-1/
    trabajo-acumulado.pdf
  periodo-2/
    guia-1-sesion-1.pdf
    guia-2-sesion-2.pdf
    guia-2-registro.xlsx
\end{verbatim}
Los nombres son una convención sugerida, salvo \texttt{index.html}, cuyo nombre y ubicación son obligatorios. Separen los materiales por periodo como en el ejemplo; pueden usar subcarpetas para los escaneos y el Excel. Usen nombres descriptivos, preferiblemente sin espacios ni tildes, y hagan que coincidan \textbf{exactamente} con los enlaces, incluidas mayúsculas y extensiones. Si el trabajo acumulado tiene varios archivos o anexos, consérvenlos y enlácenlos todos: el ejemplo no limita la entrega a un documento.

\newpage
\section*{2. Organicen la página principal: index.html}
Creen una página funcional, legible y organizada que opere como \textbf{índice de evidencias}. Incluyan obligatoriamente:
\begin{itemize}
\item Nombre del proyecto, nombre o número del grupo de seminario, curso e integrantes.
\item Una descripción breve del proyecto basada en su trabajo existente.
\item Una sección titulada \textbf{«Trabajo acumulado del periodo 1»}.
\item Una sección titulada \textbf{«Periodo 2: evidencias de C1 y C2»}, con las dos guías, el Excel y la presentación claramente identificados.
\item La fecha de la última actualización.
\end{itemize}
Para \textbf{cada evidencia}, muestren su título, una descripción breve de su contenido, la sesión o periodo al que corresponde y un enlace descriptivo para abrirla o descargarla. Usen, por ejemplo, «Abrir guía 1 escaneada», «Descargar guía 2 en Excel» o «Ver presentación del proyecto», junto con el título correspondiente. No usen enlaces genéricos como «clic aquí» que impidan identificar el documento.

El docente debe poder localizar \textbf{todos los productos solicitados desde \texttt{index.html}}, incluidos los anexos, sin recorrer manualmente las carpetas. Los enlaces deben conducir a los archivos reales o, en el caso de la presentación, al recurso específico utilizado.

\section*{3. Carguen el trabajo acumulado del periodo 1}
Carguen la versión más completa de su trabajo del primer periodo, con sus anexos y respaldos existentes. Si lo elaboraron en LaTeX, incluyan el \textbf{PDF de lectura} y conserven los \textbf{archivos fuente y los recursos necesarios para editarlo}; enlácenlos también desde la página.

No reemplacen el trabajo acumulado por un resumen nuevo ni borren las evidencias originales. Identifiquen en la página qué documento o conjunto de documentos reúne el trabajo y dónde se consultan sus anexos. Los resúmenes institucionales enlazados como consulta no sustituyen esta entrega propia.

\section*{4. Carguen dos guías diligenciadas y escaneadas}
Entreguen \textbf{dos PDF separados}: uno para la guía de la primera sesión y otro para la guía de la segunda sesión. No basta con enlazar los formatos originales sin diligenciar. Cada PDF debe:
\begin{itemize}
\item Contener todas las páginas diligenciadas, incluidas las caras posteriores cuando tengan respuestas, en el orden original.
\item Mostrar texto y escritura legibles, con la orientación correcta y sin bordes cortados, sombras o desenfoque que impidan leer.
\item Permitir identificar el grupo y la sesión a la que corresponde.
\end{itemize}
Si una guía produjo varias hojas o registros, inclúyanlos todos en el PDF correspondiente. Comprueben las páginas una por una antes de cargarlas y enlácenlas desde la sección del periodo 2. \instruction{Una transcripción digital no sustituye los escaneos del trabajo realizado.}

\section*{5. Transcriban la segunda guía en la plantilla Excel}
Descarguen o copien la plantilla \texttt{registro\_coevaluacion\_feria2.xlsx} enlazada en los materiales y trabajen sobre ella. Corresponde a la segunda guía: contiene las hojas \textbf{Instrucciones}, \textbf{Grupos} y \textbf{Coevaluaciones}; las cuatro preguntas, la fortaleza y la mejora concreta corresponden al formato de la sesión 2.
\begin{enumerate}
\item Conserven sus hojas, encabezados, campos y estructura. Lean las instrucciones de la plantilla antes de transcribir.
\item En \textbf{Grupos}, identifiquen los proyectos evaluados y completen los campos previstos de nombre del proyecto e integrantes con la información disponible. En \textbf{Coevaluaciones}, registren el grupo evaluador y el grupo evaluado y transcriban fielmente todos los registros de la segunda guía diligenciada: una fila por evaluación, con las respuestas de las cuatro preguntas, la fortaleza y la mejora concreta.
\end{enumerate}

\newpage
\begin{enumerate}[start=3]
\item Mantengan correspondencia entre el Excel y el escaneo. No inventen respuestas ni completen valoraciones con IA. Conserven el significado de la escala: \textbf{E = Se evidencia; P = Parcialmente; A = Aún no se evidencia; N = No se observa}.
\item Si falta un dato en el original, dejen la celda correspondiente en blanco y señalen explícitamente en la descripción de esta evidencia en \texttt{index.html} qué registro y campo están «sin dato en el original». No usen E, P, A o N para indicar ausencia de datos ni completen datos no documentados de otros grupos.
\item Guarden y carguen el archivo en formato \textbf{.xlsx}, en su carpeta correspondiente, y añadan un enlace de descarga desde \texttt{index.html}.
\end{enumerate}
El Excel \textbf{complementa el escaneo de la segunda guía: ambos son obligatorios}. Una captura de pantalla, un PDF o una tabla en HTML no sustituyen el archivo \texttt{.xlsx}.

\section*{6. Enlacen la presentación que utilizaron}
Incluyan un \textbf{enlace directo a la presentación específica que realmente utilizaron para exponer su proyecto}, identificado con su título y con permisos de visualización para el docente. Comprueben que abre esa presentación. No basta enlazar la página inicial de Canva, Drive u otra plataforma, ni una carpeta donde el docente deba buscar el archivo. \textbf{No se requiere rehacer la presentación.}

\section*{7. Usen IA para construir y corregir el repositorio}
\begin{enumerate}
\item Proporcionen a la IA los requisitos de esta guía y la estructura de archivos que utilizarán. Pídanle ayuda para crear la estructura del repositorio, programar \texttt{index.html}, organizar la navegación y corregir problemas técnicos.
\item Revisen el resultado e incorporen el código al repositorio. Carguen sus evidencias reales, sustituyan los textos de ejemplo por información propia y corrijan las rutas para que correspondan exactamente a sus archivos.
\item Abran la página y comprueben todos los enlaces y las descargas. Usen la IA para diagnosticar y corregir problemas; revisen cada ajuste y vuelvan a comprobar su funcionamiento.
\end{enumerate}
No basta con obtener código de una IA: deben incorporarlo al repositorio y verificar que funcione. \instruction{La IA no debe fabricar investigación, respuestas, evaluaciones, escaneos ni evidencias del proyecto.} No se solicita una entrega independiente de capturas ni historiales de conversación con la IA.

\section*{8. Entreguen los accesos y verifiquen el resultado}
Entreguen el \textbf{enlace al repositorio del equipo} y el \textbf{acceso a la página principal}. Almacenar \texttt{index.html} en el repositorio conserva su código; \textbf{publicar una página web es un paso distinto}. Si publican el sitio, incluyan también su URL. Si no lo publican, indiquen cómo abrir \texttt{index.html} con las carpetas de evidencias descargadas y conservando su estructura; la vista del código no sustituye comprobar la página. No se exige una plataforma ni un servicio de publicación específicos.

Antes de entregar, comprueben el acceso de consulta del docente al repositorio y a las evidencias, así como los permisos de la presentación. Marquen cada condición solo después de verificarla:
\begin{itemize}[label=\checkbox,itemsep=3pt]
\item \texttt{index.html} está en la raíz y abre correctamente.
\item La página identifica el proyecto, el grupo, el curso y sus integrantes.
\item El trabajo acumulado del periodo 1 está cargado y enlazado con sus anexos y respaldos.
\item Las dos guías están completas, legibles y enlazadas en PDF separados.
\item La segunda guía también está en \texttt{.xlsx} y utiliza la plantilla proporcionada.
\item El Excel corresponde al contenido escaneado; los datos ausentes están señalados.
\item El enlace de la presentación abre el recurso correcto y muestra su título.
\item Todos los enlaces funcionan y el docente tiene acceso a los materiales.
\item No quedan textos de ejemplo, rutas locales del computador ni enlaces provisionales.
\end{itemize}
\end{document}
'''
tex.write_text(prefix + body, encoding='utf-8')

html = root / 'seminars/src/G10_T2.html'
s = html.read_text(encoding='utf-8')
s = s.replace('href="term2/g10-t2-outline.html"', 'href="term_2/g10-t2-outline.html"')
s = s.replace('Continúan en el mismo documento acumulativo de LaTeX. Allí registran sus decisiones, las versiones del prototipo, los resultados de las pruebas y los ajustes que sustentarán el cierre del proyecto.', 'Organicen con ayuda de IA un repositorio compartido del seminario y su página index.html para conservar el documento acumulativo, sus anexos y respaldos. Si el documento se elaboró en LaTeX, conserven el PDF de lectura, las fuentes y los recursos de edición. El repositorio dará continuidad a las decisiones, versiones, pruebas y ajustes del proyecto durante el periodo.')
s = s.replace('Primera sesión · Presentación del proyecto</h3>', 'Primera sesión · Recursos de consulta de la presentación realizada</h3>')
s = s.replace('Abrir tabla de resúmenes por grupo (LaTeX)', 'Abrir tabla institucional de resúmenes por grupo (PDF)')
s = s.replace('<p>Presenten su proyecto del periodo 1 en 3 diapositivas y consulten el salón asignado.</p>', '<p>La primera sesión y la presentación ya se realizaron. Estas instrucciones y los resúmenes institucionales sirven como consulta; no sustituyen el trabajo acumulado de cada equipo ni requieren repetir la presentación.</p>')
s = s.replace('Ver instrucciones y salones de la primera sesión', 'Consultar instrucciones y salones de la primera sesión realizada')
s = s.replace('Luego representan cómo funcionaría la propuesta y construyen un primer prototipo de baja fidelidad.', 'En C1–C2, organicen ahora las evidencias de las dos primeras sesiones y de la presentación ya realizadas en un repositorio con index.html. En C3–C4, representan cómo funcionaría la propuesta y construyen un primer prototipo de baja fidelidad.')
start = s.index('            <li>\n              <h3>Primera y Segunda sesión')
end = s.index('            <li>\n              <h3>C3–C4', start)
svg_start = s.index('                <svg', start)
svg_end = s.index('                </svg>', svg_start) + len('                </svg>')
svg = s[svg_start:svg_end]
s = s[:start] + '''            <li id="actividad-c1-c2">
              <h3>C1–C2 · Creen con IA el repositorio del seminario</h3>
              <p>Creen un único repositorio compartido, con un nombre que identifique el proyecto y el grupo. Usen IA para organizar su estructura, programar <code>index.html</code>, construir la navegación y corregir problemas técnicos. Las dos primeras sesiones y la presentación ya se realizaron: organicen y entreguen sus evidencias reales, sin rehacer las presentaciones, repetir las guías ni elaborar una investigación nueva.</p>
              <p><a href="../../book/seminars/term_2/C1C2-Activity.pdf" class="page-link" target="_blank" rel="noopener noreferrer">Abrir guía C1–C2: repositorio y evidencias (PDF)</a></p>
              <p><strong>Cuatro componentes obligatorios de la entrega:</strong></p>
              <ol>
                <li><strong>Trabajo acumulado del periodo 1:</strong> carguen la versión más completa, sus anexos y respaldos existentes. Si se elaboró en LaTeX, incluyan el PDF, las fuentes y los recursos necesarios para editarlo. Conserven los originales; los resúmenes institucionales son consulta y no sustituyen el trabajo del equipo.</li>
                <li><strong>Escaneos completos de las dos guías diligenciadas:</strong> carguen dos PDF separados, uno por sesión, con todas las hojas y caras con respuestas, en orden, legibles y con orientación correcta. Identifiquen el grupo y la sesión; una transcripción no sustituye los escaneos.</li>
                <li><strong>Segunda guía también en Excel (.xlsx):</strong> descarguen o copien la plantilla proporcionada y conserven sus hojas, encabezados, campos y estructura. Transcriban todos los registros, identifiquen los proyectos y completen los campos previstos con información documentada. El Excel debe corresponder al escaneo. Si falta un dato, dejen la celda en blanco e identifiquen el registro y campo «sin dato en el original» en la descripción de la evidencia en index.html; no lo confundan con E, P, A o N. No inventen respuestas ni completen valoraciones con IA. El .xlsx y el escaneo son obligatorios; capturas, PDF o tablas HTML no sustituyen el Excel.</li>
                <li><strong>Hipervínculo a la presentación utilizada:</strong> identifíquenlo con su título, den permiso de visualización al docente y comprueben que abre la presentación específica realmente utilizada; no basta una página inicial de plataforma ni una carpeta.</li>
              </ol>
              <p><strong>Página principal y acceso:</strong> coloquen exactamente <code>index.html</code> en la raíz y carguen los documentos en carpetas separadas por periodo y tipo de material. La página debe identificar el proyecto, grupo, curso e integrantes, describir brevemente el proyecto existente, mostrar la fecha de actualización y contener las secciones «Trabajo acumulado del periodo 1» y «Periodo 2: evidencias de C1 y C2». Para cada evidencia, indiquen título, descripción, sesión o periodo y un enlace descriptivo para abrirla o descargarla. Todos los productos y anexos deben localizarse desde la página. Los nombres de archivo deben coincidir exactamente con las rutas de los enlaces.</p>
              <p><strong>Uso de IA y entrega:</strong> proporcionen a la IA los requisitos y la estructura de archivos, incorporen el código al repositorio, carguen sus evidencias reales y revisen las rutas, enlaces y descargas. La IA no debe fabricar contenido académico ni evidencias. Entreguen el enlace al repositorio y acceso a la página principal, con consulta para el docente a todas las evidencias. Guardar index.html no equivale a publicar un sitio: si lo publican, incluyan también su URL; si no, indiquen cómo abrirlo con las carpetas descargadas. No se exige un servicio de publicación ni capturas o historiales de IA. Completen la lista de verificación de la guía y eliminen textos de ejemplo, rutas locales y enlaces provisionales.</p>
              <h4>Materiales originales y plantilla del docente</h4>
              <p>Estos formatos institucionales permiten consultar las guías de cada sesión; en el repositorio del equipo deben cargar sus versiones diligenciadas y escaneadas.</p>
              <p><a href="../../book/seminars/term_2/checklist_evaluativo_feria.pdf" class="page-link" target="_blank" rel="noopener noreferrer">Abrir primera guía de coevaluación · Sesión 1 en grupos mixtos (PDF)</a></p>
              <p><a href="../../book/seminars/term_2/checklist_evaluativo_feria2.pdf" class="page-link" target="_blank" rel="noopener noreferrer">Abrir segunda guía de coevaluación · Sesión 2 dentro del grupo de seminario (PDF)</a></p>
              <a href="../../book/seminars/term_2/registro_coevaluacion_feria2.xlsx" class="page-link coevaluation-excel-download" download="registro_coevaluacion_feria2.xlsx">
''' + svg + '''
                <span>Descargar plantilla de la segunda guía · Sesión 2 (Excel .xlsx)</span>
              </a>
              <p>La plantilla contiene las hojas «Instrucciones», «Grupos» y «Coevaluaciones», con las cuatro preguntas, fortaleza y mejora concreta de la segunda guía.</p>
              <p><a href="term_2/first_class.html" class="page-link">Consultar instrucciones de la primera sesión realizada</a></p>
              <p>Consulta institucional del periodo 1: <a href="../../book/seminars/term_1/second_learning_evidence/seminars_summary.pdf" target="_blank" rel="noopener noreferrer">resumen documental de proyectos (PDF)</a> y <a href="../../book/seminars/term_1/second_learning_evidence/seminars_summary_table.pdf" target="_blank" rel="noopener noreferrer">tabla de resúmenes por grupo (PDF)</a>. No son entregables adicionales.</p>
            </li>
''' + s[end:]
# Open the enclosing controls for this page's new deep link, without changing shared JS.
s = s.replace('<script src="../../assets/js/collapsible.js"></script>', '''<script src="../../assets/js/collapsible.js"></script>
<script>
  document.addEventListener('DOMContentLoaded', () => {
    function revealActivity() {
      if (window.location.hash !== '#actividad-c1-c2') return;
      const activity = document.getElementById('actividad-c1-c2');
      if (!activity) return;
      for (let section = activity.parentElement; section; section = section.parentElement) {
        if (!section.matches('.collapsible, .subsection-minimize')) continue;
        section.classList.remove('collapsed');
        const button = section.querySelector(':scope > h2 > .collapse-toggle, :scope > .subsection-toggle');
        if (button) {
          button.setAttribute('aria-expanded', 'true');
          const icon = button.querySelector('.toggle-icon');
          if (icon) icon.textContent = '−';
        }
      }
      activity.scrollIntoView({ block: 'start' });
    }
    revealActivity();
    window.addEventListener('hashchange', revealActivity);
  });
</script>''')
html.write_text(s, encoding='utf-8')
print('Updated', tex, html)
