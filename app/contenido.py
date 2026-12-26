"""Contenido fijo del bot: menú 1-7 (+8 del evento), bienvenida, feriados y evento temporal vigente.

Editar aquí los textos, horarios del menú, feriados o el evento del momento. Los horarios del
agente viven en prompts.py: si cambian, actualizar AMBOS archivos.
"""

import unicodedata

# ---------------------------------------------
# 📅 Feriados / días SIN clases de prueba
# ---------------------------------------------
# Días en los que el dojo NO dicta clases (feriados, cierres, etc.).
# El agente NO debe coordinar ni confirmar clases de prueba en estas fechas.
# Formato: "YYYY-MM-DD": "motivo". Edita esta lista para agregar o quitar feriados.
FERIADOS = {
    "2026-12-25": "Receso de fin de año (Navidad) — dojo cerrado",
    "2026-12-26": "Receso de fin de año — dojo cerrado",
    "2026-12-27": "Receso de fin de año — dojo cerrado",
    "2026-12-28": "Receso de fin de año — dojo cerrado",
    "2026-12-29": "Receso de fin de año — dojo cerrado",
    "2026-12-30": "Receso de fin de año — dojo cerrado",
    "2026-12-31": "Receso de fin de año — dojo cerrado",
    "2027-01-01": "Receso de fin de año (Año Nuevo) — dojo cerrado",
}

# ---------------------------------------------
# Evento temporal vigente (camps de vacaciones, promociones, etc.).
# Se promociona automáticamente solo mientras hoy <= EVENTO_PROMO_HASTA;
# después desaparece de las respuestas del bot (bienvenida, agente y opciones 8+ del menú)
# sin tocar más código.
# Para anunciar un evento nuevo, llena estas constantes y RESPUESTA_EVENTO / FILA_MENU_EVENTO;
# si el evento trae más de una opción de menú (como la promo BJJ 2x1, opción 9), agrégalas a
# FILAS_MENU_EVENTO / RESPUESTAS_EVENTO (máximo 10 filas en total en la lista de WhatsApp).
# Sin evento, deja EVENTO_PROMO_HASTA en "".
# ---------------------------------------------
EVENTO_ID = "vacacional_2026_27"   # se guarda en contactos.evento; el panel filtra por él
EVENTO_NOMBRE = "Curso vacacional"  # nombre corto para el panel
EVENTO_DESDE = "2026-12-01"         # primer día del evento (para frasear "empieza"/"en curso")
EVENTO_PROMO_HASTA = "2027-01-29"   # último día de promoción (YYYY-MM-DD); "" = sin evento
EVENTO_TEASER = (                   # línea corta para el mensaje de bienvenida; terminar en "\n\n"
    "☀️ *¡Curso vacacional de Kudo para niños y jóvenes (7 a 17 años)!* "
    "Diciembre y enero, *Bs. 400 los dos meses*, con inscripción directa.\n"
    "🥋 *BJJ 2x1 para nuevos alumnos:* se inscriben dos y pagan una sola mensualidad "
    "(Lun/Mié/Vie 19:30–21:00).\n\n"
)
EVENTO_INFO = (                     # descripción: nombre, fechas, horarios, precios
    "CURSO VACACIONAL DE KUDO (arte marcial mixto japonés) — diciembre 2026 / enero 2027:\n"
    "  • Fechas: martes 1 de diciembre de 2026 al viernes 29 de enero de 2027.\n"
    "  • Días: lunes, miércoles y viernes.\n"
    "  • Grupo INFANTIL (7 a 12 años): 9:30–10:30 (mañana) ó 15:30–16:30 (tarde).\n"
    "  • Grupo JUVENIL (13 a 17 años): 8:30–9:30 (mañana) ó 14:30–15:30 (tarde).\n"
    "  • Receso vacacional: del 25 de diciembre al 1 de enero (el dojo está cerrado esos días).\n"
    "  • Promoción por vacaciones: Bs. 400 por los DOS meses (diciembre y enero).\n"
    "  • SIN clase de prueba: la inscripción es directa (Bs. 400 por diciembre y enero).\n"
    "  • Lugar: Cañada Strongest N.º 1847, Edificio 'Sarawi' — Dojo 'KUDO' "
    "(a media cuadra de la plaza del Estudiante).\n"
    "  • Las clases regulares (Kudo niños, jóvenes y adultos, y BJJ) siguen con su horario normal.\n"
    "\n"
    "PROMOCIÓN BJJ 2x1 DE VACACIONES (Brazilian Jiu-Jitsu, válida hasta el viernes 29 de enero de 2027):\n"
    "  • 2x1 para NUEVOS alumnos: dos personas nuevas que se inscriben juntas pagan UNA sola "
    "mensualidad: Bs. 250 AL MES entre los dos, en lugar de Bs. 250 al mes cada uno. (Es un precio "
    "mensual; no lo confundas con el curso vacacional, que es Bs. 400 por dos meses.)\n"
    "  • Solo en la clase de la NOCHE: lunes, miércoles y viernes de 19:30 a 21:00.\n"
    "  • Profesor: Nelson Escobar, cinturón negro 2.º grado en BJJ (Altitud MMA y PS Phoenix BJJ).\n"
    "  • Para niños (desde los 6 años), jóvenes y adultos, mujeres y varones, desde principiantes hasta avanzados.\n"
    "  • Con el 2x1 NO hay clase de prueba: la inscripción es directa.\n"
    "  • NO aplica al BJJ de la tarde (17:00–18:30): ese turno sigue con su precio normal "
    "y su clase de prueba gratis.\n"
)
EVENTO_INSTRUCCIONES = (            # instrucciones al agente sobre cómo responder/promocionarlo
    "INSTRUCCIONES sobre el curso vacacional:\n"
    "  • Usa estos datos para responder cualquier pregunta sobre el curso vacacional / vacaciones / "
    "curso de verano / clases para niños en diciembre o enero.\n"
    "  • Si preguntan por BJJ para niños, responde PRIMERO con los turnos regulares de BJJ (tarde y "
    "noche, que también son para niños); el curso vacacional es de Kudo y se menciona solo como "
    "alternativa.\n"
    "  • Antes de dar el horario del curso, pregunta la EDAD del niño o joven para ubicarlo en el grupo "
    "Infantil (7–12) o Juvenil (13–17), y da solo el horario de su grupo.\n"
    "  • Cuando te den la edad o muestren interés en el curso, llama a `guardar_datos_prospecto` "
    "con `edad` (tal como la dijeron) e `interes_evento=true`, junto con los demás datos que tengas.\n"
    "  • Si la edad está fuera de 7 a 17 años, explica con amabilidad que el curso vacacional es "
    "para 7 a 17 años y ofrécele las clases regulares (que siguen en diciembre y enero).\n"
    "  • Menciónalo de forma proactiva (sin ser insistente) cuando hablen de niños o jóvenes, o "
    "cuando ofrezcas el menú. Compara FECHA_HOY con el inicio (2026-12-01) para frasear: si aún no "
    "empieza di que 'empieza el martes 1 de diciembre'; si ya está dentro de las fechas, di que "
    "'está en curso'.\n"
    "  • El curso vacacional NO tiene clase de prueba: la inscripción es directa. Cuando hables del "
    "curso vacacional, NUNCA ofrezcas, menciones ni coordines una clase de prueba (ni gratis ni de "
    "ningún tipo); esto reemplaza, solo para el curso vacacional, la regla general de invitar a la "
    "clase de prueba gratuita. En su lugar, cierra invitando a INSCRIBIRSE. Cuando ya sepas la edad "
    "(grupo) y el turno (mañana o tarde), pregunta si quiere inscribirlo/a.\n"
    "  • El curso cuesta Bs. 400 por diciembre y enero. Si preguntan por un precio que no figura "
    "aquí (por ejemplo, entrar a mitad del curso o un solo mes), NO lo inventes: indica que lo "
    "consulten en el dojo.\n"
    "  • Para inscribirse: directamente en el dojo en el horario del curso (lunes, miércoles o "
    "viernes, respetando el receso y los FERIADOS), o, si prefieren que el equipo los contacte "
    "para la inscripción, ofrécelo y usa `solicitar_asistencia_humana`.\n"
    "  • En el menú interactivo, la opción 'Curso vacacional' muestra este curso.\n"
    "\n"
    "INSTRUCCIONES sobre la promo BJJ 2x1:\n"
    "  • La promo NO cambia los horarios de BJJ. Cuando pregunten por BJJ (horarios, información "
    "general o interés), da SIEMPRE los DOS turnos (ambos para niños, jóvenes y adultos): tarde (lunes, miércoles y "
    "viernes de 17:00 a 18:30) y noche (lunes, miércoles y viernes de 19:30 a 21:00), y luego "
    "menciona que el 2x1 aplica solo al turno de la noche. Nunca omitas el turno de la tarde ni des "
    "a entender que ya no existe. Solo si el usuario YA eligió un turno, responde sobre ese turno.\n"
    "  • Menciona la promo de forma proactiva, como un EXTRA (sin reemplazar la información general "
    "de BJJ), cuando alguien se interese por BJJ (para sí o para un niño) o pregunten por promociones de vacaciones.\n"
    "  • Si se van a inscribir DOS personas nuevas juntas (pareja, amigo, familiar) en BJJ de la "
    "noche, aplica el 2x1: inscripción DIRECTA, SIN clase de prueba. No ofrezcas ni coordines clase "
    "de prueba para ellos (esto prevalece sobre la regla general de la clase de prueba); cierra "
    "invitando a inscribirse: en el dojo (lunes, miércoles o viernes a las 19:30, respetando el "
    "receso y los FERIADOS) o, si prefieren que el equipo los contacte, ofrécelo y usa "
    "`solicitar_asistencia_humana`.\n"
    "  • Si es UNA persona sola, el 2x1 no aplica: sigue la clase de prueba GRATIS y el precio "
    "normal (Bs. 250 al mes). En esa misma respuesta, SIEMPRE agrega una línea breve contándole "
    "que, si se anima a venir con alguien más (amigo, pareja, familiar), pueden aprovechar el 2x1 "
    "y pagar una sola mensualidad entre los dos.\n"
    "  • El BJJ de la tarde (17:00–18:30) NO tiene 2x1: sigue con su clase de prueba "
    "gratis y precio normal.\n"
    "  • Si preguntan algo de la promo que no figura aquí (por ejemplo, qué pasa desde el segundo "
    "mes o si deben pagar juntos), NO lo inventes: indica que lo consulten en el dojo.\n"
    "  • Apenas alguien muestre interés en BJJ, llama a `guardar_datos_prospecto` con "
    "disciplina='BJJ' (más el nombre si lo tienes) ANTES de responder. Registra turno='noche' SOLO "
    "si el usuario eligió la noche o la promo 2x1; si todavía no eligió turno, NO registres ninguno "
    "(no lo supongas por la promo). `interes_evento=true` es SOLO para el curso vacacional, no para "
    "la promo de BJJ.\n"
    "  • En el menú interactivo, la opción 'Promo BJJ 2x1' muestra esta promoción.\n"
)
# Opción 8 del menú: solo aparece mientras el evento está vigente.
FILA_MENU_EVENTO = {"id": "8", "title": "Curso vacacional", "description": "Kudo 7 a 17 años · dic–ene · Bs. 400"}
RESPUESTA_EVENTO = [
    "☀️ *Curso vacacional de Kudo* 🥋\n"
    "📅 1 de diciembre al 29 de enero · Lun, Mié y Vie\n\n"
    "📍 *Infantil (7 a 12 años)*\n"
    "• 9:30–10:30 ó 15:30–16:30\n\n"
    "📍 *Juvenil (13 a 17 años)*\n"
    "• 8:30–9:30 ó 14:30–15:30\n\n"
    "⛔ Receso: 25 de diciembre al 1 de enero.",

    "💰 *Promoción por vacaciones:* Bs. *400* por diciembre y enero.\n"
    "📝 *Inscripción directa* (el curso no tiene clase de prueba).\n"
    "📍 Cañada Strongest N.º 1847, Ed. Sarawi — a media cuadra de la plaza del Estudiante.\n\n"
    "👉 ¿Qué edad tiene tu hijo/a? Te digo su grupo y te ayudo con la inscripción. 😊",
]
# Opción 9 del menú: promo BJJ 2x1, misma vigencia que el evento.
FILA_MENU_PROMO_BJJ = {"id": "9", "title": "Promo BJJ 2x1",
                       "description": "Nuevos alumnos · Lun/Mié/Vie 19:30 · hasta el 29 de enero"}
RESPUESTA_PROMO_BJJ = [
    "🔥 *¡Estas vacaciones, entrena Brazilian Jiu-Jitsu!* 🥋\n\n"
    "💥 *Promoción 2x1 para nuevos alumnos:* se inscriben dos y pagan *una sola mensualidad* "
    "(Bs. 250 al mes entre los dos).\n\n"
    "📅 Lunes, miércoles y viernes · 🕢 19:30 a 21:00\n"
    "🥋 Niños, jóvenes y adultos, de principiantes a avanzados.\n"
    "🏆 Prof. Nelson Escobar, cinturón negro 2.º grado (Altitud MMA y PS Phoenix BJJ).\n"
    "⏳ Válida hasta el 29 de enero.",

    "📝 Con el 2x1 la *inscripción es directa* (sin clase de prueba).\n"
    "📍 Cañada Strongest N.º 1847, a media cuadra de la plaza del Estudiante.\n\n"
    "👉 ¿Ya tienes con quién inscribirte? Dime sus nombres y te ayudo con la inscripción. 😊",
]
# Opciones del menú y respuestas fijas que existen solo mientras el evento está vigente.
FILAS_MENU_EVENTO = [FILA_MENU_EVENTO, FILA_MENU_PROMO_BJJ]
RESPUESTAS_EVENTO = {FILA_MENU_EVENTO["id"]: RESPUESTA_EVENTO, FILA_MENU_PROMO_BJJ["id"]: RESPUESTA_PROMO_BJJ}
# Anuncios "clic a WhatsApp": si el texto del anuncio (título + texto, en minúsculas y sin acentos)
# contiene una de estas palabras, el cliente nuevo recibe como bienvenida esa opción del evento.
# Se revisan en orden: el curso primero (su anuncio dice "entrena Kudo... para tus hijos").
PALABRAS_ANUNCIO = {
    FILA_MENU_EVENTO["id"]: ("camp", "vacacional", "hijos", "ninos"),
    FILA_MENU_PROMO_BJJ["id"]: ("2x1", "jiu", "bjj"),
}
# --- Ejemplo (Winter Camp jul-2026), dejar comentado como plantilla: ---
# EVENTO_PROMO_HASTA = "2026-07-17"
# EVENTO_TEASER = (
#     "❄️ *¡Nuevo! Winter Camp de Kudo, del 6 al 17 de julio* "
#     "(Full Bs. 250 / Half Bs. 150) — cupos limitados.\n\n"
# )
# EVENTO_INFO = (
#     "WINTER CAMP (vacaciones de invierno) — disciplina *Kudo*:\n"
#     "  • Fechas: lunes 6 al viernes 17 de julio (lunes a viernes)\n"
#     "  • Horarios: 10:00–11:00 ó 15:00–16:00 (se elige uno)\n"
#     "  • Full Camp (Lunes a Viernes): Bs. 250\n"
#     "  • Half Camp (Lunes, Miércoles y Viernes): Bs. 150\n"
#     "  • Cupos limitados.\n"
# )
# EVENTO_INSTRUCCIONES = (
#     "INSTRUCCIONES sobre el Winter Camp:\n"
#     "  • Usa estos datos para responder cualquier pregunta sobre el winter camp / "
#     "campamento de invierno / vacaciones.\n"
#     "  • Menciónalo de forma proactiva (sin ser insistente) cuando saludes o cuando "
#     "ofrezcas el menú de opciones. Compara FECHA_HOY con el inicio (2026-07-06) "
#     "para frasear correctamente: si aún no empieza di que 'empieza el lunes 6 de julio'; "
#     "si ya está dentro de las fechas, di que 'está en curso'.\n"
#     "  • El Winter Camp es un programa PAGADO (Full Bs. 250 / Half Bs. 150); NO es la clase "
#     "de prueba gratuita. Para reservar un cupo (son limitados), pide el nombre y usa "
#     "`guardar_datos_prospecto` y/o `solicitar_asistencia_humana` para coordinar la inscripción.\n"
# )

# ---------------------------------------------
# Respuestas directas del menú numérico (1–7)
# ---------------------------------------------

# CTA estándar hacia la clase de prueba gratuita. Se envía como mensaje de cierre
# en las respuestas del menú para impulsar la conversión en CADA interacción.
CTA_PRUEBA = ("🎁 Tu *primera clase es GRATIS*, sin compromiso.\n"
              "¿Te coordino tu clase de prueba? 🥋 Dime qué día te viene bien.")

# Cada opción es una LISTA de mensajes cortos (chunks). El webhook los envía como
# mensajes separados para que sean fáciles de escanear en el celular, y cierra con
# el CTA a la clase de prueba. Los horarios se conservan EXACTOS (no inventar/alterar).
respuestas_directas = {
    "1": [
        "👉 *Horarios — Kudo* 🥋\n\n"
        "📍 *Niños (6 a 13 años)*\n"
        "• Mar y Jue: 8:30–10:00 y 16:30–18:00\n"
        "• Sáb: 10:30–12:00\n\n"
        "📍 *Jóvenes y Adultos*\n"
        "• Lun y Mié: 8:30–10:00\n"
        "• Mar y Jue: 19:30–21:00\n"
        "• Sáb: 9:00–10:30",

        "👉 *Horarios — BJJ y Kick Boxing* 🥋\n\n"
        "📍 *Brazilian Jiu-Jitsu (niños, jóvenes y adultos)*\n"
        "• Lun, Mié y Vie: 17:00–18:30 y 19:30–21:00\n\n"
        "🔄 *Kick Boxing — en reapertura*\n"
        "Estamos formando el nuevo grupo y abriremos horario en cuanto tengamos cupo suficiente. "
        "¿Te anoto para avisarte apenas se habilite? 📲\n"
        "Mientras tanto, ¡te invitamos a una *clase de prueba GRATIS* de Kudo o BJJ para que conozcas el dojo! 🥋\n\n"
        "⛔ BJJ no abre sábados ni domingos.",

        CTA_PRUEBA,
    ],
    "2": [
        "👉 *Precios* 💰\n\n"
        "Bs. *250/mes* por persona (3 clases por semana).\n\n"
        "¿Prefieres venir 1 día, 2 días o solo sábados? Podemos coordinar una opción a tu medida. 😊",
        CTA_PRUEBA,
    ],
    "3": [
        "👉 *Disciplinas que ofrecemos* 🥋\n\n"
        "🥋 *Kudo* — qué es: https://www.youtube.com/watch?v=NqcE1J7z2eE\n"
        "🥋 *Brazilian Jiu-Jitsu* — qué es: https://www.youtube.com/watch?v=tztK3dJksk0\n"
        "🥋 *Kick Boxing* *(en reapertura)* — qué es: https://www.youtube.com/watch?v=Sh9cVUidnr0",
        CTA_PRUEBA,
    ],
    "4": [
        "👉 *¿Cómo inscribirte?* 📝\n\n"
        "¡Súper fácil! Ven al dojo y te inscribimos en el momento.\n"
        "📍 Calle Cañada Strongest N.º 1847, a pasos de la plaza del estudiante, La Paz.",

        "🎁 Pero primero puedes venir a una *clase de prueba GRATIS*, sin compromiso. "
        "Es la mejor forma de conocernos.\n\n"
        "👉 ¿Qué día podrías venir? Dime el día y te confirmo el horario exacto. 🗓️",
    ],
    "5": [
        "📍 *Ubicación*\n"
        "Calle Cañada Strongest N.º 1847, a pasos de la plaza del estudiante, La Paz, Bolivia.\n\n"
        "🗺️ Mapa: https://maps.app.goo.gl/CeW1sAW77AgTzriA6?g_st=ipc",
        CTA_PRUEBA,
    ],
    "6": [
        "*¿Qué es Kudo?* 🥋\n\n"
        "Es un arte marcial japonés moderno y completo: combina golpes a contacto pleno, "
        "lanzamientos, controles y sumisiones en el suelo. Un *Budo* con valores de respeto y "
        "superación personal, creado por el maestro *Azuma Takashi* y practicado en más de 50 países.",

        "Su filosofía se basa en 3 conceptos:\n"
        "• *Transitoriedad* — nada es permanente\n"
        "• *Interdependencia* — todo está conectado\n"
        "• *Mente abierta* — humildad y aprendizaje\n\n"
        "📹 Videos:\n"
        "🎥 ¿Qué es Kudo?: https://www.youtube.com/watch?v=NqcE1J7z2eE\n"
        "🎥 Highlights: https://www.youtube.com/watch?v=JtTWeISoAFA\n"
        "🎥 Mundial 2023: https://www.youtube.com/watch?v=jfcne0M5qEU",

        CTA_PRUEBA,
    ],
    "7": [
        "🥊 *Guantillas para MMA*\n\n"
        "¡Nuevas y de alta calidad! Ideales para MMA, cualquier arte marcial y entrenamiento "
        "en sacos, pads y manoplas. Diseño ergonómico para todas las edades.\n\n"
        "💰 1 par: Bs. 90 · 2 o más: Bs. 80 c/u\n"
        "⏰ Ventas: Lun a Vie, 14:00–15:30\n"
        "📍 Entrega: Cañada Strongest 1847 (Ed. Sarawi), Dojo \"KUDO BOLIVIA\".",
        CTA_PRUEBA,
    ],
}

# Opciones del menú principal, presentadas como LISTA INTERACTIVA de WhatsApp.
# El `id` de cada fila coincide con la clave de `respuestas_directas`, de modo que
# tocar una opción produce exactamente el mismo efecto que escribir el número (1-7).
MENU_ROWS = [
    {"id": "1", "title": "Horarios", "description": "Días y horas por disciplina"},
    {"id": "2", "title": "Precios", "description": "Mensualidad y opciones"},
    {"id": "3", "title": "Disciplinas", "description": "Kudo, BJJ y Kick Boxing (próx.)"},
    {"id": "4", "title": "Inscripción", "description": "Cómo empezar + clase gratis"},
    {"id": "5", "title": "Ubicación", "description": "Dónde estamos"},
    {"id": "6", "title": "¿Qué es Kudo?", "description": "Conoce el arte marcial"},
    {"id": "7", "title": "Venta de Guantes", "description": "Guantillas de MMA en venta"},
]
MENU_BODY = "📋 ¿Sobre qué te gustaría saber? Toca una opción 👇"

# Respuestas fijas para mensajes que no son texto.
AUDIO_NO_ENTENDIDO = ("🎙️ Recibí tu audio pero no logré entenderlo bien. "
                      "¿Me lo puedes escribir en un mensajito? 😊")
TIPO_NO_SOPORTADO = ("Por ahora puedo leer *texto* y escuchar *notas de voz* 🎙️. "
                     "Cuéntame por aquí en qué te puedo ayudar 😊")

# Si el agente de IA falla (OpenAI caído, error inesperado): el menú sigue funcionando sin IA.
FALLA_AGENTE = ("Disculpa, tuve un problema técnico 🙏 "
                "Mientras lo resolvemos, toca una opción del menú 👇")

# Nombre corto de cada opción del menú (para el historial y el panel).
TITULO_OPCION = {fila["id"]: fila["title"] for fila in [*MENU_ROWS, *FILAS_MENU_EVENTO]}


def evento_vigente(hoy: str) -> bool:
    """True mientras se promociona el evento temporal (`hoy` es 'YYYY-MM-DD' local)."""
    return bool(EVENTO_PROMO_HASTA) and hoy <= EVENTO_PROMO_HASTA


def menu_rows(hoy: str) -> list[dict[str, str]]:
    """Filas del menú interactivo: las fijas y, si hay evento vigente, las del evento (8 y 9)."""
    return [*MENU_ROWS, *FILAS_MENU_EVENTO] if evento_vigente(hoy) else list(MENU_ROWS)


def respuesta_directa(clave: str, hoy: str) -> list[str] | None:
    """Mensajes fijos de una opción del menú, o None si no es una opción disponible hoy."""
    if clave in respuestas_directas:
        return respuestas_directas[clave]
    if evento_vigente(hoy):
        return RESPUESTAS_EVENTO.get(clave)
    return None


def _sin_acentos(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(c))


def opcion_de_anuncio(anuncio: str | None, hoy: str) -> str | None:
    """Opción del evento (8, 9...) que promociona el anuncio, o None (sin anuncio, sin evento o no se reconoce)."""
    if not anuncio or not evento_vigente(hoy):
        return None
    texto = _sin_acentos(anuncio)
    for clave, palabras in PALABRAS_ANUNCIO.items():
        if any(p in texto for p in palabras):
            return clave
    return None


def bienvenida_anuncio(clave: str) -> list[str]:
    """Bienvenida de quien escribe desde el anuncio de una opción del evento: su respuesta fija con saludo."""
    primero, *resto = RESPUESTAS_EVENTO[clave]
    return ["¡Hola! 👋 Bienvenido/a a *KUDO Bolivia*. Te cuento sobre lo que viste en el anuncio:\n\n" + primero,
            *resto]


# Mensajes de conversión para leads de publicidad
def construir_bienvenida(hoy: str) -> str:
    """Mensaje de bienvenida para usuarios nuevos. `hoy` es la fecha local 'YYYY-MM-DD'.

    Si hay un evento temporal vigente (hoy <= EVENTO_PROMO_HASTA) añade su teaser
    corto; pasada la fecha (o sin evento configurado), el teaser desaparece solo.
    """
    teaser = EVENTO_TEASER if evento_vigente(hoy) else ""
    return (
        "¡Hola! 👋 Bienvenido/a a *KUDO Bolivia*, tu centro de artes marciales en La Paz.\n\n"
        f"{teaser}"
        "🥋 Entrenamos *Kudo*, *Brazilian Jiu-Jitsu* y *Defensa Personal* (Kick Boxing próximamente).\n"
        "🎁 *¡Tu primera clase regular es GRATIS!* Sin compromiso.\n\n"
        "Para ayudarte mejor, ¿cómo te llamas? 😊"
    )
