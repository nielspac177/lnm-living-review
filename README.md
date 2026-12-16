# Controversia LNM: revisión sistemática viva

¿El lesion network mapping mide redes de síntomas o la forma del conectoma? Esta es una revisión sistemática viva de la controversia metodológica, de 2015 a hoy.

- **Página:** https://nielspac177.github.io/lnm-living-review/
- **Versión actual:** v1, 15 de diciembre de 2026, con 37 estudios. Ver [CHANGELOG.md](CHANGELOG.md).
- **Protocolo:** [protocol/PROTOCOL.md](protocol/PROTOCOL.md). Sigue PRISMA 2020 y PRISMA-LSR.

## Cómo funciona
1. **Cada lunes,** una GitHub Action busca en PubMed y Europe PMC y abre un Issue `cribado` con los candidatos nuevos. Nunca incluye un estudio por su cuenta.
2. **El cribado se hace en un PR** que edita `data/screening.csv`. Los estudios incluidos se agregan a `data/studies.json`, una línea por estudio.
3. **Cada PR se valida solo:** `scripts/validate.py` revisa la estructura, que cribado y estudios cuadren, y que cada DOI resuelva en CrossRef.
4. **Cuando se cumple un criterio del protocolo,** se publica una versión: se crea un tag `vN`, se agrega su entrada al CHANGELOG y Zenodo asigna un DOI.

## Datos
| Archivo | Contenido |
|---|---|
| `data/studies.json` | Un registro por estudio incluido |
| `data/claims.json` | Afirmaciones (a)–(g) con su certeza y veredicto |
| `data/screening.csv` | Cada candidato evaluado, con la decisión y el motivo |
| `data/searches.csv` | Cada búsqueda: fecha, fuente, consulta y número de resultados |

## Correcciones
Si un número, una postura o una afirmación está mal extraída, [abre una corrección](../../issues/new?template=correccion.md). La sección «Nuestra opinión» de la página es interpretación; el resto resume lo publicado.

## Licencia
Texto y datos: CC BY 4.0. Código: MIT. Ver [LICENSE.md](LICENSE.md).
