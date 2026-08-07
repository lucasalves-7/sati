""" Context processors globais do SATI. Expoe ao template o link de WhatsApp
de vendas centralizado, evitando que o numero fique duplicado no markup. """

from urllib.parse import quote

from django.conf import settings

_SPECIALIST_MESSAGE = (
    "Olá!\n\n"
    "Estou conhecendo a SATI e gostaria de conversar com um especialista "
    "para entender melhor as soluções de automação.\n\n"
    "Podemos conversar?"
)


def whatsapp_link(request):
    """ Link wa.me pre-instancializado para contato com um especialista. """
    number = getattr(settings, "SATI_WHATSAPP_NUMBER", "").strip()
    link = f"https://wa.me/{number}?text={quote(_SPECIALIST_MESSAGE)}"
    return {"SATI_WHATSAPP_LINK": link}