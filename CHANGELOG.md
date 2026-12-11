# Cambios

## 2026-12-11 · Radar por API con relevo de la suscripción

- Agente: Claude Code (subagente en una sesión en la nube; modelo Claude Opus 5.5)
- Solicitud: Emi, diciembre de 2026, «Arma los tres» (las vías API del radar de video, de X y de Cloudflare, con el método `api-relevo` de `lianfixx/MATRIZ`). Este cambio cubre solo el radar de video. Emi pidió también construir el workflow; no se crearon secretos ni se lanzó ninguna corrida.
- Cambios: (1) `cerebro/radar_api.py`: hace lo de la tarea programada «Radar semanal de tendencias de video» con la misma salida (informe `cerebro/tendencias/AAAA-Sss.md`, entrada en este registro, rama `radar/AAAA-Sss` y pull request «Radar de tendencias AAAA-Sss»). Código: semana UTC, «sin_cambios» si la semana ya está hecha, plan que baja «por etiqueta» hasta caber en el tope de Apify (0.70), `radar.correr`, comprobación de la lectura, registro, controles de `ia/REGLAS.md`, push y PR. API de Claude: lectura por espacio, fuentes oficiales y bibliotecas de sonido con `claude-sonnet-5-5`, búsqueda web solo en dominios oficiales y tope de gasto por corrida (`max_usd`, 1.00) calculado con el `usage`. Si la lectura falla, sube el informe base sin PR para que la tarea la complete sin volver a pagar Apify. Estado público `automatizaciones/radar-api.json` (solo estados, conteos y costos) en la rama de la semana. (2) `.github/workflows/radar-api.yml`: a mano (con «seco» y `max_usd`) y domingo 21:23 de México como respaldo; sin `ANTHROPIC_API_KEY` o `APIFY_TOKEN` termina en verde con `no_configurado`. (3) `docs/relevo-api.md`: cómo se reparten las dos vías, qué hacer una vez y el párrafo para pegar al inicio del prompt de la tarea programada (no se cambió la tarea). (4) Una línea en `cerebro/CEREBRO.md`.
- Archivos: `cerebro/radar_api.py`, `cerebro/test_radar_api.py`, `.github/workflows/radar-api.yml`, `docs/relevo-api.md` (nuevos), `cerebro/CEREBRO.md` y este registro.
- Verificación: `python3 -m unittest discover -s cerebro -p 'test_*.py'` → aprobado (31 pruebas; 20 nuevas, sin red ni gasto: decisiones, tope, formato de salida y flujo completo con Apify, API, git y GitHub simulados). `python3 cerebro/radar_api.py --seco` sin secretos → aprobado (plan de 16 consultas, 8 por etiqueta, tope de Apify 0.683; no escribió nada). El tipo de herramienta `web_search_20260318` y los precios se comprobaron en la referencia de la API de Claude y en la página oficial de precios. No comprobado: ninguna corrida real (ni Apify ni API de Claude ni el workflow en GitHub); que la búsqueda web con fallback del servidor responda como se espera; `actionlint` (no se pudo instalar en esta sesión); si el repositorio permite que Actions abra pull requests.
- Pendiente: Emi agrega los secretos `ANTHROPIC_API_KEY` y `APIFY_TOKEN`; activa «Allow GitHub Actions to create and approve pull requests» si quiere que el PR lo abra Actions; agrega este repositorio con escritura a las fuentes de la tarea programada (el 30/11/2026 no pudo subir `radar/2026-S49`: 403); pega el párrafo de `docs/relevo-api.md` en la tarea y, de preferencia, la mueve a una hora después de la API. Primera prueba: correr el workflow en modo seco.

## 2026-11-26 · Editor Studio 0.3.1: se juntan la versión web y el lenguaje de cámara con la paleta, la música por código y los modismos

- Agente: Claude Code (sesión en la nube)
- Solicitud: el PR #9 (Editor Studio 0.2.2 y 0.2.3 de esta rama: paletas de serie, música por código y modismos) quedó en conflicto tres veces al entrar a `main` el lenguaje de cámara (registrado como Editor 0.2.2), las decisiones de cámara y la versión para página web (Editor 0.3.0).
- Cambios: se fusiona `main` en la rama del PR. Las líneas de trabajo no se tocan entre sí (paletas, música y modismos en scripts y `OFICIO.md`; lenguaje de cámara en `ANIMACIONES.md`; versión web en `exportar_web.py` y su sección de `SKILL.md`); solo chocaban la versión de `SKILL.md` y este registro. Juntas quedan como 0.3.1. Las entradas anteriores se dejan como se escribieron: el «0.2.2» del lenguaje de cámara y el «0.2.2» de las paletas son dos cambios distintos hechos en paralelo.
- Archivos: `skills/editor-studio/SKILL.md` y este registro.
- Verificación: pruebas de milla-video-studio 43/43, vox-studio 90/90, pizarra-studio 22/22, editor-studio 112/112, radar 11/11 e `ia/test_guard.py` → aprobado; `check_skill` de las cuatro skills con sus puentes → aprobado; paquete de Editor (58 archivos, con `exportar_web.py`, `sonido.py` y `paletas.json`) sin enlaces rotos → aprobado; `MANUAL_COMPLETO.md` regenerado sin cambios.
- Pendiente: que Emi o Muse fusionen el PR #9. Después, reemplazar en la app el paquete de Editor Studio (el instalado el 25/11 es el 0.2.2, sin paleta, música por código ni modismos) por el 0.3.1.

## 2026-11-25 · Editor Studio 0.2.4: se juntan el lenguaje de cámara y la paleta, la música por código y los modismos

- Agente: Claude Code (sesión en la nube)
- Solicitud: el PR #9 (Editor Studio 0.2.2 y 0.2.3 de esta rama) quedó en conflicto al entrar a `main` el lenguaje de cámara, registrado ahí también como Editor Studio 0.2.2.
- Cambios: se fusiona `main` en la rama del PR. Las dos líneas de trabajo no se tocan entre sí (paletas, música y modismos en scripts y `OFICIO.md`; lenguaje de cámara en `ANIMACIONES.md`); solo chocaba el número de versión de `SKILL.md`. Juntas quedan como 0.2.4. Las entradas anteriores de este registro se dejan como se escribieron: el «0.2.2» del lenguaje de cámara y el «0.2.2» de las paletas son dos cambios distintos que se hicieron en paralelo.
- Archivos: `skills/editor-studio/SKILL.md` y este registro.
- Verificación: pruebas de milla-video-studio 43/43, vox-studio 82/82, pizarra-studio 22/22, editor-studio 112/112, radar 11/11 e `ia/test_guard.py` → aprobado; `check_skill` de las cuatro skills con sus puentes → aprobado; paquete de Editor (57 archivos) sin enlaces rotos → aprobado; `MANUAL_COMPLETO.md` regenerado sin cambios.
- Pendiente: que Emi o Muse fusionen el PR #9. Después, reemplazar en la app el paquete de Editor Studio 0.2.2 (instalado el 25/11) por el 0.2.4, que suma la paleta, la música por código y los modismos.

## 2026-11-25 · Versión para página web e informe de entrega (Vox Studio 0.15.0, Editor Studio 0.3.0, MILLA Video Studio 1.2.0)

- Agente: Claude Code (sesión en la nube; modelo Claude Opus 5.5)
- Solicitud: Emi, 25/11/2026, sobre Nativo, English Flight Plan, El Último Kilómetro y Brújula de Nicho: «revisa qué nos sirve de aquí e impleméntalo a la Edición de Video y Generación». A la pregunta de si se subía al repositorio: «Razona de manera perfecta y hazlo». Higgsfield: «afuera». Impeccable: «solo si es muy necesario» (no lo es).
- Cambios: (1) `scripts/exportar_web.py`, idéntico en las tres skills: del archivo final saca `web.mp4` (H.264, faststart), `web.webm` (VP9), `poster.webp`, `poster.jpg` y `web.json`; para fondo en loop quita el audio y sube la compresión hasta 3 MB; `--con-audio` para video explicativo sin tope; `--scrub` para video que avanza con el scroll; `--poster-en`; revisa si el loop cierra sin salto. (2) Sección «Versión para página web» e «Informe al entregar» en los tres `SKILL.md`. (3) `tools/empaquetar_editor.py` reescribe cualquier `python3 skills/editor-studio/scripts/` del paquete. (4) `docs/REFERENCIAS-EXTERNAS.md`: qué se leyó, qué se adoptó y qué se descartó. `MANUAL_COMPLETO.md` regenerado.
- Archivos: `skills/{vox-studio,editor-studio,milla-video-studio}/{SKILL.md,scripts/exportar_web.py}`, `skills/vox-studio/scripts/test_exportar_web.py`, `tools/empaquetar_editor.py`, `docs/REFERENCIAS-EXTERNAS.md`, `MANUAL_COMPLETO.md` y este registro.
- Verificación: pruebas y controles exigidos por `ia/REGLAS.md` → ver el commit. `test_exportar_web.py`: 8/8 con clips sintéticos y ffmpeg 6.1.1. No comprobado: un video real de Emi en una página publicada ni en Safari de iPhone.
- Pendiente: instalar en la app los paquetes nuevos de Vox Studio y Editor Studio (en la cuenta, Vox y MILLA ya tienen la sección por tarjeta, con una ruta del script que estos paquetes corrigen).

## 2026-11-25 · Decisiones de Emi sobre el lenguaje de cámara y paquetes en la app

- Agente: Claude (claude.ai, panel de Claude in Chrome; modelo Claude Opus 5.5)
- Solicitud: Emi, 25/11/2026, respondió las tres dudas de la entrada anterior: Flow (Veo) «No por ahora», cámara de Kling «Suave con motivo», prueba de personaje con referencia «Todavía no». Antes había autorizado: «Te doy permiso de hacer todos los cambios… y sube tú todo».
- Cambios: `docs/REFERENCIAS-EXTERNAS.md` cambia «Dudas para Emi» por «Decisiones de Emi». Sin cambios en las skills. Paquetes de Vox Studio 0.14.1, MILLA Video Studio 1.1.2 y Editor Studio 0.2.2 entregados como plugins e instalados por Emi en la app (él confirmó que reemplazaron a los anteriores).
- Archivos: `docs/REFERENCIAS-EXTERNAS.md` y este registro.
- Verificación: pruebas y controles exigidos por `ia/REGLAS.md` antes del push → ver el commit.
- Pendiente: nada de esta referencia. La prueba de personaje con referencia queda para cuando Emi la pida.

## 2026-11-25 · Lenguaje de cámara para prompts de imagen y de video generado (Editor Studio 0.2.2, Vox Studio 0.14.1, MILLA Video Studio 1.1.2)

- Agente: Claude (claude.ai, panel de Claude in Chrome; modelo Claude Opus 5.5)
- Solicitud: Emi, 25/11/2026, sobre la página «Códigos de cámara para Google Flow» (tomas-de-cine-ia.netlify.app): «Lee página por página, palabra por palabra… revisa qué nos sirve de aquí e impleméntalo a la Edición de Video y Generación si es que sirve».
- Cambios: (1) Editor Studio, `ANIMACIONES.md`: apartado «Cómo se escribe el prompt de cada clip» para el video generado con Kling por Kie: orden fijo (escena → cámara → luz → correcciones → formato del video), un solo movimiento, ángulo y plano por toma, cámara fija por defecto y cinco movimientos suaves solo con porqué en el plan aprobado, tablas de ángulos, planos, luz y correcciones por falla, y lo que no se usa y por qué. (2) Vox Studio, `TECNICA.md` §5 y una línea en `SKILL.md`: plano, ángulo y luz compatibles con el recorte de croma, piel natural y manos en estilo `foto`. (3) MILLA Video Studio, `references/prompts.md`: encuadre y luz del prompt de recorte y correcciones de manos y acción única. (4) `docs/REFERENCIAS-EXTERNAS.md`: qué se leyó, qué se adoptó, qué se descartó y las dudas para Emi. `MANUAL_COMPLETO.md` regenerado. No se cambió código, ni se añadió Google Flow (Veo) como proveedor.
- Archivos: `skills/editor-studio/{SKILL.md,ANIMACIONES.md}`, `skills/vox-studio/{SKILL.md,TECNICA.md}`, `skills/milla-video-studio/{SKILL.md,references/prompts.md}`, `docs/REFERENCIAS-EXTERNAS.md`, `MANUAL_COMPLETO.md` y este registro.
- Verificación: pruebas de milla-video-studio 43/43, vox-studio 82/82, pizarra-studio 22/22, editor-studio 106/106, radar 11/11 e `ia/test_guard.py` → aprobado; `check_skill` de las cuatro skills con sus puentes → aprobado; `secret-scan` sin hallazgos; paquetes de Editor y Vox regenerados sin enlaces rotos (el primer intento detectó un enlace a `docs/` que se rompía en el paquete → corregido a texto). El armador de la página se probó con una escena de ejemplo y se dejó vacío. No comprobado: ningún prompt nuevo se probó con gasto real en Kie ni en Kling.
- Pendiente: que Emi decida las tres dudas de `docs/REFERENCIAS-EXTERNAS.md` (Flow/Veo como B-roll, movimiento suave en Kling, personaje con referencia); publicar en GitHub desde una sesión con escritura; subir los paquetes nuevos a la app.

## 2026-11-24 · Vox Studio 0.14.0: previa antes del render, tipografía en movimiento y foto viva

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 24/11/2026, tras la comparación con la skill de Tobia Donadon («How to Create TV Production Level Videos with Fable 5.2», llegada por la Matriz de Redes): «razónalo y hazlo de manera perfecta». Se tomaron ideas; no se descargó ni se copió código de terceros.
- Cambios: (1) `previa`: hornea lo necesario y rinde solo tres cuadros fijos por escena (entrada, mitad, asentada) con un solo empaquetado (`scripts/previa.mjs`, `renderStill`), revisa lo medible (cuadro vacío, centro vacío, algo en el borde, zonas de TikTok), deja `out/previa.png` y `out/previa.json` y cuenta pasadas; `render` se niega sin una previa vigente, firmada y con decisión para cada aviso. (2) `cinetica: true`: tipografía en movimiento con las palabras de la voz en su tiempo real, acomodo estable y sin subtítulo encima. (3) `foto_viva`: foto real con profundidad, sujeto separado en local con rembg y hueco del fondo rellenado; exige `origen`. (4) Los subtítulos ya no se quedan pegados más de 1.2 s después de la última palabra (se veía un subtítulo viejo al salir de una escena sin subtítulos). Personajes constantes: no se hizo (Emi eligió «sin personaje» en pizarra y falta comprobar si Kie mantiene un personaje con imagen de referencia).
- Archivos: `skills/vox-studio/{SKILL.md,CATALOGO.md,TECNICA.md,plantilla/src/Vox.tsx,scripts/vox.py,scripts/previa.mjs,scripts/test_vox.py}`, `espacios/APRENDIZAJES.md`, `MANUAL_COMPLETO.md` y este registro.
- Verificación: pruebas de vox-studio 82/82 (once nuevas), pizarra-studio, editor-studio, milla-video-studio e `ia/test_guard.py` → aprobado; `tsc --noEmit` → aprobado. Con ejecución real en una copia privada del demo (voz ya pagada, sin gasto): previa de 15 cuadros en 43 s que detectó la toma débil real (cierre con el centro vacío); render completo con los dos estilos nuevos (20.97 s, −14.05 LUFS, sin avisos); capas de foto viva con rembg en 3.6–5.8 s; el subtítulo viejo detectado al revisar los cuadros → corregido y comprobado. No comprobado: foto viva con una foto real de una persona (la prueba usó una ilustración del demo); que Emi vea los estilos.
- Pendiente: que Emi vea la prueba y elija; fusionar a `main`; subir el paquete nuevo a la app.

## 2026-11-18 · Vox Studio 0.13.2: ideas de temas desde la skill de TikTok y usuario de TikTok guardado

- Agente: Claude Code (sesión en la nube)
- Solicitud: petición de la skill `tiktok-studio` (`lianfixx/tiktok`, `puente/PETICION-vox.md`), llegada por la Matriz de Redes y confirmada por Emi en esta sesión el 18/11/2026: «sí a todo, lo de usuario en la pantalla aún no».
- Cambios: «Solo video» enlaza `puente/para-vox.md` de `lianfixx/tiktok` como fuente de ideas de tema para el espacio personal (Vox no publica en TikTok ni copia reglas de esa skill). `cuentas.tiktok` = `@emiliano_milla_` en `espacios/personal/perfil.json`; `handle` sigue vacío por decisión de Emi, así que ningún video muestra el @. `MARCA.md` y los aprendizajes del espacio lo registran.
- Archivos: `skills/vox-studio/SKILL.md`, `espacios/personal/{perfil.json,MARCA.md,aprendizajes.md}` y este registro.
- Verificación: el archivo enlazado existe; `vox.py espacios`, `ia/check_skill.py` y pruebas de vox-studio → aprobado.
- Pendiente: avisar a la Matriz de Redes y a `tiktok-studio` con fecha y commit. Para Emi: el puente de TikTok pide «sin voces realistas hechas con IA»; la voz de Vox (ElevenLabs) lo es, y eso lo decide él con la sesión de TikTok.

## 2026-11-13 · Editor Studio 0.2.3: música compuesta por código y modismos fuera en el espacio personal

- Agente: Claude Code (sesión en la nube)
- Solicitud: respuestas de Emi del 13/11/2026 a las preguntas de Editor Studio, recogidas por la sesión «Matriz de Redes» y registradas en lianfixx/redes `docs/DECISIONES-EMI-2026-11-13.md`; Emi autorizó en esta sesión enviarle esas preguntas.
- Cambios: `sonido.musica.decision: "codigo"` con `animo` compone una pista original con el compositor de Vox Studio (`sonido.py`), a la medida del video y 18 LU bajo la voz; el empaquetador lleva `sonido.py`. `modismos_accion: "cortar"` en `edicion.json` hace que `cortes` proponga cortar «güey» y similares en vez de solo avisar; activado en el espacio personal («Güey, quítalo, suena horrible»). Las demás respuestas (marcas nombradas, «datos de ejemplo», cierre con pregunta, nivel 2 con gancho en 3, ironía sin efectos de chiste, nadie más a cuadro, guion y tres ganchos antes de grabar) quedan en `espacios/APRENDIZAJES-EDICION.md`.
- Archivos: `skills/editor-studio/{SKILL.md,OFICIO.md}`, `skills/editor-studio/scripts/{corte.py,editor.py,montaje.py,test_editor.py}`, `tools/empaquetar_editor.py`, `espacios/personal/edicion.json`, `espacios/APRENDIZAJES-EDICION.md` y este registro.
- Verificación: pruebas de editor-studio 112/112 (cuatro nuevas: modismos cortados, música por código validada, pista compuesta a la medida y bajo la voz, espacio personal configurado) → aprobado; paquete sin enlaces rotos → aprobado.
- Pendiente: escuchar la pista compuesta con un video real de Emi.

## 2026-11-13 · Editor Studio 0.2.2: paletas de serie y la paleta «ia-derecho»

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026, para sus cuatro videos de IA + Derecho del espacio personal: «Usa también esos de castorena y los que acabas de crear por favor» (combinar su marca personal con los colores de Castorena).
- Cambios: una serie de videos puede llevar una paleta propia sin tocar la marca del espacio: `espacios/<espacio>/paletas.json` (cada paleta con `aprobada_por_emi` y su origen) y `"paleta"` en `plan.json`; el validador rechaza una paleta inexistente, sin aprobación o con colores mal escritos. Paleta `ia-derecho` en el espacio personal: papel #F4ECD6 y acento #FF5A1F (marca personal), tinta #0D1B2A y apoyo #C8A96B (Castorena). La marca de `perfil.json` y los demás espacios no cambian.
- Archivos: `espacios/personal/paletas.json` (nuevo), `skills/editor-studio/scripts/{comun.py,montaje.py,test_editor.py}`, `skills/editor-studio/OFICIO.md` y este registro.
- Verificación: pruebas de editor-studio con dos nuevas (paleta de serie; la de este repositorio está aprobada y se lee: contraste papel/tinta 7 o más, acento sobre oscuro 4.5 o más) → aprobado; clip de prueba armado con la paleta y cuadros de muestra mirados → se lee en títulos, dato, panel, sello y cierre.
- Pendiente: ver la paleta sobre el primer video real de Emi.

## 2026-11-13 · Vox Studio 0.13.1: ideas de temas desde la skill de LinkedIn

- Agente: Claude Code (sesión en la nube)
- Solicitud: petición de la skill `linkedin-pro` (`lianfixx/linkedin`, `puente/PETICION-vox.md`), confirmada por Emi en esta sesión el 13/11/2026: «Sí».
- Cambios: la sección «Solo video» de `skills/vox-studio/SKILL.md` enlaza `puente/para-vox.md` de `lianfixx/linkedin` como fuente de ideas de tema para el espacio personal, igual que el puente de X: se sigue preguntando la postura de Emi, Vox no publica en LinkedIn ni copia reglas de esa skill. No se añadió `cuentas.linkedin` al perfil (opcional; Vox no lo usa).
- Archivos: `skills/vox-studio/SKILL.md` y este registro.
- Verificación: el archivo enlazado existe y es público; `ia/check_skill.py` y pruebas de vox-studio → aprobado.
- Pendiente: avisar a `linkedin-pro` con fecha y commit; fusionar a `main`.

## 2026-11-13 · Regla de Emi en las cuatro skills de video: nunca decir que el video lo hizo una IA

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 13/11/2026 (llegó por la sesión «Matriz de Redes» y Emi la confirmó aquí: «por favor, audita todo de manera profunda, arregla y continúa»): «jamás en nada digas que lo armó una IA».
- Cambios: módulo único `skills/vox-studio/scripts/autoria.py` que detecta cuando un texto atribuye el propio video a una IA, a una máquina o a «nadie» («lo hizo una IA», «hecho con IA», «nadie lo editó», «sin editor», «voz de IA», «te habla una IA»…) sin estorbar a la IA como tema. Vox Studio 0.13.0: `validar` lo rechaza en narración, titulares, notas, remates, kicker, fuente, portada, título, pregunta de cierre y ganchos. Pizarra Studio 0.3.2: `voz` y `render` se niegan antes de gastar. Editor Studio 0.2.1: error si lo dice una pieza del plan; aviso si Emi lo dice a cámara, para que decida si se corta; su paquete para la app lleva una copia del módulo. MILLA Video Studio: regla escrita. Regla en `espacios/personal/MARCA.md` y en los aprendizajes. Auditoría: el empaquetador de Vox encontró tres enlaces nuevos a Editor Studio que se rompían en el paquete → ahora quedan como texto. `MANUAL_COMPLETO.md` regenerado.
- Archivos: `skills/vox-studio/{SKILL.md,scripts/autoria.py,scripts/vox.py,scripts/test_vox.py}`, `skills/pizarra-studio/{SKILL.md,scripts/pizarra.py,scripts/test_pizarra.py}`, `skills/editor-studio/{SKILL.md,scripts/editor.py,scripts/test_editor.py}`, `skills/milla-video-studio/SKILL.md`, `espacios/{APRENDIZAJES.md,personal/MARCA.md,personal/aprendizajes.md}`, `tools/{empaquetar_vox.py,empaquetar_editor.py}`, `MANUAL_COMPLETO.md` y este registro.
- Verificación: pruebas de vox-studio, pizarra-studio, editor-studio (106), milla-video-studio e `ia/test_guard.py` → aprobado; 17 frases prohibidas detectadas y 13 frases sobre IA como tema, o con «nadie … más que yo», sin falso positivo; `tsc --noEmit` de Vox → aprobado; paquetes de Vox y Editor regenerados y probados descomprimidos en limpio (Editor importa la regla sin el repositorio) → aprobado. Producciones privadas revisadas: los demos técnicos `demo-2` y `demo-vox` dicen «lo editó una inteligencia artificial» y «nadie abrió CapCut» → ahora `validar` los rechaza; son privados y no se publican.
- Pendiente: que Emi suba los paquetes nuevos a la app; fusionar a `main`. Las etiquetas de contenido con IA que piden las plataformas al publicar son decisión aparte de Emi.

## 2026-11-11 · GitHub corre las pruebas de todas las skills en cada push

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, confirmación expresa: «Hazlo por favor» (añadir las pruebas al flujo de GitHub).
- Cambios: trabajo nuevo `pruebas` en `.github/workflows/registro-ia.yml`, junto al que ya revisaba registro, secretos y reglas: instala FFmpeg y numpy 2.5.4, Pillow 13.0.0 y SciPy 1.18.1 sobre Python 3.13, y corre las pruebas de milla-video-studio, vox-studio, pizarra-studio, editor-studio y del radar, `ia/test_guard.py`, `check_skill` de las cuatro skills con sus puentes y el empaquetado de Editor Studio (que falla si quedan enlaces rotos). Usa el código del propio commit; las reglas siguen aplicándose con la versión de la base, como antes.
- Archivos: `.github/workflows/registro-ia.yml`, `docs/VALIDACION.md`, `skills/editor-studio/TECNICA.md` y este registro.
- Verificación: las cinco suites en un entorno de Python limpio con solo esas tres bibliotecas → 43, 73, 21, 105 y 11 pruebas, todas aprobadas; el archivo del flujo se lee bien (dos trabajos: `verificar` y `pruebas`); `check_skill` de las cuatro skills → aprobado. La primera corrida en GitHub será la de este push → por comprobar en el pull request.
- Pendiente: mirar que el trabajo `pruebas` salga en verde en el pull request.

## 2026-11-11 · Editor Studio 0.2.0: segunda auditoría de fondo, con tres revisores independientes

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, antes de pasar su primer video: «audita realmente muy de fondo, analiza y razona todo y muchos parámetros y arréglalo, que quede perfecto».
- Cambios: tres revisores independientes, solo de lectura (flujo bajo estrés, imagen y sonido, guías y conexiones), encontraron unos 40 defectos reales; todos corregidos. **Flujo**: `cortar` ya no agota la memoria en clips largos (corta tramo por tramo y une); `render` y `validar` detectan cortes, mapa de rostro o recortes de otro corte; `ingerir` conserva el desfase inicial del audio y recorta cuando imagen y sonido duran distinto; los silencios se sostienen con ruido o música de fondo (umbral con piso de ruido más las pausas de la transcripción, con aviso); una repetición con frases en medio queda como dudosa; los cortes y la censura quedan atados a su transcripción y la censura entra en la aprobación; las transcripciones llegan ordenadas y sin palabras invertidas. **Reglas que solo cumplía la prosa**: tope de nivel y densidad de sonido por espacio, música preguntada, tipo de video, permiso de quien sale a cuadro, forma del plan, barrido solo sobre un corte, renglones de panel de hasta 32 letras, foto en tarjeta sin tapar la cara, tercer `detras` rechazado, visto bueno final de Emi con `aprobar … final`. **Imagen**: panel y títulos que siempre caben (medición de mayúsculas, dos líneas o rechazo), subtítulos de un solo tamaño, acento que se lee sobre oscuro (en PAN entra el dorado), zoom `push` sin salto, foto a pantalla por corte, renglones del panel sin parpadeo, transición del panel sin huecos, espacios sobrios sin sombras, giros ni flecha y con títulos en altas y bajas, palabra activa sin parpadeo. **Sonido**: efectos nivelados por sonoridad y no por pico; cuatro efectos de ruido que salían casi mudos; tonos con ataque y armónico; golpe audible en teléfono; tono de censura más bajo y con fundido. **Otras IA y guías**: tabla «Qué skill usar» en `AGENTS.md` y menciones en `CLAUDE.md`, `GEMINI.md`, `START_HERE.md`, `ia/INSTRUCCIONES_PROYECTO.md`, Vox y Pizarra; plantilla `plantilla/TRASPASO.md`; el paquete corrige enlaces y rutas, lleva `LEEME-PAQUETE.md` y falla si queda un enlace roto; glosario para quien no programa; `CEREBRO.md` dice el estado real de los puentes y cómo ver o pausar la tarea del radar; `docs/VALIDACION.md` con los comandos; `*.webm` ignorado; subtítulos de Castorena más cortos.
- Archivos: `skills/editor-studio/**`, `tools/empaquetar_editor.py`, `cerebro/CEREBRO.md`, `espacios/*/edicion.json`, `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `START_HERE.md`, `ia/INSTRUCCIONES_PROYECTO.md`, `skills/{vox-studio,pizarra-studio}/SKILL.md`, `docs/VALIDACION.md`, `.gitignore` y este registro.
- Verificación: pruebas de editor-studio 105/105 (27 nuevas, una por defecto o grupo de defectos), radar 11/11, vox-studio, pizarra-studio, milla-video-studio e `ia/test_guard.py` → aprobado; `check_skill` de las skills tocadas y puentes → aprobado; paquete sin enlaces rotos → aprobado. Con ejecución real: clip vertical de 6 minutos con 147 empalmes → 526 MB de memoria (antes 13 GB y fallo), duración exacta, imagen y sonido sin desfase; clip de prueba rendido de nuevo en nivel 3 (−14.4 LUFS, sin avisos) y muestras miradas en personal, PAN y Castorena. Sin gasto en proveedores.
- Pendiente: un video real de Emi (nada sustituye eso). Sin comprobar: Dolby Vision real de iPhone, macOS, sticker en video a cámara, video generado con Kling. Añadir las pruebas nuevas al flujo de GitHub (`registro-ia.yml`) requiere confirmación expresa de Emi. `ia/test_guard.py` no tiene casos propios para los tres frenos de commit nuevos (su formato prueba llamadas de herramienta, no frenos de commit).

## 2026-11-11 · AssemblyAI conectado y comparado con ElevenLabs

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi corrigió el secreto de red de AssemblyAI (11/11/2026) y pidió abrir el pull request de esta rama.
- Cambios: `TECNICA.md` registra que AssemblyAI ya funciona, el detalle de la cabecera y la primera comparación entre los dos motores.
- Archivos: `skills/editor-studio/TECNICA.md` y este registro.
- Verificación: transcripción real con AssemblyAI del clip de prueba de 27 s → aprobado (72 palabras con tiempos, conservó la muletilla). `comparar-motores` contra Scribe → 97 % de coincidencia, 25 ms de desfase mediano; difieren solo en escribir los números con cifra o con letra. Es un clip de voz sintética: no decide cuál corta mejor una voz real.
- Pendiente: repetir la comparación con el primer crudo de Emi y fijar el motor por defecto con lo que se oiga en los cortes.

## 2026-11-11 · AssemblyAI: llave guardada, subida de audio rechazada

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi guardó su llave de AssemblyAI en el formulario seguro del entorno (11/11/2026) para compararla con ElevenLabs.
- Cambios: `TECNICA.md` dice el estado real del motor `assemblyai`.
- Archivos: `skills/editor-studio/TECNICA.md` y este registro.
- Verificación: `doctor` y la consulta de transcripciones → responde (200). Subir el audio del clip de prueba → falló (401 «Invalid API key»). No se transcribió nada con AssemblyAI ni se generó costo.
- Pendiente: que Emi ajuste el secreto de red para que la cabecera `Authorization` lleve solo la llave, sin «Bearer» (causa probable, sin confirmar), y repetir la comparación con `comparar-motores`.

## 2026-11-11 · Entorno, box y tarea programada de Editor Studio

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: «instala todo», actualizar el box, programar el radar semanal y recibir los crudos por Drive.
- Cambios: fuera del repositorio, con su aprobación en cada cambio de entorno. Entorno `videos-ia-skill-milla`: se permiten `drive.google.com` y `drive.usercontent.google.com` (para bajar los crudos) y su guion de arranque instala OpenCV 4.11 (el detector de rostros de Editor Studio). Drive: carpeta «Editor Studio» con una subcarpeta por espacio (`crudos` y `entregas`) y otra de referencias. Tarea programada «Radar semanal de tendencias de video»: domingos 21:23, hora de México, en una sesión nueva. Errata de la entrada anterior: el box sí terminó de actualizarse (de la imagen v13 a la v19).
- Archivos: este registro.
- Verificación: descarga de un archivo de Drive desde este entorno → aprobado. Box en v19 según su estado → aprobado. El guion de arranque nuevo no se ha ejecutado en una sesión fresca → no comprobado. La tarea programada no ha corrido → no comprobado (primera corrida: domingo 15/11/2026).
- Pendiente: llave de AssemblyAI de Emi; fusionar esta rama a `main` antes del domingo para que el radar encuentre su código.

## 2026-11-11 · Editor Studio 0.1.0 (candidata): skill para editar los videos que Emi graba, cerebro de video y radar semanal

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: tras responder las 45 preguntas del plan, construir la skill de edición «de manera completa», para los cuatro espacios, conectada con Vox, Pizarra, X e Historias sin mezclarse, que pregunte antes de cada video, explique los tres niveles y sugiera uno, aprenda cada semana y quede auditada de fondo. Confirmó expresamente añadir sus pruebas a los frenos (`ia/politica.json`), actualizar el box, crear la carpeta de Drive y programar el radar.
- Cambios: skill nueva `skills/editor-studio/` con código propio (el método sale de las referencias anotadas en `docs/REFERENCIAS-EXTERNAS.md`; no se copió código ajeno) sobre el motor HyperFrames 0.9.34 (Apache 2.0): ingesta que no toca el crudo y convierte HDR, transcripción por palabra (ElevenLabs Scribe, AssemblyAI o archivo), propuesta de cortes por energía del audio con muletillas, tomas repetidas y groserías tapadas, compuertas de aprobación de Emi (cortes, muestra, gasto), mapa de rostro, tres niveles con 15 piezas, subtítulos razonados por espacio, efectos sintetizados, mezcla y master a −14 LUFS, hojas de revisión, auditorías, manifiesto, hoja de publicación aparte y cierre que comprueba que el archivo corresponde a lo aprobado. Guías: `SKILL.md`, `ENTREVISTA.md`, `NIVELES.md`, `OFICIO.md`, `ANIMACIONES.md`, `TECNICA.md`. Estilo de edición por espacio en `espacios/<espacio>/edicion.json` y memoria en `aprendizajes-edicion.md`; lo que Emi respondió quedó en `espacios/APRENDIZAJES-EDICION.md`. Cerebro: `cerebro/CEREBRO.md` (quién es dueña de qué y por dónde cruzan las ideas), puentes en `cerebro/puente/`, `cerebro/radar.py` (TikTok y Reels por etiquetas de `espacios/<espacio>/radar.json`, con tope) y primera semana en `cerebro/tendencias/2026-S46.md` (los datos completos quedan en `private/`, fuera del repositorio). Frenos: tres reglas nuevas en `ia/politica.json` (pruebas de Editor Studio, validez de su `SKILL.md` y pruebas del radar) y `ia/REGLAS.md` regenerado. Puentes `.claude/skills/editor-studio` y `.agents/skills/editor-studio`, empaquetador `tools/empaquetar_editor.py`, y menciones en `README.md`, `espacios/README.md`, `espacios/ESTILOS.md` y `docs/PLAN-EDITOR.md`.
- Archivos: `skills/editor-studio/**`, `.claude/skills/editor-studio/SKILL.md`, `.agents/skills/editor-studio/SKILL.md`, `cerebro/**`, `espacios/APRENDIZAJES-EDICION.md`, `espacios/{personal,milla,castorena,pan}/{edicion.json,radar.json,aprendizajes-edicion.md}`, `espacios/{README.md,ESTILOS.md}`, `tools/empaquetar_editor.py`, `ia/{politica.json,REGLAS.md}`, `README.md`, `docs/{PLAN-EDITOR.md,REFERENCIAS-EXTERNAS.md}` y este registro.
- Verificación: pruebas de editor-studio 79/79, radar 11/11, vox-studio, pizarra-studio, milla-video-studio e `ia/test_guard.py` → aprobado; `check_skill` de la skill y sus puentes → aprobado; escaneo de secretos → sin hallazgos. Con ejecución real, sobre un clip sintético de 27 s (voz de ElevenLabs con pausas, una muletilla y una toma repetida a propósito, sobre un retrato generado con Kie; no es un video de Emi y no se publica): transcripción con Scribe (72 palabras con tiempos, conservó «eh» y la toma repetida) → aprobado; cortes propuestos (silencios, muletilla, toma repetida, modismo avisado), aplicados y verificados (26.8 → 18.9 s) → aprobado; mapa de rostro → aprobado; render en nivel 2 y en nivel 3 (texto detrás de la persona con recorte local, foto, inserto, panel, dato, sello, partículas, cierre, grosería tapada) → aprobado, −14.3 LUFS, pico −1.9 dBTP, sin avisos; render final de 19 s en 94 s; `cierre` se niega porque es una producción de prueba → como debe. Radar con una muestra mínima real (3 por etiqueta, 48 videos) → aprobado. Descarga desde Drive → aprobado tras permitir `drive.google.com` y `drive.usercontent.google.com` en el entorno. Auditoría independiente (otro agente, solo lectura): 15 defectos, todos corregidos y con prueba de regresión. Gasto de la sesión: Kie 4 créditos (retrato de prueba), ElevenLabs 159 caracteres, Apify 0.21 USD (transcripciones de YouTube 0.06 y radar 0.15; la primera llamada del radar falló con 502 aunque se cobró, y por eso ahora lanza y consulta en vez de esperar la respuesta).
- Pendiente: ningún video de Emi se ha editado: falta su crudo de piloto y sus referencias. Sin probar: AssemblyAI (falta su llave), un Dolby Vision real de iPhone, video generado con Kling, macOS, y el sticker en un render completo (solo en cuadro de muestra). El estilo de cada espacio sigue como candidato hasta que Emi lo apruebe. Las etiquetas del radar son una semilla de Claude. La tarea programada del radar (domingos 21:23, hora de México) no ha corrido aún y necesita que esta rama esté fusionada. Que X viral e Historias lean los puentes nuevos se hace en sus repositorios. El box no terminó de actualizarse (la orden agotó el tiempo). Fusionar a `main`.

## 2026-11-11 · Plan de la skill de edición (Editor Studio) y análisis de siete videos de referencia

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: analizar en orden cinco videos de Santiago Muñoz sobre edición y animación con IA (más dos de contexto), buscar cada skill en GitHub, y preparar una skill propia de edición de video, separada de Vox y Pizarra pero conectada con ellas y con las de X e Historias; «genera un plan completo y pregúntame absolutamente todo».
- Cambios: solo documentación; no se creó ninguna skill ni se cambió código. `docs/REFERENCIAS-EXTERNAS.md` suma el análisis de los siete videos, la skill de GitHub que corresponde a cada uno con el commit leído, el estado de sus licencias (la mayoría sin licencia: se toma el método y no el código), lo que se propone adoptar, los choques con decisiones anteriores de Emi (video generado, personaje) y lo comprobado en este entorno. `docs/PLAN-EDITOR.md` (nuevo) trae la propuesta completa: qué es, piezas, flujo con compuertas, los tres niveles y cómo se sugiere uno, conexión entre skills, aprendizaje semanal, configuración paso por paso, fases, riesgos y 45 preguntas para Emi.
- Archivos: `docs/REFERENCIAS-EXTERNAS.md`, `docs/PLAN-EDITOR.md` (nuevo) y este registro.
- Verificación: transcripciones de seis de los siete videos obtenidas con Apify (0.03 USD) y leídas completas → hecho; el séptimo (Warp) no tiene subtítulos, solo se leyó su descripción; los videos no se vieron. Trece repositorios clonados en lectura y leídos sin ejecutar → hecho. HyperFrames 0.9.34: instalación y render de prueba 1080×1920 de 2 s en 2.7 s → aprobado (con la biblioteca de animación local; cargada de internet falla). Dominios probados: Kie, ElevenLabs, Apify, Google Fonts y Gemini alcanzables; YouTube, AssemblyAI, OpenAI, Higgsfield, Pixabay, TikTok, Instagram y la descarga directa de Drive bloqueados. Box encendido. No comprobado: Kling ni Scribe con gasto real; ninguna edición de un video de Emi. Pruebas del repositorio → aprobadas (ver commit).
- Pendiente: respuestas de Emi a las 45 preguntas; un crudo de prueba; decidir transcripción y forma de recibir los crudos. La comparación Obsidian/Notion se abrió como sesión aparte, a pedido de Emi; no forma parte de este repositorio.
## 2026-11-11 · Paquete de Vox Studio para la app: auditoría y enlaces corregidos

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: auditar a fondo antes de darle el texto para que otra IA suba la skill a la app de Claude.
- Cambios: el empaquetador corrige los dos enlaces de `espacios/ESTILOS.md` que en el paquete apuntaban fuera, y ahora se niega a entregar un paquete con cualquier enlace roto.
- Archivos: `tools/empaquetar_vox.py` y este registro.
- Verificación: paquete regenerado y descomprimido en limpio: nombre y descripción dentro de los límites de la app (10 y 457 caracteres), 0 enlaces rotos (antes 2), sin claves, correos ni archivos de medios, 411 KB sin comprimir; `vox.py espacios` y `validar` del ejemplo funcionan desde el paquete → aprobado. Subida a la app → no ejecutado (requiere la sesión de Emi).
- Pendiente: subir `dist/vox-studio.zip` a la app; fusionar este arreglo a `main`.

## 2026-11-11 · Vox Studio 0.12.0: Flow Music como complemento opcional de la música

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: analizar si las herramientas de su suscripción Google AI Pro mejoran los videos, crear la carpeta de Drive y automatizar Flow Music; tras comparar los dos demos: «me gusta más la A, pero puedes complementar con la B».
- Cambios: `musica.archivo` y `musica.origen` en el guion para montar una pista externa: `recortar_pista` salta el silencio inicial, corta a la medida, desvanece el final y la deja al nivel de la de código; el origen es obligatorio y queda con su huella en `estados/musica.json`. La música de código sigue siendo la opción por defecto. Guía nueva `FLOW-MUSIC.md` (decisión de Emi, cuándo proponerla, cómo conseguir la pista con su sesión en el box y sus límites) y script `scripts/box/subir_drive.mjs` para subir del box a Drive.
- Archivos: `skills/vox-studio/{SKILL.md,CATALOGO.md,TECNICA.md,FLOW-MUSIC.md,scripts/vox.py,scripts/test_vox.py,scripts/box/subir_drive.mjs}`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas de vox-studio 73/73 (dos nuevas) → aprobado. Con ejecución real: pista instrumental pedida en Flow Music con la sesión de Emi en su box, descargada en WAV, subida a la carpeta de Drive «Vox Studio - Música (Flow Music)» y traída aquí → aprobado; demo 2 rendido con ella (−14.03 LUFS, música 16.9 LU bajo la voz, sin avisos) y entregado junto al de música de código; `armar` con `musica.archivo` en el demo → volumen calculado igual que en la prueba manual; demo devuelto a música de código. No comprobado: cuántos créditos de Flow Music gasta cada pista; la API de Gemini (Lyria) no está conectada; Colab se analizó y no se conectó (sus reglas prohíben el túnel que haría falta y ningún video lo necesita).
- Pendiente: fusionar a `main`; que Emi suba el paquete actualizado a la app.

## 2026-11-11 · Vox Studio 0.11.0: guía del momento exacto para 3D, tratamientos, Blender y ComfyUI

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, tras ver el demo con 3D: «este último me gustó menos. Debes tener perfecta y bien razonada la guía para saber el momento perfecto de cuándo usar cada cosa».
- Cambios: `TRES-D.md` reescrita como procedimiento de decisión: el estilo es el recorte ilustrado y la respuesta por defecto es no; cinco preguntas en orden (qué dice la voz, si el movimiento es la idea, qué se pierde, si es el mejor momento del video, si Emi lo eligió); tabla del momento de cada recurso con la escena donde va, cuándo no va y qué usar en su lugar; ejemplos razonados y reglas por espacio. El validador lo exige: como mucho una escena con 3D por video, cada objeto solo en las funciones que le corresponden, ninguno en `opinion` ni `cierre`, `porque` también en `secuencia`, un solo tratamiento por video; más de uno solo con el pedido de Emi escrito en `excepcion_3d`. Avisos nuevos: barras demasiado parecidas, tratamiento sobre algo que no es foto real, 3D sin `alternativa_plana`. Comando nuevo `comparar`: deja la escena con el recurso y en plano lado a lado para que Emi elija antes de rendir; queda como compuerta en `SKILL.md`. El demo 2 volvió a recortes ilustrados.
- Archivos: `skills/vox-studio/{SKILL.md,TRES-D.md,CATALOGO.md,TECNICA.md,scripts/vox.py,scripts/test_vox.py}`, `docs/REFERENCIAS-EXTERNAS.md`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas de vox-studio 71/71 (cinco nuevas: momento de cada objeto, uno por video y excepción, un tratamiento, avisos, comparar) → aprobado; pizarra-studio, milla-video-studio e `ia/test_guard.py` → aprobado; `tsc --noEmit` → aprobado; el guion de ejemplo sigue siendo válido. `comparar` con ejecución real en tres escenas del demo (monedas contra recorte, barras contra cifra, semitono contra ilustración): 15 s por escena → aprobado, y en las tres la versión plana se ve mejor, que es lo que Emi notó. El guion del demo con 3D ya no pasa `validar` (cuatro escenas con 3D, una en opinión y otra en cierre) → rechazado, como debe; devuelto a recortes → válido, rendido sin avisos (20.97 s, −14.05 LUFS).
- Pendiente: que Emi confirme qué fue lo que menos le gustó (la interpretación anotada en los aprendizajes es de Claude); que vea la comparación y el demo restaurado; fusionar a `main`.

## 2026-11-11 · Vox Studio 0.10.1: el resaltado cubre las tildes y verificación final del demo

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: auditar a profundidad, arreglar y mejorar (cierre de la auditoría del 3D, Blender y ComfyUI).
- Cambios: la caja del resaltado del titular sube cuando la palabra lleva mayúscula con tilde o Ñ, y cada línea se pinta encima de la siguiente (en la portada «CÓDIGO» perdía la tilde). Dos lecciones nuevas en los aprendizajes. La entrada anterior del registro se completó con el resultado del render final.
- Archivos: `skills/vox-studio/plantilla/src/Vox.tsx`, `skills/vox-studio/TECNICA.md`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: `tsc --noEmit` → aprobado; pruebas de vox-studio 66/66, pizarra-studio, milla-video-studio e `ia/test_guard.py` → aprobado; portada y render completo del demo 2 con la corrección: tilde dentro de la caja, sin avisos de audio ni de imagen; `revisar`, informe firmado y `cierre` → aprobado.
- Pendiente: que Emi vea y escuche el demo; probar ComfyUI con un servidor real; fusionar a `main`.

## 2026-11-11 · Vox Studio 0.10.1: revisión independiente del 3D, Blender y ComfyUI (14 fallas) corregida

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: «al final audita a profundidad, arregla y mejora» lo implementado de 3D, sombreadores, Blender y ComfyUI.
- Cambios: (1) los colores horneados ya son los de la marca: sin mapeo de tonos, luces que dan el color exacto en la cara iluminada y sombreador que escribe papel, tinta y acento tal cual; (2) el horno arma y comprueba en `out/` y mueve de una vez, con marca `.listo`: un horneado vacío, incompleto o interrumpido ya no queda como bueno; (3) Blender centra y gira modelos con nodo padre; (4) el giro de Blender es constante (sin fotogramas clave); (5) un objeto 3D en la primera escena se hornea en el tramo que el compositor muestra y ya no se congela; (6) la firma de caché incluye el código que dibuja y se borra lo horneado que nadie pide; (7) repetir un giro en la misma carpeta limpia los cuadros anteriores; (8) `--out` de `blender` se valida antes de rendir (dentro de `public/`, `.png` o carpeta) y se comprueba que Blender escribió todo; (9) acabado real: una pieza sin material recibe el color de acento; (10) `validar` rechaza valores infinitos, `resaltar` fuera de rango y monedas fuera de 2 a 8; (11) una foto real tratada conserva su marco y la portada usa la imagen tratada; (12) `comfy` valida dirección (https, o http solo local) y flujo también en seco, y verifica que lo bajado sea una imagen; (13) una textura que no carga cancela el render en vez de dejar un PNG vacío; (14) las monedas aparecen sobre la pila sin salirse del lienzo ni dejar una pila fantasma; (15) documentos alineados con el código; (16) el resaltado del titular cubre las mayúsculas con tilde o Ñ.
- Archivos: `skills/vox-studio/{SKILL.md,TRES-D.md,TECNICA.md,plantilla/src/Tres.tsx,plantilla/src/Root.tsx,plantilla/src/Vox.tsx,scripts/vox.py,scripts/blender_objeto.py,scripts/test_vox.py}`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas de vox-studio 66/66 (seis nuevas, una por grupo de fallas) → aprobado; pizarra-studio, milla-video-studio y `ia/test_guard.py` → aprobado; `tsc --noEmit` → aprobado. Blender con ejecución real: glTF con nodo padre trasladado centrado y girando en 8 cuadros; cubo con giro de 8 cuadros idéntico cada 90° (diferencia 0.0); `.obj` sin materiales en acabado real con color medio (239, 88, 40) → aprobado. Demo 2 horneado y rendido completo dos veces tras las correcciones (20.97 s, −14.05 LUFS, pico −2.40 dBTP): sin avisos de audio ni de imagen; colores medidos en los PNG horneados: acento (255, 90, 31), tinta (32, 24, 15), papel (244, 236, 214) → iguales al perfil; lo horneado anterior se borró solo. La revisión de las hojas mostró una falla más, ajena al 3D: la tilde de una palabra resaltada quedaba fuera de su caja → corregida en `Vox.tsx` y comprobada en el render final. `revisar` + informe firmado + `cierre` → aprobado. Paquete para la app regenerado → aprobado. ComfyUI contra un servidor real → no ejecutado (no hay servidor).
- Pendiente: que Emi vea y escuche el demo; la entrada desde abajo cruza 0.2 s la franja del subtítulo (menor); probar ComfyUI cuando Emi tenga servidor; fusionar a `main`.

## 2026-11-11 · Vox Studio 0.10.0: 3D, sombreadores, Blender y ComfyUI, solo cuando hacen falta

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: implementar 3D, sombreadores, Blender y ComfyUI «de manera perfecta y cuando sea necesario, para eso hay que razonar»; al final auditar a profundidad, arreglar y mejorar.
- Cambios: guía de decisión `TRES-D.md` (qué necesita la escena → qué recurso, señales de que no va). Escenas con `objeto3d` (moneda, monedas, barras, caja, globo; Three.js con colores del espacio y contorno de tinta) y `tratamiento` (semitono, duotono, por sombreador) que exigen un `porque` escrito; las barras exigen valores reales y `fuente`; `validar` avisa si más de una de cada tres escenas lleva 3D. Lo que necesita WebGL se hornea aparte (composición `Horno`) y el video principal solo pega imágenes. Campo `secuencia` para objetos que giran. Comandos `blender-instalar`, `blender` (texto, moneda, caja o modelo propio; acabado plano o real; imagen o giro) y `comfy` (servidor de Emi por `COMFY_URL`; sin servidor se detiene). La auditoría de imagen mira la última escena ya asentada. Las referencias externas pasan estos recursos de «descartado» a «adoptado con condiciones». Pizarra Studio 0.3.1 aclara que ahí no se usan.
- Archivos: `skills/vox-studio/{SKILL.md,CATALOGO.md,TECNICA.md,TRES-D.md,plantilla/package.json,plantilla/package-lock.json,plantilla/.gitignore,plantilla/src/Root.tsx,plantilla/src/Vox.tsx,plantilla/src/Tres.tsx,scripts/vox.py,scripts/blender_objeto.py,scripts/test_vox.py}`, `skills/pizarra-studio/SKILL.md`, `docs/{REFERENCIAS-EXTERNAS.md,VALIDACION.md}`, `espacios/APRENDIZAJES.md`, `tools/empaquetar_vox.py` y este registro.
- Verificación: pruebas de vox-studio y pizarra-studio → aprobado; `tsc --noEmit` → aprobado; `ia/check_skill.py` → aprobado; demo 2 reconstruido sin gasto con dos objetos 3D, una foto tratada, un texto y una moneda de Blender, rendido completo (4 min 29 s, −14.05 LUFS) → aprobado técnicamente, con un aviso de imagen en la última escena que se está comprobando. ComfyUI contra un servidor real → no ejecutado (no hay servidor; solo servidor simulado en pruebas). Revisión independiente del código nuevo → en curso al hacer este commit.
- Pendiente: corregir lo que encuentre la revisión independiente; confirmar el aviso de la última escena; que Emi vea el demo; fusionar a `main`.

## 2026-11-11 · Vox Studio 0.9.0 y Pizarra Studio 0.3.0: mejoras tomadas de cuatro referencias de X

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: leer y analizar cuatro publicaciones de X y, si algo mejora las skills de video, implementarlo todo, auditar a fondo y corregir.
- Cambios: análisis completo en `docs/REFERENCIAS-EXTERNAS.md` (qué se adoptó, qué ya estaba y qué se descartó con motivo). Vox Studio: `funcion` obligatoria por escena (primera gancho, última cierre, al menos una opinión); `ganchos_propuestos` y `gancho_elegido`; una cifra sin `fuente` en su escena es error; el tempo de la música se ajusta ±8 % a los cambios de escena; aviso de audio plano; resortes distintos para titular, recorte y rótulo; los recortes ya no cruzan el titular al entrar (`sube`, sello desde 1.25×); línea de fuente legible; comandos `revisar` (hojas de transiciones y de tamaño teléfono + `out/revision.json`) y `referencia`; `cierre` exige la revisión del render actual; `out/manifiesto.json`. Pizarra Studio: `revisar`, la misma exigencia en `cierre`, manifiesto, función por escena en el storyboard y tempo ajustado.
- Archivos: `docs/REFERENCIAS-EXTERNAS.md`, `skills/vox-studio/{SKILL.md,CATALOGO.md,TECNICA.md,plantilla/guion.ejemplo.json,plantilla/src/Vox.tsx,scripts/vox.py,scripts/sonido.py,scripts/test_vox.py}`, `skills/pizarra-studio/{SKILL.md,scripts/pizarra.py,scripts/test_pizarra.py}`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas de vox-studio 49/49 y de pizarra-studio 21/21 → aprobado; `tsc --noEmit` → aprobado; demo 2 reconstruido sin gasto y rendido tres veces: sin avisos de audio ni de imagen; la hoja de transiciones nueva mostró dos fallas reales (recorte sobre el titular, fuente ilegible en teléfono) → corregidas y comprobadas en el render siguiente; `cierre` sin revisión → rechazado, con revisión firmada → aprobado; `revisar` en una producción de pizarra → aprobado. Los videos adjuntos a las publicaciones no se vieron; el repositorio de «475 videos» no se pudo verificar (el enlace es un Discord).
- Pendiente: formatos 1:1 y 16:9 en Vox Studio (propuesto, sin hacer); que Emi vea y escuche; fusionar a `main`.

## 2026-11-11 · Vox Studio 0.8.3 y Pizarra Studio 0.2.1: qué hacer si se llaman donde no se puede producir

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: actualizar el paquete de la skill para la app y añadir instrucciones por si la ejecuta mal o solo en Claude (sin terminal).
- Cambios: Vox Studio sustituye «Dónde funciona» por una tabla de situaciones (con todo, sin llaves, sin repositorio, app sin terminal, pedido de pizarra) con qué hacer y qué decirle a Emi, reglas de honestidad y un paquete de traspaso para continuar en Claude Code. Pizarra Studio añade la misma regla. El paquete para la app incluye ahora la guía de entrevista de pizarra (`pizarra/PIZARRA.md` y su ejemplo de brief).
- Archivos: `skills/vox-studio/SKILL.md`, `skills/pizarra-studio/SKILL.md`, `tools/empaquetar_vox.py` y este registro.
- Verificación: `ia/check_skill.py` de ambas skills → aprobado; paquete generado y descomprimido en limpio: `vox.py espacios`, `validar` del ejemplo y enlaces internos existentes → aprobado; pruebas de vox-studio y pizarra-studio → aprobado. Subida a la app → no ejecutado (solo puede hacerla Emi).
- Pendiente: que Emi sustituya la copia de la app; fusionar a `main`.

## 2026-11-11 · Pizarra Studio 0.2.0: revisión independiente (15 fallas) corregida

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: fusionar a `main` con la skill terminada antes del primer video.
- Cambios: `pizarra.py` reescrito con las 15 correcciones de una revisión independiente: (1) `voz --execute` exige entrevista aprobada y que Emi haya pedido la voz del espacio antes de gastar; (2) medición, cuadros de prueba y render usan la misma línea de tiempo (modo B con voz); (3) una cama sin sonido ya no satura la mezcla y la respuesta «sin efectos» apaga los efectos; (4) formato y duración del brief se interpretan antes de rendir y aceptan «horizontal 16:9», «45 a 60», «1:00», «1 minuto»; (5) aviso si la voz se corta o el video sobra; (6) en estilos la marca lleva estilo, sin mascota ni persona y subtítulos con tiempos reales; (7) respuestas que no son texto no cuentan; (8) `proyecto` se arma aparte, se renombra al final y solo acepta `productions/<espacio>/`; (9) el motor vive en `~/.cache/pizarra-studio/motor`, se rechaza si tiene archivos modificados y cada producción anota su commit; (10) se borran entregables anteriores al empezar y los temporales siempre; (11) la medición no ensucia `stills/`; (12) el navegador se busca en más rutas y solo se devuelve si existe; (13) import con mensaje claro si falta Vox Studio; (14) ejemplo y textos alineados con «sin personaje», `musica` antes de `qa`; (15) límites y tiempo máximo en `qa`, primera escena en 0, ganancia final calculada desde una sola fuente.
- Archivos: `skills/pizarra-studio/{SKILL.md,brief.ejemplo.json,scripts/pizarra.py,scripts/test_pizarra.py}`, `espacios/{ESTILOS.md,APRENDIZAJES-PIZARRA.md}`, `docs/VALIDACION.md` y este registro.
- Verificación: pruebas de pizarra-studio 19/19 → aprobado; flujo real completo con el motor reinstalado en su carpeta nueva (proyecto, voz desde caché sin gasto, música, cuadros, render de prueba: 22.8 s, −14.36 LUFS, pico −2.23 dBTP) → aprobado técnicamente, con el aviso esperado de que la escena de prueba no sigue a la voz; `render` sin entrevista → rechazado, como debe.
- Pendiente: primer video real; modo historia y render horizontal completo sin probar.

## 2026-11-11 · Pizarra Studio 0.1.2: los cinco estilos probados y duración medida en ambos motores

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: fusionar a `main`; dejar la skill terminada antes del primer video.
- Cambios: `musica` sin `--segundos` no sabía leer la duración en el motor de estilos (lo imprime distinto) y fallaba: `duracion_del_video` lee ambos formatos y no ensucia `stills/`; prueba añadida.
- Archivos: `skills/pizarra-studio/scripts/{pizarra.py,test_pizarra.py}`, `docs/VALIDACION.md` y este registro.
- Verificación: pruebas de pizarra-studio 14/14 → aprobado; cuadros reales de acuarela, acuarela viva, cuaderno (vertical) y minimal (horizontal) con la marca de Castorena, revisados como imagen → aprobado; render técnico completo del motor de estilos: 43.0 s, 1080×1920, −14.11 LUFS, pico −2.32 dBTP, sin avisos → aprobado técnicamente.
- Pendiente: integrar la revisión independiente del código (en curso); modo historia y render horizontal completo sin probar; primer video real.

## 2026-11-11 · Pizarra Studio 0.1.1: preferencias permanentes de Emi y entorno

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026, respuestas a las preguntas de arranque: estilo «decidir en cada video», personaje «sin personaje», voz «la del espacio», música «preguntarme en cada video».
- Cambios: `espacios/PREFERENCIAS-PIZARRA.json` guarda sus respuestas permanentes y `proyecto` las escribe en el brief para no repetirlas; el estilo y la música se preguntan siempre. La skill cambia la regla del personaje (la vida la dan la mano, los objetos y la cámara). `espacios/ESTILOS.md` pasa de «punto de partida» a «sugerencia». Entorno `videos-ia-skill-milla`: el script de configuración instala el motor de pizarra con `pizarra.py instalar` (aprobado por Emi en la tarjeta).
- Archivos: `espacios/{PREFERENCIAS-PIZARRA.json,ESTILOS.md,APRENDIZAJES-PIZARRA.md}`, `skills/pizarra-studio/{SKILL.md,scripts/pizarra.py,scripts/test_pizarra.py}` y este registro.
- Verificación: pruebas de pizarra-studio 13/13 → aprobado; `pizarra.py instalar` ejecutado desde la carpeta donde arranca el script del entorno → aprobado; el script completo en un arranque nuevo → no ejecutado.
- Pendiente: primer video real; fusionar a `main`.

## 2026-11-11 · Pizarra Studio 0.1.0 (candidata): videos dibujados a mano con las mismas reglas

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 11/11/2026: analizar el video «Contraté a Claude como animador» y el material de Drive; cuando pida estilo pizarra, producirlo de esa forma, en un apartado propio, con los mismos espacios, la misma llave, entrevista completa siempre, todo documentado en GitHub y utilizable por cualquier IA; «tienes mi permiso para todo».
- Cambios: (1) Nueva skill `skills/pizarra-studio/` con `scripts/pizarra.py`: instala el motor público `santmun/video-pizarra` fijado al commit `dc6adc4` (no se copia su código: el repositorio no tiene licencia), crea producciones por espacio con la marca traducida al motor, controla la entrevista de 17 preguntas y las dos aprobaciones de Emi, narra con la voz del espacio y entrega tiempos por escena, compone música por código con rejilla de beats exacta, genera cuadros de prueba con guía de TikTok, rinde, mezcla (voz al frente, efectos con picos limitados), lleva a −14 LUFS midiendo y audita. Reutiliza voz, saldos, niveles, espacios y aprendizajes de Vox Studio. (2) `espacios/ESTILOS.md` (qué estilo proponer) y `espacios/APRENDIZAJES-PIZARRA.md`. (3) Vox Studio 0.8.2 remite a Pizarra Studio cuando el pedido es de pizarra. (4) Reglas comunes, con permiso expreso de Emi en este encargo: `ia/politica.json` añade dos controles previos al commit (pruebas y `check_skill` de Pizarra Studio); `ia/REGLAS.md` regenerado. (5) Entorno en la nube: se propone añadir la instalación del motor al script de configuración.
- Archivos: `skills/pizarra-studio/**`, puentes en `.claude/skills/` y `.agents/skills/`, `espacios/{ESTILOS.md,APRENDIZAJES-PIZARRA.md,README.md}`, `skills/vox-studio/SKILL.md`, `tools/empaquetar_vox.py`, `ia/politica.json`, `ia/REGLAS.md`, `README.md`, `docs/VALIDACION.md` y este registro.
- Verificación: pruebas de pizarra-studio 12/12 → aprobado; pruebas de vox-studio 43/43 y `ia/test_guard.py` → aprobado; prueba técnica real en pizarrón con la marca del espacio personal (voz de 212 caracteres, música por código, efectos): 22.8 s, 1080×1920, −14.39 LUFS, pico −2.31 dBTP, sin avisos → aprobado técnicamente; cuadros del motor de estilos con la marca de Castorena → aprobado. Fuente del análisis: transcripción y descripción del video de YouTube y texto del PDF de Drive (un manual de 19 páginas de la misma skill); la imagen del video no se vio.
- Pendiente: respuestas de Emi sobre estilo y personaje por espacio; primer video real con entrevista y storyboard aprobados; probar acuarela, acuarela viva, cuaderno, modo historia y formato horizontal; fusionar a `main`.

## 2026-11-10 · Vox Studio 0.8.1: paquete para claude.ai

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: tener la skill actualizada en Claude para solo llamarla.
- Cambios: `tools/empaquetar_vox.py` genera `dist/vox-studio.zip` (fuera de git) con la skill y una copia de `espacios/` dentro, enlaces ajustados y validado con `ia/check_skill.py`; `vox.py` usa los espacios empaquetados cuando existen; la skill explica qué hace en claude.ai y qué solo en Claude Code.
- Archivos: `tools/empaquetar_vox.py`, `skills/vox-studio/scripts/vox.py`, `skills/vox-studio/SKILL.md`, `.gitignore` y este registro.
- Verificación: paquete generado (92 KB, 34 archivos), descomprimido en limpio: `vox.py espacios` y `validar` del ejemplo → aprobado; pruebas de vox-studio 43/43 → aprobado. Subida a claude.ai → no ejecutado: solo puede hacerla Emi desde la configuración de la app.
- Pendiente: que Emi suba el .zip; fusionar este cambio a `main`.

## 2026-11-10 · Vox Studio 0.8.0: auditoría de imagen, titular en bloque, referencia técnica y control previo al commit

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: fusionar a `main`; comprobar el audio en cada video; castorena.com.mx es su despacho; «Perfecto» a que las pruebas de Vox Studio corran antes de cada commit; seguir mejorando y documentar todo de forma técnica.
- Cambios: (1) Reglas comunes, con confirmación expresa de Emi: `ia/politica.json` añade dos controles previos al commit (pruebas de Vox Studio al tocar `skills/vox-studio/` o `espacios/`, con comprobación de dependencias, y `check_skill` de su SKILL.md); `ia/REGLAS.md` regenerado. (2) `render` audita la imagen (`out/auditoria-video.json`): formato del archivo, contenido bajo la interfaz de TikTok y cuadros vacíos; al estrenarla detectó contenido bajo los botones de la derecha en tres escenas y se corrigió con un margen derecho de 900 px en esa franja. (3) Titular en bloque: cada línea llena el ancho útil. (4) Codificación con CRF 16, JPEG 95 y BT.709. (5) `skills/vox-studio/TECNICA.md` documenta formato, línea de tiempo, composición, cadena de audio, imágenes, auditorías y costos con los valores del código. (6) Castorena: despacho confirmado; regla de pedir la escucha de Emi en cada video.
- Archivos: `ia/politica.json`, `ia/REGLAS.md`, `skills/vox-studio/scripts/{vox.py,test_vox.py}`, `skills/vox-studio/plantilla/src/Vox.tsx`, `skills/vox-studio/{SKILL.md,TECNICA.md}`, `espacios/castorena/{perfil.json,MARCA.md,aprendizajes.md}`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado; pruebas de vox-studio 43/43 → aprobado; pruebas de milla-video-studio → aprobado; `tsc --noEmit` → aprobado; demo 2 reconstruido sin gasto: 20.97 s, H.264 1080×1920 30 fps, −14.04 LUFS, pico −2.36 dBTP, 0 % de contenido en zonas tapadas, sin avisos de audio ni de imagen → aprobado técnicamente; hoja de fotogramas revisada por la IA → aprobado. Escucha de Emi del demo: «están bien» (10/11/2026).
- Pendiente: primer video real (Emi lo pedirá en una sesión nueva); nombre y @ de TikTok.

## 2026-11-10 · Vox Studio 0.7.0: cierre, ritmo, oficio del guion y guía de TikTok

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: confirmar que las mejoras están documentadas y en la skill; auditar y mejorarla para que los videos queden bien.
- Cambios: cierre automático al terminar la voz (sello con el llamado del espacio y flecha a comentarios; 1.5 s de cola); pulso del recorte a media escena en escenas de más de 5 s; `validar` emite avisos de oficio no bloqueantes (gancho, escenas largas, duración total, escenas sin imagen, cifras sin fuente, keywords repetidos) y `armar` avisa de escenas de más de 7 s en la voz real; `render` entrega `out/hoja-tiktok.png` con las zonas que tapa la interfaz de TikTok. `cierre` añadido a los cuatro perfiles.
- Archivos: `skills/vox-studio/scripts/{vox.py,test_vox.py}`, `skills/vox-studio/plantilla/src/Vox.tsx`, `skills/vox-studio/{SKILL.md,CATALOGO.md}`, `espacios/*/perfil.json`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: se comprobó que `plantilla/src/` es idéntica a la del demo (todas las mejoras viven en la skill); pruebas 42/42 → aprobado; `tsc --noEmit` → aprobado; demo 2 reconstruido sin gasto: 20.97 s, −14.04 LUFS, pico −2.36 dBTP, sin avisos de audio; transiciones revisadas cuadro por cuadro y hoja con guía de TikTok revisada: todo el contenido dentro de la zona visible → aprobado. Escucha de Emi → no ejecutado.
- Pendiente: los mismos de la versión 0.6.0.

## 2026-11-10 · Vox Studio 0.6.0: segunda auditoría independiente (15 fallas) y niveles de audio

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: «audita de fondo, corrige errores».
- Cambios: Audio: la narración se normaliza a −16 LUFS, la música se coloca 17 LU por debajo con ganancia calculada, los ocho efectos salen al mismo nivel (−20 dBFS RMS) y afinados a la tonalidad, y el master pasa a ganancia fija con limitador; la auditoría mide cada efecto respecto a la voz y la ganancia del master. Música: todos los ánimos respiran por escena y `serio` ya no recibe golpes. Sello: sincronizado con su sonido, anclado a la esquina del recorte, exige `sonido` y no va en la primera escena. Seguridad y robustez: `reciclar --como` y `foto-bajar --out` no salen de la producción; índice validado; descarga con tope de 15 MB y comprobación de que es imagen; tipos inesperados en el guion ya no rompen el validador. Biblioteca: el id incluye el sha, `catalogar` valida el guion y crea la carpeta. Commons: miniaturas resueltas al archivo real y solo `/wikipedia/commons/`. Propuesta de sonido con límites de palabra («decreto» ya no vota gimnasio). `imagen --perfil E` aplica el estilo del espacio. Documentación alineada con el código.
- Archivos: `skills/vox-studio/scripts/{vox.py,sonido.py,test_vox.py}`, `skills/vox-studio/plantilla/src/Vox.tsx`, `skills/vox-studio/{SKILL.md,CATALOGO.md}`, `biblioteca/**`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas 40/40 → aprobado; `tsc --noEmit` → aprobado; demo 2 reconstruido sin gasto y rendido: −14.04 LUFS, pico −2.41 dBTP, voz −16.12 LUFS, música 16.9 LU bajo la voz, efectos −5.7 dB respecto a la voz, master −1.1 dB, sin avisos → aprobado técnicamente; sellos revisados como imagen → aprobado. Escucha de Emi → no ejecutado.
- Pendiente: añadir las pruebas de vox-studio al control previo al commit (cambia `ia/politica.json`; requiere confirmación de Emi).

## 2026-11-10 · Vox Studio 0.5.1: auditoría de fondo, solo video y cuentas por red

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: fusionar a `main`; `@emilianomilla_` es de X y la cuenta de TikTok aún no existe; «no combinar cosas, aquí es puro video»; auditar de fondo y corregir errores.
- Cambios: (1) El guion de ejemplo no pasaba su validador: las entradas y transiciones automáticas ahora se apartan de las que el guion fija (antes y después), y el ejemplo tiene su prueba. (2) La sección «Puente con x-viral» se sustituye por «Solo video»: esta skill no redacta ni programa publicaciones. (3) Espacio personal: `handle` vacío (no hay TikTok) y `cuentas.x` con `@emilianomilla_`; el @ de X no se muestra en los videos. (4) `README.md` presenta Vox Studio y `docs/VALIDACION.md` registra el render ya comprobado y los controles de la skill.
- Archivos: `skills/vox-studio/scripts/{vox.py,test_vox.py}`, `skills/vox-studio/SKILL.md`, `skills/vox-studio/plantilla/guion.ejemplo.json`, `espacios/personal/{perfil.json,MARCA.md}`, `espacios/APRENDIZAJES.md`, `README.md`, `docs/VALIDACION.md` y este registro.
- Verificación: pruebas de vox-studio 33/33 → aprobado; flujo desde un proyecto nuevo (`proyecto`, `npm ci`, `tsc`, cuadro del video y portada) sin gasto → aprobado; `validar` del ejemplo → aprobado.
- Pendiente: integrar la segunda revisión independiente del código (en curso); las pruebas de vox-studio no corren en el control previo al commit porque añadirlas cambia `ia/politica.json`, que requiere confirmación de Emi.

## 2026-11-10 · Vox Studio 0.5.0: Apify de punta a punta y puente con x-viral

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: «ya tengo el token de Apify, continúa con todo» (tras consultarle la petición de la sesión de x-viral).
- Cambios: `foto-bajar` lee autor y licencia de la ficha de Wikimedia Commons y, si su API limita, sigue con `--licencia` manual; cabecera de cliente genérica en las peticiones. Skill: preferencia de licencias (dominio público, CC0, CC BY; BY-SA con aviso a Emi) y sección «Puente con x-viral». Espacio personal: `handle` `@emilianomilla_`. Entorno `videos-ia-skill-milla`: se autorizaron `upload.wikimedia.org` y `commons.wikimedia.org`.
- Archivos: `skills/vox-studio/scripts/{vox.py,test_vox.py}`, `skills/vox-studio/SKILL.md`, `espacios/personal/{perfil.json,MARCA.md}`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas 31/31 → aprobado. Descarga real de una foto de Commons (4140×2760, CC BY-SA 3.0, autor comprobado en su ficha y vista como imagen) → aprobado. Lectura automática de la licencia: falló dos veces por límite de peticiones (HTTP 429) y funcionó a la tercera; por eso el respaldo manual.
- Pendiente: confirmar que `@emilianomilla_` es también el @ de TikTok; fusionar esta rama a `main` para que el puente de x-viral lea Vox Studio (requiere que Emi lo pida).

## 2026-11-10 · Apify conectado y probado en real

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: usar Apify (entregó el token por el formulario seguro).
- Cambios: `foto` exige un tope de gasto acorde al precio real del actor (0.005 de arranque + 0.05 por página + 0.0023 por foto) y su valor por defecto sube a 0.12 USD; se leen `imageWidth` e `imageHeight` del resultado. Aprendizaje y skill actualizados con el costo medido.
- Archivos: `skills/vox-studio/scripts/{vox.py,test_vox.py}`, `skills/vox-studio/SKILL.md`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas 30/30 → aprobado. Llamadas reales a Apify: la primera, con tope 0.05 USD, falló (abortada por el tope, cobró 0.05); la segunda, con tope 0.12, devolvió 3 candidatas con su página de origen → aprobado. Saldo según Apify tras ambas: 4.895 de 5 USD. Descarga real de una foto (`foto-bajar`) → no ejecutado: el dominio de cada foto debe autorizarse en la red del entorno.
- Pendiente: probar `foto-bajar` en el primer video que necesite una foto real.

## 2026-11-10 · Vox Studio 0.4.0: sonido nuevo por video, auditoría de audio, Apify y biblioteca

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: generar con Apify; que la música se audite y que todo se genere nuevo acorde a cada video; documentar lo que ya existe para reciclarlo solo si de verdad queda.
- Cambios: la música y los efectos se generan con una semilla que sale del texto de cada guion (tonalidad, tempo, progresión, patrón y arreglo por escena distintos; efectos afinados a la tonalidad) y se registran en `estados/musica.json`. `render` audita el audio (música respecto a la voz, sonoridad, pico, efectos faltantes, silencios) y deja `out/auditoria-audio.json`; la música baja a 0.09 para quedar 13.9 LU bajo la voz en el demo. Comandos `foto` y `foto-bajar` para fotos reales con Apify (token en cabecera, tope de gasto, filtro Creative Commons, licencia obligatoria al bajar). Biblioteca: `catalogar`, `biblioteca` y `reciclar`, con `biblioteca/catalogo.json`. Nuevo `skills/vox-studio/CATALOGO.md` con todo lo programado.
- Archivos: `skills/vox-studio/scripts/{vox.py,sonido.py,test_vox.py}`, `skills/vox-studio/plantilla/src/Vox.tsx`, `skills/vox-studio/{SKILL.md,CATALOGO.md}`, `biblioteca/**` (3 recortes del demo 2), `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas de vox-studio 30/30 → aprobado; demo 2 reconstruido sin gasto y rendido: −14.15 LUFS, pico −1.87 dBTP, música 13.9 LU bajo la voz, sin avisos → aprobado técnicamente. Apify: probado con respuesta simulada y en seco; llamada real → no ejecutado (falta el token). Escucha de Emi → no ejecutado.
- Pendiente: token de Apify y una búsqueda real acotada; opinión de Emi sobre cómo suena; petición de la sesión de x-viral (sección «Puente con x-viral» en la skill y @ del espacio personal) sin aplicar hasta que Emi la confirme.

## 2026-11-10 · Vox Studio 0.3.0: música y efectos por código, portada y subtítulos por espacio

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: en cada video analizar de qué va y proponer música, efectos y remates tipo meme creados con código; subtítulos serif para Castorena; portada automática. Sin producir un video nuevo.
- Cambios: `scripts/sonido.py` compone con numpy una pista original por ánimo (`tension`, `energia`, `serio`, `ironia`, `motivacion`) a la medida del video y sintetiza ocho remates sonoros (`boom`, `scratch`, `trombon`, `ding`, `redoble`, `suspenso`, `caja`, `error`); `vox.py sonido GUION` analiza el guion y propone ánimo, efecto por escena y remates, con límites por espacio (los jurídicos no llevan chiste). El guion exige `musica.animo` y al menos un `sonido`. Compositor: remate visual tipo sello, música que baja bajo la voz y sube al final, tipografía de subtítulos por espacio (Gelasio en Castorena) y composición `Portada`; `render` entrega también `out/portada.png`.
- Archivos: `skills/vox-studio/scripts/{sonido.py,vox.py,test_vox.py}`, `skills/vox-studio/plantilla/src/{Vox.tsx,Root.tsx}`, `skills/vox-studio/plantilla/guion.ejemplo.json`, `skills/vox-studio/SKILL.md`, `espacios/*/perfil.json`, `espacios/APRENDIZAJES.md` y este registro.
- Verificación: pruebas de vox-studio 25/25 → aprobado; `tsc --noEmit` → aprobado; el demo 2 existente se reconstruyó con `armar` (sin gastar saldo) y se rindió con música, efectos, remate y portada: 20.2 s, −14.22 LUFS, pico −1.90 dBTP → aprobado técnicamente; portadas de personal y Castorena revisadas como imagen → aprobado. Escucha de la música y los efectos → no ejecutado (la IA no oye audio; la juzga Emi).
- Pendiente: opinión de Emi sobre cómo suenan los cinco ánimos y los ocho efectos; confirmar el despacho Castorena; nombres y @ de los canales.

## 2026-11-10 · Vox Studio 0.2.0: auditoría completa, marca investigada y aprendizaje continuo

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: auditar y corregir todo; «las cosas tiemblan mucho»; imágenes más naturales, más efectos y transiciones; que la skill aprenda de todos los videos; investigar el estilo del PAN y de Castorena en sus sitios y redes oficiales; razonar por espacio.
- Cambios: (1) Movimiento: se eliminó la vibración a 12 fps; flotación lenta, rebotes amortiguados y grano discreto. (2) Transiciones nuevas `barrido` y `rasgado` además del viaje de cámara, con su efecto de sonido; rayos dibujados tras el recorte. (3) Imágenes: estilos `ilustracion` (por defecto), `foto` y `sticker`; modelo `seedream/5-lite-text-to-image` con esquema comprobado; recorte que mide el color real del fondo, quita lo conectado al borde y los huecos idénticos al fondo, con opción magenta. (4) Las 15 fallas de la revisión independiente: zoom continuo entre escenas, textos largos que ya no desbordan, límites de líneas y de notas, fuente en pantalla dentro de zona segura, `armar` para no volver a pagar la voz, estado de imagen ligado a su prompt, errores de red y de ffmpeg con mensaje claro, entrada y transición efectivas validadas, pregunta de cierre narrada, escenas mínimas de 24 frames. (5) Master en dos pasadas y comando `render` (render + master + hoja de fotogramas). (6) Aprendizaje: `espacios/APRENDIZAJES.md` y `espacios/<espacio>/aprendizajes.md`, comandos `aprender` y `aprendizajes`, lectura obligatoria antes de cada guion. (7) Marca por espacio en `MARCA.md`: PAN con colores leídos de pan.org.mx y accionjuvenil.com; Castorena con los de castorena.com.mx y titulares en Gelasio; tipografía de titular por espacio.
- Archivos: `skills/vox-studio/**`, `espacios/**`, puentes de la skill y este registro.
- Verificación: pruebas de vox-studio 20/20 → aprobado; `tsc --noEmit` → aprobado; render real del demo 2 (20.2 s, −14.09 LUFS, pico −1.80 dBTP) con 3 imágenes naturales (dos modelos) → aprobado técnicamente; hoja de fotogramas y un cuadro por espacio revisados por la IA → sin encimados; escucha y aprobación estética de Emi → no ejecutado. Gasto del demo 2: 17.5 créditos de Kie y 132 caracteres de ElevenLabs según los propios proveedores.
- Pendiente: que Emi confirme que castorena.com.mx es su despacho (la investigación no halló práctica laboral-burocrática pública); manual oficial del PAN no localizado; nombres y @ de los canales; música con derechos; token de Apify cuando haga falta una foto real.

## 2026-11-10 · espacios separados y reporte de saldos

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: que cada espacio (personal, MILLA, Castorena, PAN) esté por separado y que en cada video se le diga cuánto queda en ElevenLabs, Kie y Apify; auditar y corregir lo construido.
- Cambios: los perfiles pasan de `skills/vox-studio/perfiles.json` a `espacios/<espacio>/perfil.json`, con `ideas.md` por espacio; `vox.py proyecto` solo crea producciones en `productions/<espacio>/`. Nuevos `vox.py saldo` y `vox.py cierre DIR` (gastado y restante por proveedor; Apify se informa como no conectado si falta el token). Correcciones visuales tras auditar el demo cuadro por cuadro: subtítulos sin hueco vacío (palabras por decir atenuadas), nota manuscrita que ya no pisa el recorte, recortes más grandes y viñeta más ligera.
- Archivos: `espacios/**`, `skills/vox-studio/scripts/vox.py`, `skills/vox-studio/plantilla/src/Vox.tsx`, `skills/vox-studio/SKILL.md` y este registro.
- Verificación: pruebas de vox-studio 9/9 → aprobado; `vox.py saldo` contra los proveedores reales → aprobado (Kie 232 créditos; ElevenLabs 39,608 de 40,000; Apify no conectado). Render con las correcciones visuales → no ejecutado todavía en este commit.
- Pendiente: integrar la revisión de código independiente y la investigación de marca de PAN y Castorena (en curso); volver a rendir y auditar el demo.

## 2026-11-10 · Vox Studio 0.1.0 (candidato) y entorno en la nube

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 10/11/2026: configurar el entorno en la nube, instalar y mejorar el sistema del video «video-vox», crear shorts estilo Vox con su opinión y humor, con Daniel y Laura como voces y un perfil por espacio (personal, MILLA, Castorena, PAN).
- Cambios: nueva skill `skills/vox-studio/` con compositor Remotion propio (cámara continua sin fades, seis entradas, stickers a 12 fps, resaltador, subtítulos por palabra con tiempos reales del proveedor, fuentes empaquetadas), `scripts/vox.py` (guion con opinión obligatoria, voz ElevenLabs con alineación, imagen Kie nano-banana-2-lite, recorte por croma, SFX sintetizados, master) y cuatro perfiles candidatos. Puentes en `.claude/skills/` y `.agents/skills/`. No se copió código de `santmun/video-vox` (no tiene licencia). Preferencia nueva de Emi registrada: GPT Image solo si es necesario; el freno de `ia/politica.json` no se tocó.
- Archivos: `skills/vox-studio/**`, `.claude/skills/vox-studio/SKILL.md`, `.agents/skills/vox-studio/SKILL.md` y este registro.
- Verificación: `python3 -m unittest discover -s skills/vox-studio/scripts -p 'test_*.py'` → 9/9 aprobado; `tsc --noEmit` → aprobado; render real de un demo de 20.3 s (1080×1920, H.264/AAC, −14.3 LUFS) con 2 imágenes Kie (8 créditos) y 331 caracteres de voz → aprobado técnicamente, hoja de fotogramas revisada por la IA; escucha y aprobación estética de Emi → no ejecutado. El compositor de MILLA también rindió aquí con el Chromium preinstalado (`--browser-executable=/usr/local/bin/chrome-headless-shell`), lo que resuelve el bloqueo de render anotado en `docs/VALIDACION.md`. Entorno `videos-ia-skill-milla` creado con script de configuración; el script se probó a mano, no en un arranque nuevo.
- Pendiente: aprobación de Emi del demo; nombres y @ de cada canal; cotejar colores de PAN y Castorena con sus manuales; esquema de Seedream; música con derechos; el true peak del master quedó en −0.9 dBTP (objetivo −1.5).

## 2026-11-04 · corrección: puentes de skill con YAML válido

- Agente: Claude Code (sesión en la nube)
- Solicitud: autocorrección de Claude Code al revisar la skill matriz-castorena (4/11/2026).
- Cambios: los puentes `.claude/skills/` y `.agents/skills/` copiaban la descripción sin comillas; si contenía «: » el YAML quedaba inválido (afectaba a tareas-maestria y meta-ads-client-onboarding). Ahora va entre comillas, `ia/check_skill.py` rechaza valores que rompan el YAML y el control previo al commit revisa también los puentes.
- Archivos: `ia/check_skill.py`, `ia/politica.json`, `ia/REGLAS.md`, puentes de skill (si existen) y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado; `python3 ia/verificar.py inicio` → aprobado.
- Pendiente: ninguno.

## 2026-11-04 · corrección: flag de push mal formado

- Agente: Claude Code (sesión en la nube)
- Solicitud: autocorrección de Claude Code al revisar su propio comando (4/11/2026).
- Cambios: la regla que prohíbe forzar el push no atrapaba flags cortos mal formados que contienen `f` o `d` (por ejemplo `-f-never`); el patrón ahora es `-(?!-)\S*[fd]\S*`. Se añadió el caso a las pruebas. Ese push concreto (rama de mes.) fue de avance lineal y no borró historial.
- Archivos: `ia/politica.json`, `ia/REGLAS.md`, `ia/INSTRUCCIONES_PROYECTO.md` y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado; `python3 ia/verificar.py inicio` → aprobado.
- Pendiente: ninguno.

## 2026-11-04 · frenos de git también para Codex, ChatGPT y Gemini

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 4/11/2026: que los frenos de git funcionen también con Codex y ChatGPT, no solo con Claude.
- Cambios: `python3 ia/verificar.py inicio`, que `AGENTS.md` pide ejecutar a cualquier IA al empezar, ahora también activa los hooks de git si faltan (antes solo lo hacía el hook de Claude Code). Así Codex, ChatGPT con terminal y Gemini CLI quedan con los mismos frenos de commit y push. `AGENTS.md` e `ia/INSTRUCCIONES_PROYECTO.md` lo indican.
- Archivos: `ia/verificar.py`, `ia/test_guard.py`, `ia/INSTRUCCIONES_PROYECTO.md`, `AGENTS.md` y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado; `python3 ia/verificar.py inicio` → aprobado.
- Pendiente: ninguno.

## 2026-11-04 · arranque común entre IA (protocolo 1.1.0)

- Agente: Claude Code (sesión en la nube)
- Solicitud: Emi, 4/11/2026: «haz lo que tengas que hacer para que entiendas» las reglas al trabajar.
- Cambios: `python3 ia/verificar.py inicio` resume al empezar rama, último commit y su IA, reglas, registro vigente y hooks de git; en Claude Code corre solo con un hook `SessionStart` y activa los hooks de git si faltan. `ia/PROTOCOLO.md` pasa a 1.1.0; `AGENTS.md`, `GEMINI.md` e `ia/INSTRUCCIONES_PROYECTO.md` indican el comando a las demás IA.
- Archivos: `.claude/settings.json`, `ia/verificar.py`, `ia/test_guard.py`, `ia/PROTOCOLO.md`, `ia/INSTRUCCIONES_PROYECTO.md`, `AGENTS.md`, `GEMINI.md` y este registro.
- Verificación: `python3 ia/test_guard.py` → aprobado; `python3 ia/verificar.py inicio` → aprobado.
- Pendiente: ninguno.

## 2026-11-04 · 1.1.1 · registro obligatorio y trabajo entre IA

- Agente: Claude Code (sesión en la nube; modelo según la sesión)
- Solicitud: Emi, 4/11/2026: auditar y documentar las mejoras, hacerlas funcionar igual con ChatGPT, Gemini u otra IA, y documentar siempre todo cambio, use la IA que use, bajo las mismas reglas.
- Cambios: capa común `ia/` (protocolo común 1.0.0 basado en el de Mes, `REGLAS.md` generadas de `politica.json`, frenos para Claude Code, hooks de git para cualquier IA, workflow `registro-ia.yml`, `INSTRUCCIONES_PROYECTO.md` para ChatGPT y Gemini, plantillas de petición y entrega); `GEMINI.md`; sección «Trabajo entre IA» en `AGENTS.md`; `.claude/settings.json` apunta a `ia/guard.py` (se retira `.claude/hooks/`); auditoría en `ia/AUDITORIA_2026-11-04.md`. Skill 1.1.1: sección «Registro y continuidad entre IA» y nota de portabilidad en `references/claude-code.md`; el método no cambia.
- Archivos: ver `ia/AUDITORIA_2026-11-04.md`, sección «Archivos cambiados».
- Verificación: `python3 ia/test_guard.py` → aprobado; `python3 ia/verificar.py reglas --check` → aprobado; pruebas Python de la skill → aprobado (43); `milla.py secret-scan .` → sin hallazgos; `MANUAL_COMPLETO.md` regenerado.
- Revisión independiente: 17 hallazgos sobre el código común; corregidos los reproducidos, con pruebas de regresión (detalle en `ia/AUDITORIA_2026-11-04.md`).
- Pendiente: activar los hooks de git en cada copia (`sh ia/instalar.sh`); opcionalmente exigir el check `registro-ia` con protección de rama en GitHub.

## 1.1.0 · 2026-11-04

- SKILL.md añade la sección «Terminado y trabajo en Claude Code»: criterio de terminado verificable, entrevista inicial solo para un video nuevo con datos faltantes y pasos de máxima profundidad.
- Nueva referencia `references/claude-code.md`: frenos activos del repositorio, plan y entrevista, reparto en paralelo con un único `project.json`, `/goal`, `/loop` para consultar tareas ya enviadas, navegador y atajos de sesión. Se incluye en `MANUAL_COMPLETO.md`.
- La portada o miniatura queda explícita como entregable con revisión propia de píxeles (SKILL.md y `references/quality.md`), con las mismas reglas de imágenes.
- Versión de la plantilla Remotion alineada a 1.1.0, sin cambios de código ni dependencias.
- No cambian el método, los proveedores preferidos, los validadores ni los criterios de aprobación.

## 1.0.2 · 2026-11-03

- Se añadieron metadatos explícitos de versión, fecha e idioma al frontmatter de la skill.
- Remotion y sus paquetes se actualizaron de `4.0.532` a `4.0.540`; `npm audit --omit=dev` quedó en cero avisos.
- No cambian el método, los proveedores preferidos ni los criterios de aprobación.

## 1.0.1 · 2026-10-04

- Unificación de rutas: el mismo `public/<path>` se valida por hash y se renderiza con Remotion.
- `init-project` crea una producción autocontenida y conserva la negativa a sobrescribir.
- Paridad Python/Remotion para transiciones, escenas, diagramas, cues, palabras y SFX.
- Fish alineado a WAV 44.1 kHz; unidades de true peak explícitas en dBTP.
- Apify consolidado en una sola guía y endpoint vigente; requisitos de Python unificados.
- Informes JSON con hash de los dos MP4 recuperados y suites ampliadas a 43 y 16 pruebas.

## 1.0.0 · 2026-10-04

- Consolidación del estándar vigente y recapitulación con límites de evidencia.
- Skill portable, manual único e instalación sin sobrescritura.
- Kie Lite/Fish con simulación y recuperación por estado.
- Validador de proyectos y auditoría técnica del MP4.
- Plantilla Remotion original y pruebas de regresión.
- Voz Fish V3 pendiente, ChatGPT Image excluido y partículas prohibidas.

Consultar docs/VALIDACION.md para pruebas y límites; la versión no afirma que el diseño nuevo esté aprobado.
