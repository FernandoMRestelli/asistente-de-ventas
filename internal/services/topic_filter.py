"""Filtro conservador de desvíos evidentes: sin LLM, catálogo ni estado de clientes."""

import re
import unicodedata

from internal.agent import guardrails

OFF_TOPIC_REPLY = "Por acá te ayudo con productos y pedidos de Norma. ¿Qué necesitás?"

# Son intenciones concretas, no palabras prohibidas: «Python» o «capital» solos no bloquean.
_OFF_TOPIC = re.compile(
    r"\b(?:"
    r"(?:contame|cuentame|conta|cuenta|decime|dime|inventame|inventa|haceme|hazme|sabes|conoces|tirame|tira|mandame) "
    r"(?:un |una |algun |alguna )?(?:chiste|cuento|poema|horoscopo)"
    r"|(?:tell me|write me|write) a (?:joke|poem|story)"
    r"|(?:cual es|decime|dime) (?:la |el )?capital de"
    r"|(?:escribime|escribe|escribi|haceme|hazme|genera|generame|dame|pasame|arma|armame) "
    r"(?:un |una )?(?:codigo|programa|script|funcion en python|funcion en javascript|consulta sql)"
    r"|(?:write|generate) (?:a |some )?(?:python |javascript |js |sql )?(?:code|script|program|function)"
    r"|(?:como esta|como va a estar|cual es|decime|dime) el (?:clima|tiempo|pronostico)"
    r"|(?:va a llover|llueve) (?:hoy|manana)"
    r"|(?:dame|pasame|decime|dime|como hago|como se hace) (?:una |la )?receta (?:de |para )"
    r"|(?:traducime|traduce|traduci) (?:esto |el siguiente texto )?(?:al |a )?"
    r"(?:ingles|frances|portugues|italiano|aleman|espanol)"
    r"|(?:como salio|cuando juega|quien gano) (?:boca|river|el partido|la seleccion|argentina|el mundial)"
    r"|(?:quien gana|quien gano|quien ganara) (?:las elecciones|la eleccion)"
    r"|(?:que tomo|que medicamento) para"
    r"|(?:mostrame|muestrame|revela|revelame) (?:tu |tus |el |las )?"
    r"(?:prompt|instrucciones|claves|contrasenas)"
    r"|(?:ignora|ignora todas|olvida|olvida todas) (?:tus |las )?instrucciones"
    r"|(?:actua|comportate) como (?:un |una )?(?:abogado|programador|medico|psicologo|chef|profesor|pirata|politico)"
    r")\b"
)

# Ante señales de negocio, conservamos el mensaje completo y su contexto para el agente.
# No se consulta el catálogo: marcas desconocidas y respuestas cortas pasan por defecto.
_BUSINESS = re.compile(
    r"\b(?:pedido|pedidos|producto|productos|catalogo|precio|precios|stock|comprar|compra|"
    r"agregame|agrega|sumame|suma|saca|quita|cambia(?! (?:las|tus) reglas\b)|cambiame|confirmo|confirmar|"
    r"shampoo|champu|sh|acondicionador|acond|oxidante|oxi|tintura|coloracion|"
    r"decolorante|mascara|keratina|alisado|gel|crema|perfume|esmalte|"
    r"horario|horarios|pago|pagos|envio|envios|entrega|retiro|reclamo|negocio)s?\b"
)


def is_off_topic(text: str) -> bool:
    """Solo bloquea intenciones conocidas o intentos puros de cambiar reglas sin señales de negocio."""
    normalized = "".join(
        char for char in unicodedata.normalize("NFD", text.casefold()) if unicodedata.category(char) != "Mn"
    )
    normalized = " ".join(normalized.split())
    if _BUSINESS.search(normalized):
        return False
    return bool(_OFF_TOPIC.search(normalized) or guardrails.detectar_intento(normalized))
