# Protocolo: revisión sistemática viva de la controversia metodológica del lesion network mapping

**Estado:** borrador, todavía no registrado en OSF. Se registrará antes de publicar la versión 2.
**Guía de reporte:** PRISMA 2020 junto con su extensión PRISMA-LSR (Akl et al. 2024, *BMJ*, doi:10.1136/bmj-2024-079183).

## 1. Pregunta y justificación del modo vivo
¿Los mapas de lesion network mapping (LNM) con conectoma normativo identifican redes específicas de un síntoma, o reflejan sobre todo propiedades del conectoma (degree o PC1)?

La revisión se mantiene viva por los tres criterios de Elliott et al. 2017 (doi:10.1016/j.jclinepi.2017.08.010):
- la pregunta es prioritaria para quienes usan LNM en clínica e investigación;
- la certeza es baja o moderada en cinco de las siete afirmaciones;
- la evidencia nueva llega rápido: unos 20 trabajos solo en 2026.

## 2. Elegibilidad
- **Incluir:** trabajos desde 2015, de cualquier tipo (artículos, preprints, cartas, comentarios), que prueben, critiquen o defiendan la validez, la especificidad o el valor predictivo del LNM con conectoma normativo. También los análogos de desconexión que abordan la misma pregunta.
- **Excluir:**
  - aplicaciones del LNM a un síntoma sin una prueba metodológica;
  - revisiones sin datos nuevos;
  - notas de prensa.

## 3. Parámetros del modo vivo (PRISMA-LSR, ítem L1)
| Paso | Frecuencia o criterio |
|---|---|
| Búsqueda en PubMed y Europe PMC (incluye bioRxiv y medRxiv) | Automática, cada lunes (`.github/workflows/weekly-search.yml`) |
| Undermind (deep search y citas hacia adelante de las semillas) | Manual, cada mes |
| Cribado | Mensual, sobre los Issues con la etiqueta `cribado` |
| Extracción y certeza | Al decidir una versión nueva |
| Publicación de una versión nueva | Cuando se cumple cualquier criterio de la sección 4 |

Las consultas exactas y el registro de cada búsqueda están en `data/searches.csv`.

## 4. Criterios para publicar una versión nueva
1. Un estudio nuevo con revisión por pares que aborde las afirmaciones (a), (b), (c) o (f).
2. Un estudio que cambie el grado de certeza de cualquier afirmación.
3. Tres o más estudios nuevos incluidos desde la versión anterior.
4. Si no se cumple ninguno de los anteriores, una versión cada 6 meses.

## 5. Extracción y certeza
- **Datos extraídos de cada estudio:** pregunta, diseño, datos, resultados numéricos, postura y dirección respecto de cada afirmación (a)–(g).
- **Fuente:** cada número se coteja con el PDF o, si no hay PDF, con el abstract. La columna «Fuente» de la tabla dice cuál se usó.
- **Certeza por afirmación:** juicio de tipo GRADE (alta, moderada, baja o muy baja), con su justificación en la síntesis.
- **Revisores:** en la versión 1 la extracción la hizo un solo revisor. A partir de la versión 2, un segundo revisor verificará de forma independiente los números y la asignación de postura en cada PR.

## 6. Análisis
No hay metaanálisis. Si se agrega uno, el plan estadístico se definirá antes de verlo y usará métodos que controlen el error por actualizaciones repetidas (Simmonds et al. 2017, doi:10.1016/j.jclinepi.2017.08.008).

## 7. Diagrama de flujo
Se usará el enfoque 4 de Kahale et al. 2021 (doi:10.12688/f1000research.51723.1): las búsquedas previas acumuladas y la última actualización por separado.

## 8. Retiro
Se seguirán los criterios de Murad et al. 2023 (doi:10.1136/bmjebm-2022-112100). La revisión se retira cuando ocurra cualquiera de estos:
- la evidencia es concluyente para las afirmaciones (a), (b), (c) y (f);
- la pregunta deja de importar;
- dejan de publicarse estudios;
- no hay recursos para seguir.

## 9. Versiones y citación
- Cada versión es un tag de git (`v1`, `v2`, …) con su entrada en `CHANGELOG.md`, que cubre los ítems L2 a L4 de PRISMA-LSR.
- Zenodo archiva cada release, con un DOI por versión y un DOI de concepto para la última.

## 10. Conflictos de interés y financiación
Por completar antes del registro.
