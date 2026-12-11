# Radar por API y relevo de la suscripción

Desde diciembre de 2026 el radar semanal tiene dos vías que hacen el mismo trabajo y dejan la misma salida. Emi lo pidió para gastar créditos de API y no la suscripción («Arma los tres»; método `api-relevo` de `lianfixx/MATRIZ`).

| Vía | Qué es | Cuándo trabaja |
|---|---|---|
| API (principal) | Workflow `.github/workflows/radar-api.yml` → `cerebro/radar_api.py` | Domingo 21:23 de México (lunes 03:23 UTC) con el reloj de GitHub, o a mano desde Actions |
| Suscripción (relevo) | Tarea programada «Radar semanal de tendencias de video» en Claude Code | Siempre se despierta, pero solo trabaja si la API no terminó en `ok` |

## Qué hace la vía API

Cada paso es código (D) o API de Claude (A):

1. D · Semana ISO de la fecha UTC (la misma que usa la tarea; el 30/11/2026 dejó `2026-S49`) y rama `radar/AAAA-Sss`. Si la rama ya existe o el informe ya está en `main`: `sin_cambios`, sin gasto.
2. D · Plan: baja «por etiqueta» desde 8 hasta que el tope que se autoriza a Apify quepa en 0.70 USD. Nunca sube el tope.
3. D · `radar.correr` con `APIFY_TOKEN`; datos completos en `private/tendencias/` (no se suben) e informe base.
4. A · Lectura de la semana, fuentes oficiales y bibliotecas de sonido con `claude-sonnet-5-5`, esfuerzo medio, búsqueda web (`web_search_20260318`, hasta 6 por petición) y lectura de páginas (`web_fetch_20260318`, hasta 3), solo en dominios oficiales (instagram.com, threads.com, fb.com, tiktok.com, pixabay.com, mixkit.co, freesound.org). Fallback del servidor `default` si el modelo declina.
5. D · El código comprueba la lectura: las tres secciones en orden, los cuatro espacios, cada viñeta con su tipo (declaración oficial, observación, inferencia o propuesta para probar), al menos una observación y una propuesta por espacio, fuentes con enlace si hay declaraciones oficiales, enlaces que la búsqueda de verdad trajo (los demás quedan marcados «enlace no comprobado») y ningún número de 13 dígitos o más (dispara el detector de tarjetas).
6. D · Entrada en `CHANGELOG.md` con `Agente: GitHub Actions…`, estado, commit con `IA-Actor:`, pruebas del radar, `ia/verificar.py ci` y escaneo de secretos; push de la rama (nunca a `main`, nunca forzado) y `gh pr create` con el título «Radar de tendencias AAAA-Sss».

Si la lectura falla o el tope la detiene, la rama se sube igual con el informe base y sin pull request, para que la suscripción complete la lectura sin volver a pagar Apify.

### Tope de gasto

- Apify: el de siempre, en `cerebro/radar.py` (0.70 USD por semana).
- API de Claude: `max_usd` (1.00 por omisión; entre 0 y 5). Antes de cada petición el código proyecta lo más que podría costar (contexto, búsquedas y páginas con supuestos pesimistas, y la salida máxima) y no la manda si lo ya gastado más la proyección pasa del tope; después suma el costo real con el `usage` de la respuesta (precios de Sonnet 5.5: 2 USD entrada, 10 salida, 0.10 caché leída, 2.50 caché escrita, 10 USD por cada 1 000 búsquedas). Una petición ya enviada no se puede cortar a la mitad: el tope se cumple entre peticiones. Si la API responde con otro modelo (fallback), se cobra con la tarifa más alta conocida. Gasto esperado por semana: entre 0.20 y 0.50 USD (estimado, sin medir todavía).

### Estado

`automatizaciones/radar-api.json`, escrito solo por el script. Se sube **en la rama de la semana**, no en `main` (así no hace falta un commit semanal en `main`). Campos: `fecha`, `semana`, `estado`, `motivo`, `modelo`, `costo_usd` (API), `apify_usd`, `apify_autorizado_usd`, `por_etiqueta`, conteos (`videos`, `errores_proveedor`, `busquedas_web`, `lecturas_web`, enlaces comprobados, tokens de entrada y salida), `informe_base`, `lectura`, `run_id`, `rama` y `pr`. Nunca llaves ni textos enviados a la API.

| Estado | Qué significa | Qué hace la suscripción |
|---|---|---|
| `ok` | Informe completo, rama y pull request | Solo comprueba y termina |
| `rama_lista_sin_pr` | Informe completo en la rama; GitHub no dejó abrir el PR | Abre el PR y termina |
| `fallo` o `tope` con `informe_base: true` | Apify sí corrió; falta la lectura | Completa la lectura en esa rama sin volver a correr Apify |
| `sin_cambios` | La semana ya estaba hecha | Nada (no se sube estado) |
| `no_configurado` | Falta un secreto | Tarea completa (no se sube estado) |
| `fallo` sin rama | Falló antes del push | Tarea completa; si el motivo dice que Apify pudo cobrar, revisar antes |

Sin estado en la rama de la semana, la suscripción hace la tarea completa como antes.

## Lo que Emi tiene que hacer una vez

1. Secretos del repositorio (Settings → Secrets and variables → Actions): `ANTHROPIC_API_KEY` y `APIFY_TOKEN`. Mientras falten, el workflow termina en verde con `no_configurado` y no gasta.
2. Para que Actions abra el pull request: Settings → Actions → General → Workflow permissions → «Allow GitHub Actions to create and approve pull requests». Sin eso el estado queda en `rama_lista_sin_pr` y la suscripción abre el PR.
3. En la tarea programada: agregar `lianfixx/VIDEOS-IA-SKILL-MILLA` con escritura a sus fuentes (el 30/11/2026 no pudo subir la rama `radar/2026-S49` por eso: el proxy respondió 403) y pegar el párrafo de abajo al inicio de su prompt.
4. Recomendado: mover la tarea programada a una hora después de la API (por ejemplo, lunes 09:23 de México). Si las dos arrancan a la vez, la tarea no ve todavía la rama de la API y las dos consultan Apify.

Probar sin gastar: Actions → «Radar por API» → Run workflow con «Seco» marcado.

## Párrafo para la tarea programada (pegar al inicio del prompt)

```
PASO 0 · VÍA API (desde diciembre de 2026). Esta semana el trabajo lo hace primero el workflow «Radar por API» de GitHub Actions; tú eres el relevo. Ya dentro del repositorio, calcula `semana=$(date -u +%G-S%V)` y corre `git fetch origin "refs/heads/radar/$semana:refs/remotes/origin/radar/$semana"`. Si esa rama no existe, haz la tarea completa como dicen los pasos de abajo. Si existe, lee `git show "origin/radar/$semana:automatizaciones/radar-api.json"` y actúa según su «estado»:
- «ok»: no corras `radar.py correr` ni repitas nada. Comprueba que el pull request «Radar de tendencias $semana» esté abierto y que `cerebro/tendencias/$semana.md` en esa rama traiga «Lectura de la semana» con personal, milla, castorena y pan, «Fuentes oficiales revisadas» y «Bibliotecas de sonido revisadas». Termina con el resumen de cinco líneas del paso 7, sacado del informe, con el costo de Apify y de la API que dice el estado.
- «rama_lista_sin_pr»: abre tú el pull request desde esa rama con el título «Radar de tendencias $semana» (no fusiones) y termina con el resumen.
- «fallo» o «tope» con `informe_base: true`: no corras `radar.py correr` (Apify ya cobró). Cámbiate a esa rama, haz los pasos 3 a 5 sobre las tablas de `cerebro/tendencias/$semana.md` (los datos privados no están en tu sesión), reemplaza la sección «Lectura de la semana (la escribe quien revisa)» y las dos que la siguen, añade a CHANGELOG.md tu entrada con `Agente:`, haz commit y push en la misma rama sin forzar y abre el pull request. En el resumen di el «motivo» del estado.
- Si la rama existe sin ese archivo, otra sesión ya hizo la semana: comprueba el pull request y termina.
En cualquier otro caso haz la tarea completa. Si la vía API falló, di su «motivo» en el resumen; no cambies el workflow, sus secretos ni sus topes.
```

## Cómo se mantienen sincronizadas

- Misma salida: `cerebro/tendencias/AAAA-Sss.md` con las mismas secciones (la lectura reemplaza «Lectura de la semana (la escribe quien revisa)» del informe base de `radar.py`), entrada en `CHANGELOG.md`, rama `radar/AAAA-Sss` y pull request «Radar de tendencias AAAA-Sss».
- Mismas reglas: las instrucciones de la lectura (`SISTEMA` en `cerebro/radar_api.py`) copian los pasos 3 a 5 del prompt de la tarea. Si cambia uno, cambia el otro en el mismo trabajo: el script y este documento en el repositorio, y el prompt de la tarea con `update_trigger` o a mano por Emi. Antes de cerrar ese trabajo, comparar el prompt de la tarea con el script: mismos archivos, mismas secciones y mismos estados.
- Mismo tope de Apify: los dos usan `cerebro/radar.py`.
- La semana se cuenta igual en las dos (fecha UTC). La tarea corre en la nube con fecha UTC; el workflow fija `TZ: UTC`.

## Lo que se queda en la suscripción

- Revisar el pull request y decidir: lo fusiona Emi.
- El aviso a Emi (notificación de la tarea): Actions solo deja el resumen de la corrida.
- Lo que la búsqueda web de la API no pueda leer completo queda dicho como «no comprobado» en el informe.
- Los pushes y el PR que hace Actions con su token no disparan `registro-ia.yml`; por eso el script corre los mismos controles antes del push. Cuando Emi fusiona, el push a `main` sí los dispara.
