"""Modelos base reutilizaveis do SATI OS.

Mundulos futuros (Projetos, Estoque, Financeiro, etc.) devem herdar de
``TimeStampedModel`` e ``UUIDModel`` para manter convencoes unificadas de
traducao, chave primaria e auditoria de criacao/atualizacao.
"""

import uuid

from django.db import models


class TimeStampedModel(models.Model):
    """Adiciona auditoria de criacao/atualizacao a qualquer modelo que herde.

    ``created_at`` / ``updated_at`` são campos convencionados em toda a
    plataforma, evitando a repeticao de definicao em cada modulo.
    """

    created_at = models.DateTimeField("Criado em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizado em", auto_now=True)

    class Meta:
        abstract = True


class UUIDModel(models.Model):
    """Usa UUID como chave primária (exposto, nao-guessable, distribuido).

    Toda entidade de dominio do SATI OS deve herdar para garantir
    identidade estavel independente do banco ou sharding futuro.
    """

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)

    class Meta:
        abstract = True