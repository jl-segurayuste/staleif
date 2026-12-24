# Cambios

Formato basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/); versiones según
[SemVer](https://semver.org/lang/es/). Cada versión publicada tiene su etiqueta `vX.Y.Z` y su
release en GitHub; desde la 0.1.5, también su paquete en PyPI. Las versiones anteriores a la
0.1.3 no tienen etiqueta: se publicaron solo en la rama principal.

## [Sin publicar]

## [0.1.7] — 2026-12-24

### Seguridad
- Analizar un repositorio ajeno cuyo `.git/config` definiera `core.fsmonitor` ejecutaba ese programa.
  Ahora se anula en las llamadas a git. Un repositorio clonado no trae esa configuración; sí puede
  traerla uno recibido como carpeta o ZIP.

### Interno
- Descripción del paquete en PyPI igual que la del repositorio (faltaban tildes).

## [0.1.6] — 2026-12-10

### Corregido
- `scan` sale con código 2 y un mensaje claro por stderr si la ruta no existe o no es un
  directorio. Antes terminaba con código 0 y «No aplica», así que un error al escribir la ruta
  pasaba en verde en un CI.

### Interno
- CI: comprobación de tipos con mypy y cobertura mínima en todos los jobs de tests.

## [0.1.5] — 2026-12-02

### Añadido
- Publicado en PyPI: `pipx install staleif` o `pip install staleif`.
- Política de seguridad (`SECURITY.md`) con aviso privado de vulnerabilidades.

### Interno
- Licencia declarada en formato SPDX y CI con Python 3.15.
- El CI mide la cobertura de tests (ramas incluidas) y exige un mínimo; permisos mínimos del token.

## [0.1.4] — 2026-11-30

### Añadido
- Opción `--version`.

## [0.1.3] — 2026-11-30

### Añadido
- Captura de la salida en el README.

### Corregido
- `git blame`: las líneas sin commitear ya no se atribuyen a «Not Committed Yet».

## 0.1.2 — 2026-11-04

### Corregido
- Los ficheros con nombres no ASCII (tildes, eñes) se saltaban en silencio: git escapaba la ruta.
  Ahora se usa `core.quotePath=false`.

## 0.1.1 — 2026-11-04

### Añadido
- `requires-python` con `~=3.11` o `==3.11.*`: antes no se tomaban como mínimo y no se analizaba
  nada.
- `sys.version_info.major` se trata como `[0]`; `.minor` y `.micro` solos se omiten, porque sin
  el mayor no dicen nada fiable.

### Corregido
- Las guardas con subíndice o slice (`sys.version_info[0] > 3`) se comparaban con la versión
  mínima completa y podían marcar como muerta una rama que sí se ejecuta. Ahora se compara solo
  con los componentes que lee cada guarda y, si no hay un mínimo fiable a esa profundidad, no se
  emite veredicto.

## 0.1.0 — 2026-07-29

### Añadido
- Primera versión: encuentra guardas `if sys.version_info < (X, Y):` que ya son código muerto
  según el `requires-python` del proyecto, con el contexto de `git blame` de cuándo y por qué se
  añadió cada una.

[Sin publicar]: https://github.com/jl-segurayuste/staleif/compare/v0.1.7...HEAD
[0.1.7]: https://github.com/jl-segurayuste/staleif/releases/tag/v0.1.7
[0.1.6]: https://github.com/jl-segurayuste/staleif/releases/tag/v0.1.6
[0.1.5]: https://github.com/jl-segurayuste/staleif/releases/tag/v0.1.5
[0.1.4]: https://github.com/jl-segurayuste/staleif/releases/tag/v0.1.4
[0.1.3]: https://github.com/jl-segurayuste/staleif/releases/tag/v0.1.3
