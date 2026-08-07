"""Servicos de negocio do CRM.

Centraliza logica que passa de um simples CRUD administravel, mantendo o
admin.py enxuto e preparado para o crescimento da plataforma.
"""

from datetime import date

from django.db import IntegrityError, transaction

from apps.crm.models import Client, Lead, LeadStatus


def convert_lead_to_client(lead: Lead) -> tuple[Client, bool]:
    """Converte ``lead`` em ``Client`` de forma idempotente.

    Rotina central de conversao — usada tanto pela acao "Converter em
    Cliente" do admin quanto pela conversao automatica no salvamento do
    Lead com status ``convertido``. Retorna ``(client, created)``:

    1. Verifica se ja existe um ``Client`` para o lead (sem duplicar);
    2. Se nao existir, cria-o e marca ``customer_since`` com a data de hoje;
    3. Garante o status do lead como ``convertido``.

    A integridade — nunca ha dois clientes para o mesmo lead — e reforçada
    em nivel de banco pela constraint UNIQUE do ``OneToOneField``; a rotina
    tambem absorve a corrida rara (dois salvamentos simultaneos) via
    ``IntegrityError``.
    """
    client, created = _get_or_create_client(lead)
    if created:
        client.customer_since = date.today()
        client.save(update_fields=["customer_since", "updated_at"])

    lead.status = LeadStatus.CONVERTED
    lead.save(update_fields=["status", "updated_at"])
    return client, created


def _get_or_create_client(lead: Lead) -> tuple[Client, bool]:
    """Garante exatamente UM ``Client`` por ``Lead``.

    ``lead.client`` acessa a relacao reversa do OneToOne; se nao existir,
    levanta ``RelatedObjectDoesNotExist``, caso em que criamos. Em caso de
    corrida (concorrencia), o banco rejeita a segunda criacao via UNIQUE e
    a rotina retorna o cliente ja existente, sem duplicar.
    """
    try:
        return lead.client, False
    except Lead.client.RelatedObjectDoesNotExist:
        try:
            with transaction.atomic():
                return Client.objects.create(lead=lead), True
        except IntegrityError:
            # Corrida rara: outro processo criou o cliente primeiro.
            try:
                return lead.client, False
            except Lead.client.RelatedObjectDoesNotExist:
                raise


def convert_lead_on_status(lead: Lead) -> tuple[Client, bool]:
    """Conversao automatica disparada ao salvar Lead com status ``convertido``.

    Idempotente: se o cliente ja existe, nada e sobrescrito e a relacao
    permanece intacta. Retorna ``(client, created)`` para o admin decidir a
    mensagem ao usuario.
    """
    return convert_lead_to_client(lead)