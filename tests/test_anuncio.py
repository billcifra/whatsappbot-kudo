"""Mensajes desde anuncios "clic a WhatsApp": el tema del anuncio manda sobre el perfil y el historial."""

from __future__ import annotations

from app.contenido import (EVENTO_ID, FILAS_MENU_EVENTO, MENU_ROWS, RESPUESTA_EVENTO, RESPUESTA_PROMO_BJJ,
                           bienvenida_anuncio, construir_bienvenida, opcion_de_anuncio)
from app.whatsapp import extraer_mensajes
from conftest import CLIENTE, armar, payload
from test_evento import DESPUES, DURANTE, con_fecha
from test_webhook import enviar, saludado

# Como llega el anuncio del Summer Camp de la captura del 2026-12-14.
ANUNCIO_CAMP = {
    "source_url": "https://fb.me/abc", "source_id": "123", "source_type": "ad", "media_type": "image",
    "headline": "KUDO Club La Paz",
    "body": "☀️🥋 ¡ESTAS VACACIONES, ENTRENA KUDO! 🔥 ¿Buscas una actividad que combine diversión, deporte y "
            "aprendizaje para tus hijos? 💪 Inscríbelos en KUDO SUMMER CAMP 2026–2027",
}
ANUNCIO_BJJ = {"source_type": "ad", "headline": "KUDO Club La Paz",
               "body": "🔥 ¡Estas vacaciones, entrena Brazilian Jiu-Jitsu! Promoción 2x1 para nuevos alumnos"}
ANUNCIO_OTRO = {"source_type": "ad", "headline": "KUDO Club La Paz", "body": "Conoce nuestro dojo"}
TEXTO_ANUNCIO = "¡Hola! Quiero más información"


def test_extraer_mensajes_lee_el_anuncio():
    msg, = extraer_mensajes(payload(TEXTO_ANUNCIO, referral=ANUNCIO_CAMP))
    assert msg.anuncio.startswith("KUDO Club La Paz — ☀️🥋 ¡ESTAS VACACIONES")
    assert len(msg.anuncio) <= 300
    msg, = extraer_mensajes(payload(TEXTO_ANUNCIO, referral={"source_url": "https://fb.me/x"}))
    assert msg.anuncio == "https://fb.me/x"
    msg, = extraer_mensajes(payload(TEXTO_ANUNCIO))
    assert msg.anuncio is None


def test_opcion_de_anuncio():
    camp = extraer_mensajes(payload(referral=ANUNCIO_CAMP))[0].anuncio
    bjj = extraer_mensajes(payload(referral=ANUNCIO_BJJ))[0].anuncio
    assert opcion_de_anuncio(camp, "2026-12-14") == "8"
    assert opcion_de_anuncio(bjj, "2026-12-14") == "9"
    assert opcion_de_anuncio("Curso VACACIONAL para niños", "2026-12-14") == "8"
    assert opcion_de_anuncio("Conoce nuestro dojo", "2026-12-14") is None
    assert opcion_de_anuncio(None, "2026-12-14") is None
    assert opcion_de_anuncio(camp, "2027-01-30") is None   # pasado el evento


def test_nuevo_desde_anuncio_del_camp_recibe_bienvenida_del_curso(settings):
    svc, agente, wa, _, store = armar(settings)
    con_fecha(svc, DURANTE)
    enviar(svc, payload(TEXTO_ANUNCIO, referral=ANUNCIO_CAMP))
    textos = wa.textos_a(CLIENTE)
    assert textos == bienvenida_anuncio("8")
    assert textos[0].endswith(RESPUESTA_EVENTO[0]) and "edad" in textos[-1]
    assert wa.filas_menu[-1] == [*MENU_ROWS, *FILAS_MENU_EVENTO]
    assert agente.entradas == []
    c = store.contacto(CLIENTE)
    assert c["bienvenido"] and c["evento"] == EVENTO_ID
    # El agente verá el anuncio y la bienvenida del curso cuando respondan con la edad.
    historial = [it["content"] for it in store.historial(CLIENTE, 10)]
    assert any("[Escribió desde el anuncio:" in h and "SUMMER CAMP" in h for h in historial)
    assert any(RESPUESTA_EVENTO[-1] in h for h in historial)


def test_nuevo_desde_anuncio_de_bjj_recibe_la_promo_sin_marcar_evento(settings):
    svc, _, wa, _, store = armar(settings)
    con_fecha(svc, DURANTE)
    enviar(svc, payload(TEXTO_ANUNCIO, referral=ANUNCIO_BJJ))
    assert wa.textos_a(CLIENTE) == bienvenida_anuncio("9")
    assert wa.textos_a(CLIENTE)[-1] == RESPUESTA_PROMO_BJJ[-1]
    assert store.contacto(CLIENTE)["evento"] is None


def test_nuevo_desde_anuncio_desconocido_o_fuera_del_evento_recibe_la_bienvenida_normal(settings):
    for momento, anuncio in ((DURANTE, ANUNCIO_OTRO), (DESPUES, ANUNCIO_CAMP)):
        svc, _, wa, _, store = armar(settings)
        con_fecha(svc, momento)
        de = "5917000" + ("1111" if momento is DURANTE else "2222")
        enviar(svc, payload(TEXTO_ANUNCIO, de=de, referral=anuncio, msg_id=f"wamid.{de}"))
        assert wa.textos_a(de) == [construir_bienvenida(momento.strftime("%Y-%m-%d"))]
        assert store.contacto(de)["evento"] is None
        # El primer mensaje entra al historial del agente porque trae el anuncio.
        assert any("[Escribió desde el anuncio:" in it["content"] for it in store.historial(de, 10))


def test_contacto_existente_desde_anuncio_va_al_agente_con_la_nota(settings):
    """El caso de la captura: un contacto que ya había hablado de BJJ toca el anuncio del camp."""
    svc, agente, wa, _, store = armar(settings, ["Respuesta del agente"])
    con_fecha(svc, DURANTE)
    saludado(svc, wa)
    store.actualizar_perfil(CLIENTE, nombre="Jose", disciplina="BJJ", turno="noche")
    enviar(svc, payload(TEXTO_ANUNCIO, msg_id="wamid.ad", referral=ANUNCIO_CAMP))
    entrada, = agente.entradas
    assert "MENSAJE_ACTUAL_USUARIO: ¡Hola! Quiero más información\n[Escribió desde el anuncio: «KUDO Club" in entrada
    assert "SUMMER CAMP" in entrada
    assert store.contacto(CLIENTE)["evento"] == EVENTO_ID
    assert wa.textos_a(CLIENTE) == ["Respuesta del agente"]


def test_contacto_existente_sin_anuncio_no_cambia(settings):
    svc, agente, wa, _, store = armar(settings, ["Respuesta del agente"])
    con_fecha(svc, DURANTE)
    saludado(svc, wa)
    enviar(svc, payload("quiero info", msg_id="wamid.2"))
    assert "[Escribió desde el anuncio:" not in agente.entradas[0]
    assert store.contacto(CLIENTE)["evento"] is None
