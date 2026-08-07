"""Geracao de codigos sequenciais humanizados do SATI OS.

Codigos legiveis tipo ``CLI-000001`` / ``PRJ-000042`` sao um padrao da
plataforma: ajudam a navegacao e o atendimento em relacao a chaves UUID
(que permanecem como PK interna). A geracao usa a codificacao existente no
banco e e monotona o suficiente para uso em admin de usuario unico.
"""


def generate_natural_code(model, prefix: str, padding: int = 6) -> str:
    """Retorna o proximo codigo ``PREFIX-{contagem:0{padding}}`` para ``model``.

    Procura o maior codigo existente com o prefixo dado e incrementa. Em caso
    de colisao (concorrencia rara), tenta o proximo numero ate encontrar um
    livre.
    """
    import re

    pattern = re.compile(rf"^{prefix}-(\d{{{padding}}})$")
    highest = 0
    for code in model.objects.filter(code__startswith=f"{prefix}-").values_list("code", flat=True):
        match = pattern.match(code)
        if match:
            highest = max(highest, int(match.group(1)))
    candidate = highest + 1
    while model.objects.filter(code=f"{prefix}-{candidate:0{padding}d}").exists():
        candidate += 1
    return f"{prefix}-{candidate:0{padding}d}"