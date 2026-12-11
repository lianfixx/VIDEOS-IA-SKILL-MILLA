"""Pruebas del radar por la API. No usan red, no gastan saldo y no tocan git: todo lo externo se simula.

    python3 -m unittest discover -s cerebro -p 'test_*.py'
"""
import datetime as dt
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import radar  # noqa: E402
import radar_api as ra  # noqa: E402

HOY = dt.date(2026, 11, 30)
FUENTE = "https://creators.instagram.com/blog/recomendaciones"
LICENCIA = "https://pixabay.com/service/license-summary/"


def doc_valido(extra: str = "") -> str:
    partes = ["## Lectura de la semana", "", "Contexto oficial:", "",
              "- **Declaración oficial** (Instagram, guía para creadores): los Reels de más de 3 minutos no se recomiendan.", ""]
    for e in radar.ESPACIOS:
        partes += [f"### {e}", "", f"- **Observación**: en {e} la duración mediana es de 60 s.",
                   "- **Propuesta para probar** (candidato): un video de 45 s con pregunta al frente.", ""]
    partes += ["### Etiquetas: cambios que se proponen (no aplicados; los decide Emi)", "", "- Ninguna esta semana.", "",
               "## Fuentes oficiales revisadas", "", f"- Instagram, recomendaciones: {FUENTE}. Sin fecha visible.", "",
               "## Bibliotecas de sonido revisadas", "", f"- Pixabay: {LICENCIA}. Uso libre sin atribución.", extra]
    return "\n".join(partes)


def respuesta(texto: str, parada: str = "end_turn", busquedas: int = 2, contenedor: str | None = None, modelo: str = ra.MODELO) -> dict:
    contenido = [{"type": "server_tool_use", "id": "s1", "name": "web_search", "input": {"query": "reels"}},
                 {"type": "web_search_tool_result", "tool_use_id": "s1",
                  "content": [{"type": "web_search_result", "url": FUENTE, "title": "t"},
                              {"type": "web_search_result", "url": LICENCIA, "title": "l"}]},
                 {"type": "text", "text": texto}]
    doc = {"model": modelo, "stop_reason": parada, "content": contenido,
           "usage": {"input_tokens": 20000, "output_tokens": 3000, "cache_read_input_tokens": 0, "cache_creation_input_tokens": 0,
                     "server_tool_use": {"web_search_requests": busquedas}}}
    if contenedor:
        doc["container"] = {"id": contenedor}
    return doc


class Decisiones(unittest.TestCase):
    def test_semana_es_la_iso_de_la_fecha_utc_como_la_tarea(self):
        self.assertEqual(ra.semana_de(dt.date(2026, 11, 29)), "2026-S48")     # domingo en México
        self.assertEqual(ra.semana_de(HOY), "2026-S49")                       # la tarea corrió el lunes 03:23 UTC y dejó S49
        self.assertEqual(ra.semana_de(HOY), radar.correr(1, 1.0, HOY, pedir=lambda *a: [])["semana"])

    def test_baja_por_etiqueta_hasta_que_cabe_y_nunca_sube_el_tope(self):
        c = {"tiktok": {f"t{i}": ["milla"] for i in range(4)}, "instagram": {f"i{i}": ["milla"] for i in range(30)}}
        n = ra.elegir_por_etiqueta(c, 0.70)
        self.assertIsNotNone(n)
        self.assertLessEqual(radar.costo_maximo(c, n)["autorizado"], 0.70)
        self.assertGreater(radar.costo_maximo(c, n + 1)["autorizado"], 0.70)
        self.assertEqual(ra.elegir_por_etiqueta({"tiktok": {"a": ["milla"]}, "instagram": {}}, 0.70), radar.POR_ETIQUETA)
        self.assertIsNone(ra.elegir_por_etiqueta({"tiktok": {"a": ["milla"]}, "instagram": {}}, 0.40))   # el mínimo de TikTok es 0.50

    def test_costo_con_tokens_cache_y_busquedas(self):
        uso = {"input_tokens": 1_000_000, "output_tokens": 100_000, "cache_read_input_tokens": 1_000_000,
               "cache_creation_input_tokens": 0, "server_tool_use": {"web_search_requests": 5}}
        self.assertAlmostEqual(ra.costo_de(uso, ra.MODELO), 2.00 + 1.00 + 0.10 + 0.05, places=6)
        self.assertGreater(ra.costo_de(uso, "otro-modelo"), ra.costo_de(uso, ra.MODELO))    # un modelo desconocido se cobra alto
        uso_cc = {"cache_creation_input_tokens": 2_000_000, "cache_creation": {"ephemeral_5m_input_tokens": 1_000_000,
                                                                              "ephemeral_1h_input_tokens": 1_000_000}}
        self.assertAlmostEqual(ra.costo_de(uso_cc, ra.MODELO), 2.50 + 4.00, places=6)

    def test_la_proyeccion_de_una_peticion_normal_cabe_en_el_tope_por_defecto(self):
        p = ra.proyeccion(12000)
        self.assertLess(p, ra.MAX_USD)
        self.assertGreater(p, 0.2)            # es pesimista a propósito

    def test_valida_la_lectura(self):
        self.assertEqual(ra.validar_lectura(doc_valido()), [])
        sin_pan = doc_valido().replace("### pan", "### otro")
        self.assertTrue(any("espacios" in p for p in ra.validar_lectura(sin_pan)))
        sin_tipo = doc_valido().replace("- **Observación**: en milla", "- en milla")
        self.assertTrue(any("sin tipo" in p for p in ra.validar_lectura(sin_tipo)))
        otro_encabezado = doc_valido() + "\n## Extra\n"
        self.assertTrue(any("encabezados" in p for p in ra.validar_lectura(otro_encabezado)))
        sin_fuentes = doc_valido().replace(FUENTE, "sin enlace")
        self.assertTrue(any("sin fuentes" in p for p in ra.validar_lectura(sin_fuentes)))

    def test_quita_numeros_largos_y_marca_enlaces_no_traidos(self):
        largo = " ".join(["4111"] * 4)                                          # armado aquí para no disparar el detector
        t = ra._sin_digitos_largos(f"ver https://help.instagram.com/{'18' * 8}/ y el {largo}.")
        self.assertNotRegex(t, r"\d{13,}")
        self.assertIn("help.instagram.com (identificador numérico omitido)", t)
        self.assertIn("[número omitido]", t)
        texto, buenos, malos = ra.comprobar_enlaces(f"{FUENTE} y https://ejemplo.com/x.", {FUENTE.lower()})
        self.assertEqual((buenos, malos), (1, 1))
        self.assertIn("ejemplo.com (enlace no comprobado).", texto)
        # si no se pudo saber qué trajo la búsqueda, valen solo los dominios oficiales
        self.assertEqual(ra.comprobar_enlaces(f"{FUENTE} https://ejemplo.com/x", set())[1:], (1, 1))

    def test_componer_deja_las_mismas_secciones_que_la_tarea(self):
        datos = radar.correr(5, 1.0, HOY, pedir=lambda *a: [])
        datos["por_etiqueta"] = 5
        texto = ra.componer(datos, doc_valido(), HOY)
        self.assertNotIn(ra.MARCA_BASE, texto)
        self.assertTrue(texto.startswith("# Tendencias · 2026-S49"))
        orden = [l for l in texto.splitlines() if l.startswith("## ")]
        self.assertEqual(orden[-3:], ["## Lectura de la semana", "## Fuentes oficiales revisadas", "## Bibliotecas de sonido revisadas"])
        self.assertIn("Revisó: radar por API", texto)
        self.assertEqual(ra.validar_lectura(texto[texto.index("## Lectura de la semana"):]), [])

    def test_changelog_con_agente(self):
        e = ra.nuevo_estado(HOY, por_etiqueta=8, apify_esperado_usd=0.4, apify_autorizado_usd=0.68, videos=100, lectura=True,
                            costo_usd=0.31, apify_usd=0.38)
        t = ra.entrada_changelog(HOY, e, "123")
        self.assertTrue(t.startswith("## 2026-11-30 · Radar de tendencias 2026-S49\n\n- Agente: GitHub Actions"))
        self.assertIn("- Pendiente: Emi revisa y fusiona el pull request.\n", t)


class Lectura(unittest.TestCase):
    def test_reanuda_pause_turn_y_suma_el_costo(self):
        cuerpos = []
        vueltas = [respuesta("Buscando…", "pause_turn", contenedor="c1"),
                   respuesta(f"Listo.\n{ra.INICIO}\n{doc_valido()}\n{ra.FIN}\n")]

        def llamar(cuerpo):
            cuerpos.append(json.loads(json.dumps(cuerpo)))
            return vueltas[len(cuerpos) - 1]
        r = ra.leer_semana("contexto", 1.0, llamar)
        self.assertEqual(len(cuerpos), 2)
        self.assertEqual(cuerpos[1]["container"], "c1")
        self.assertEqual(cuerpos[1]["messages"][-1]["role"], "assistant")      # se reanuda sin mensaje nuevo del usuario
        self.assertEqual(cuerpos[0]["tools"][0]["type"], "web_search_20260318")
        self.assertEqual(cuerpos[0]["model"], "claude-sonnet-5-5")
        self.assertAlmostEqual(r["costo_usd"], 2 * ra.costo_de(vueltas[0]["usage"], ra.MODELO), places=6)
        self.assertEqual((r["busquedas_web"], r["enlaces_comprobados"], r["enlaces_sin_comprobar"]), (4, 2, 0))
        self.assertTrue(r["documento"].startswith("## Lectura de la semana"))

    def test_no_llama_si_la_proyeccion_pasa_del_tope(self):
        llamadas = []
        with self.assertRaises(ra.ErrorLectura) as cm:
            ra.leer_semana("contexto", 0.05, lambda c: llamadas.append(c))
        self.assertTrue(cm.exception.tope)
        self.assertEqual(llamadas, [])

    def test_corta_la_reanudacion_si_ya_no_cabe(self):
        caro = respuesta("…", "pause_turn")
        caro["usage"]["output_tokens"] = 60000                                    # 0.60 USD de salida
        with self.assertRaises(ra.ErrorLectura) as cm:
            ra.leer_semana("contexto", 1.0, lambda c: caro)
        self.assertTrue(cm.exception.tope)
        self.assertGreater(cm.exception.costo, 0.6)

    def test_rechazo_y_documento_invalido_fallan_con_su_costo(self):
        with self.assertRaises(ra.ErrorLectura) as cm:
            ra.leer_semana("c", 1.0, lambda c: respuesta("", "refusal"))
        self.assertIn("refusal", str(cm.exception))
        self.assertGreater(cm.exception.costo, 0)
        with self.assertRaises(ra.ErrorLectura) as cm:
            ra.leer_semana("c", 1.0, lambda c: respuesta(f"{ra.INICIO}\n## Lectura de la semana\n{ra.FIN}"))
        self.assertIn("validación", str(cm.exception))


class Flujo(unittest.TestCase):
    """El flujo completo con Apify, la API, git y GitHub simulados, sobre una copia mínima del repositorio."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp, ignore_errors=True)
        (self.tmp / "cerebro" / "tendencias").mkdir(parents=True)
        (self.tmp / "CHANGELOG.md").write_text("# Cambios\n\n## 2026-11-25 · Anterior\n\n- Agente: Emi\n", encoding="utf-8")
        for e in radar.ESPACIOS:
            (self.tmp / "espacios" / e).mkdir(parents=True)
            (self.tmp / "espacios" / e / "radar.json").write_text(json.dumps({"temas": e, "etiquetas": {"tiktok": [e + "tt"], "instagram": [e]}}))
        os.environ["RADAR_ESPACIOS"] = str(self.tmp / "espacios")
        self.addCleanup(os.environ.pop, "RADAR_ESPACIOS", None)
        self.guardado = {k: getattr(ra, k) for k in ("REPO", "RAIZ", "ESTADO", "rama_existe", "apify_usado", "leer_semana", "sh",
                                                   "commit_y_push", "abrir_pr")}
        self.addCleanup(lambda: [setattr(ra, k, v) for k, v in self.guardado.items()])
        self.guardado_correr = radar.correr
        self.addCleanup(setattr, radar, "correr", self.guardado_correr)
        ra.REPO, ra.RAIZ, ra.ESTADO = self.tmp, self.tmp / "cerebro", self.tmp / "automatizaciones" / "radar-api.json"
        self.git, self.commits, self.apify = [], [], []
        ra.sh = lambda *a, check=True: self.git.append(a) or subprocess.CompletedProcess(a, 0, "abc123\n", "")
        ra.rama_existe = lambda rama: False
        usos = iter([1.00, 1.38])
        ra.apify_usado = lambda: next(usos)
        ra.commit_y_push = lambda rama, base, msg, archivos: self.commits.append((rama, msg, list(archivos))) or None
        ra.abrir_pr = lambda rama, t, c: ("https://github.com/lianfixx/VIDEOS-IA-SKILL-MILLA/pull/15", "")
        ra.leer_semana = lambda ctx, max_usd: {"documento": doc_valido(), "costo_usd": 0.3, "uso": {"entrada": 1, "salida": 1},
                                               "busquedas_web": 3, "lecturas_web": 1, "enlaces_comprobados": 2, "enlaces_sin_comprobar": 0}
        tt = {"webVideoUrl": "https://www.tiktok.com/@a/video/1", "text": "Hola", "playCount": 1000, "createTimeISO": "2026-11-28T00:00:00Z",
              "videoMeta": {"duration": 30}, "hashtags": [], "searchHashtag": {"name": "milla"}}

        def correr_falso(por, tope, hoy, pedir=None):
            self.apify.append((por, tope))
            return self.guardado_correr(por, tope, hoy, pedir=lambda actor, *a: [tt] if "tiktok" in actor else [])
        radar.correr = correr_falso

    def estado(self):
        return json.loads(ra.ESTADO.read_text(encoding="utf-8"))

    def test_corrida_completa_deja_pr_estado_ok_y_registro(self):
        e = ra.correr(False, 1.0, HOY)
        self.assertEqual(e["estado"], "ok")
        self.assertEqual(e["pr"], "https://github.com/lianfixx/VIDEOS-IA-SKILL-MILLA/pull/15")
        self.assertEqual(e["apify_usd"], 0.38)
        self.assertEqual(self.apify, [(radar.POR_ETIQUETA, radar.TOPE_SEMANAL)])
        self.assertEqual(self.estado()["estado"], "ok")
        self.assertEqual([c[0] for c in self.commits], ["radar/2026-S49"] * 2)
        self.assertIn("cerebro/tendencias/2026-S49.md", self.commits[0][2])
        self.assertIn("IA-Actor: GitHub Actions", self.commits[0][1])
        md = (self.tmp / "cerebro" / "tendencias" / "2026-S49.md").read_text(encoding="utf-8")
        self.assertIn("## Bibliotecas de sonido revisadas", md)
        cl = (self.tmp / "CHANGELOG.md").read_text(encoding="utf-8")
        self.assertLess(cl.index("Radar de tendencias 2026-S49"), cl.index("Anterior"))
        self.assertIn("- PR: https://github.com/lianfixx/VIDEOS-IA-SKILL-MILLA/pull/15 (Agente:", cl)
        self.assertNotIn("sk-", json.dumps(self.estado()))
        self.assertTrue((self.tmp / "private" / "tendencias" / "2026-S49.json").exists())

    def test_si_github_no_deja_abrir_el_pr_la_rama_queda_lista(self):
        ra.abrir_pr = lambda *a: (None, "GitHub no deja que Actions abra pull requests en este repositorio")
        e = ra.correr(False, 1.0, HOY)
        self.assertEqual(e["estado"], "rama_lista_sin_pr")
        self.assertEqual(self.estado()["estado"], "rama_lista_sin_pr")        # lo que se subió en la rama
        self.assertEqual(len(self.commits), 1)

    def test_si_la_lectura_falla_sube_el_informe_base_sin_pr(self):
        def falla(ctx, max_usd):
            raise ra.ErrorLectura("respuesta refusal", 0.12, {"entrada": 5, "salida": 0})
        ra.leer_semana = falla
        ra.abrir_pr = lambda *a: self.fail("no se abre PR sin lectura")
        e = ra.correr(False, 1.0, HOY)
        self.assertEqual((e["estado"], e["informe_base"], e["lectura"], e["rama"]), ("fallo", True, False, "radar/2026-S49"))
        self.assertEqual(e["costo_usd"], 0.12)
        self.assertIn("lectura pendiente", self.commits[0][1])
        md = (self.tmp / "cerebro" / "tendencias" / "2026-S49.md").read_text(encoding="utf-8")
        self.assertIn(ra.MARCA_BASE, md)                                       # la tarea la completa sin volver a pagar Apify

    def test_semana_ya_hecha_no_gasta(self):
        ra.rama_existe = lambda rama: True
        self.assertEqual(ra.correr(False, 1.0, HOY)["estado"], "sin_cambios")
        (self.tmp / "cerebro" / "tendencias" / "2026-S49.md").write_text("x")
        ra.rama_existe = lambda rama: False
        self.assertEqual(ra.correr(False, 1.0, HOY)["estado"], "sin_cambios")
        self.assertEqual((self.apify, self.commits), ([], []))

    def test_seco_no_consulta_ni_escribe(self):
        e = ra.correr(True, 1.0, HOY)
        self.assertEqual(e["estado"], "seco")
        self.assertEqual((self.apify, self.commits), ([], []))
        self.assertFalse(ra.ESTADO.exists())
        self.assertFalse((self.tmp / "cerebro" / "tendencias" / "2026-S49.md").exists())

    def test_no_configurado_escribe_solo_el_estado(self):
        self.assertEqual(ra.main(["--no-configurado", "falta el secreto APIFY_TOKEN"]), 0)
        e = self.estado()
        self.assertEqual((e["estado"], e["costo_usd"], e["rama"]), ("no_configurado", 0.0, None))
        self.assertEqual(self.apify, [])

    def test_si_un_control_falla_no_hay_push_ni_pr(self):
        ra.commit_y_push = lambda *a: "escaneo de secretos"
        ra.abrir_pr = lambda *a: self.fail("no se abre PR si no hubo push")
        e = ra.correr(False, 1.0, HOY)
        self.assertEqual((e["estado"], e["rama"]), ("fallo", None))
        self.assertIn("escaneo de secretos", e["motivo"])

    def test_abrir_pr_reconoce_el_rechazo_de_github(self):
        ra.sh = lambda *a, check=True: subprocess.CompletedProcess(
            a, 1, "", "pull request create failed: GraphQL: GitHub Actions is not permitted to create or approve pull requests")
        url, motivo = self.guardado["abrir_pr"]("radar/2026-S49", "t", "c")
        self.assertIsNone(url)
        self.assertIn("no deja", motivo)


if __name__ == "__main__":
    unittest.main()
