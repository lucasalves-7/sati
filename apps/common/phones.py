"""Utilitarios de telefone do SATI OS.

O telefone e o identificador primario do cliente: no banco guardamos SOMENTE
d�gitos (``24999248676``) e formatamos apenas na exibicao. Todas as rotinas
de normalizacao, formatacao e geracao de link WhatsApp ficam centralizadas
aqui para uso consistente em qualquer modulo.
"""

import re

BR_WHATSAPP_PREFIX = "55"


def only_digits(value) -> str:
    """Remove tudo que nao for digito de ``value`` (lida com acentos/+-()/espacos)."""
    if value is None:
        return ""
    return re.sub(r"\D", "", str(value))


def format_phone(value) -> str:
    """Formata um telefone brasileiro para exibicao.

    Suporta numero com DDD em 10 ou 11 digitos (e também com o prefixo
    internacional ``55``):
    ``24999248676`` -> ``(24) 99924-8676``
    ``249999248676`` -> ``(24) 9999-2486`` (fixo, 10 digitos)
    ``552499248676`` -> ``(24) 99924-8676``
    """
    digits = only_digits(value)
    if digits.startswith(BR_WHATSAPP_PREFIX) and len(digits) == 13:
        digits = digits[2:]
    if len(digits) == 11:
        return f"({digits[:2]}) {digits[2:7]}-{digits[7:]}"
    if len(digits) == 10:
        return f"({digits[:2]}) {digits[2:6]}-{digits[6:]}"
    return str(value or "")


def whatsapp_number(value) -> str:
    """Numero no formato internacional exigido pelo wa.me (55 + DDD + numero)."""
    digits = only_digits(value)
    if digits.startswith(BR_WHATSAPP_PREFIX) and len(digits) == 13:
        return digits
    return f"{BR_WHATSAPP_PREFIX}{digits}"


def whatsapp_url(value) -> str:
    """Gera dinamicamente o link do WhatsApp a partir do numero armazenado.

    Nunca persistimos a URL: ela e derivada do telefone a cada exibicao,
    entao mudancas no numero refletem automaticamente no link.
    """
    return f"https://wa.me/{whatsapp_number(value)}"
