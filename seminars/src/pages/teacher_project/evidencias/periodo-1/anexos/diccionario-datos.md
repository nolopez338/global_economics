# Datos de demostración y método

**Datos simulados para ilustrar el método; no corresponden a mediciones reales del colegio.**

Periodo 1, R1; reutilizado para explicar el estudio de tiempos de la propuesta del periodo 2. Creación pedagógica: 2 de diciembre de 2026. No hay fechas de observación inventadas. SIM-01 a SIM-06 son códigos de sesiones ficticias; no identifican cursos reales. Los códigos SIM de las coevaluaciones pertenecen a un conjunto distinto: proyectos ficticios, no estas sesiones.

## Campos del CSV simulado

| Campo | Unidad / significado |
|---|---|
| sesion | Código de sesión ficticia. |
| estudiantes | 30 personas supuestas en cada sesión, sin datos individuales. |
| leccion_min | 50 minutos supuestos por lección. |
| metodo | «manual supuesto», no descripción medida de la práctica real. |
| lista_s | Segundos activos revisando o llamando lista. |
| registro_s | Segundos activos anotando o guardando. |
| transferencia_s | Segundos activos trasladando datos a otro registro. |
| retardos_s | Segundos activos resolviendo llegadas tardías, incluida su anotación. |
| correcciones_s | Segundos activos corrigiendo errores, incluida su anotación. |
| revision_s | Segundos activos revisando otras excepciones. |
| esfuerzo_s | Suma de las seis categorías anteriores, sin superposición. |
| transcurrido_s | Ventana desde abrir el proceso hasta cerrar sus excepciones. Incluye pausas sin trabajo de asistencia. |
| interrupciones_n | Número ficticio de interrupciones, no su duración. |
| correcciones_n | Número ficticio de correcciones. Un tiempo de revisión puede existir aunque no se corrija un error. |
| espera_media_s | Media ficticia de espera de ingreso por sesión. No hay microdatos ni muestra real. |
| estado_evidencia | Aviso completo de simulación en cada fila. |

El CSV vacío tiene además fecha, observador por rol, esfuerzo fuera de clase, unión de intervalos de interrupción, pendientes, tamaño de muestra de espera, máximo, cola, notas e interpretación. Su única fila es el encabezado: no contiene ceros que puedan confundirse con mediciones. El PDF imprimible complementa el CSV con intervalos y cotejo de precisión.

## Comprobación independiente

- Esfuerzos: 200, 250, 160, 240, 180, 200 s. Suma 1230 s. Media 205 s, mediana 200 s, rango 160–250 s.
- Transcurridos: 240, 300, 200, 290, 220, 250 s. Suma 1500 s, media 250 s, rango 200–300 s.
- Lista: 750 s. Resto: 480 s. Resto / total = 39,0244 %.
- Equivalente de esfuerzo / lección: 205 / (50 × 60) = 6,8333 %. Ventana transcurrida: 8,3333 %. Se reportan separadamente.
- Interrupciones: 13, media 2,1667 por sesión. Correcciones: 6. Promedio entre las seis medias de espera: 1 s, sin afirmar ponderación por estudiantes.
- Supuesto de 20 clases semanales: 205 × 20 / 60 = 68,3333 minutos docentes por semana. No representa el horario real del autor.
- Escenario central hipotético: rutina nueva 60 s/clase, excepciones 30 s/clase, preparación y mantenimiento 10 min/semana, configuración inicial 120 min amortizada en 12 semanas. Bruto = (205 − 60) × 20 / 60 = 48,3333 min/semana. Neto = 48,3333 − 10 − 10 − 10 = 18,3333 min/semana.
- Variando solo la operación completa a 60, 90 o 150 s/clase: netos 28,3333; 18,3333; −1,6667 min/semana. No son resultados de cámara o NFC. Ahorro positivo requiere operación menor que 145 s/clase con esos supuestos.

No sumar esfuerzo y transcurrido. No multiplicar minutos docentes por estudiantes. No afirmar tiempo de enseñanza recuperado sin observar sus interrupciones. Un cero observado difiere de una celda vacía. No se calcula precisión porque no existe referencia independiente en R1.

## Sustitución por datos reales

Conservar este conjunto sin mezclarlo con datos reales. Copiar el instrumento vacío a un espacio institucional autorizado, completar procedencia y estado, registrar intervalos y revisar la clasificación. Actualizar hallazgos, cálculos y decisiones a partir de la evidencia obtenida. No publicar información personal en esta carpeta de ejemplo.
