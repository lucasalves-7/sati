"""Modelos de dominio do CRM da SATI OS.

Foco exclusivo do sprint atual: **Lead** e **Client**. Rotinas de negocio
(mudanca de status, conversao) vivem em :mod:`apps.crm.services`.
"""

from django.conf import settings
from django.db import models

from apps.common.codes import generate_natural_code
from apps.common.models import TimeStampedModel, UUIDModel
from apps.common.phones import format_phone, only_digits, whatsapp_url


class LeadStatus(models.TextChoices):
    """Pipeline de atendimento de um lead."""

    NEW = "novo", "🟢 Novo"
    IN_PROGRESS = "em_atendimento", "🟡 Em atendimento"
    QUOTE_SENT = "orcamento_enviado", "🔵 Orçamento enviado"
    LOST = "desistencia", "🔴 Desistência"
    CONVERTED = "convertido", "🟣 Convertido"


class LeadSource(models.TextChoices):
    """Canais de origem de um lead."""

    LANDING_PAGE = "landing_page", "Landing Page"
    WHATSAPP = "whatsapp", "WhatsApp"
    INSTAGRAM = "instagram", "Instagram"
    GOOGLE = "google", "Google"
    INDICATION = "indicacao", "Indicação"
    MANUAL = "manual", "Manual"


class Lead(UUIDModel, TimeStampedModel):
    """Prospecto no topo do funil, aguardando atendimento e conversao."""

    name = models.CharField("Nome", max_length=120)
    phone = models.CharField("WhatsApp", max_length=32)
    city = models.CharField("Cidade", max_length=120)

    class ProjectType(models.TextChoices):
        RESIDENCIAL = "residencial", "Residencial"
        COMERCIAL = "comercial", "Comercial"

    project_type = models.CharField(
        "Tipo de projeto",
        max_length=20,
        choices=ProjectType.choices,
    )
    interests = models.TextField(
        "Interesses",
        blank=True,
        help_text="Itens selecionados, separados por vírgula.",
    )
    optional_description = models.TextField(
        "Descrição opcional",
        blank=True,
        help_text="Detalhes livres do projeto, informados pelo visitante.",
    )

    lead_source = models.CharField(
        "Origem do lead",
        max_length=20,
        choices=LeadSource.choices,
        default=LeadSource.LANDING_PAGE,
    )
    status = models.CharField(
        "Status",
        max_length=30,
        choices=LeadStatus.choices,
        default=LeadStatus.NEW,
    )
    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Responsável",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="assigned_leads",
    )

    class Meta:
        verbose_name = "Lead"
        verbose_name_plural = "Leads"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        # O telefone e o identificador primario do cliente: guardamos SOMENTE
        # digitos no banco e formatamos apenas na exibicao.
        self.phone = only_digits(self.phone)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.name} — {self.city}"


class Client(UUIDModel, TimeStampedModel):
    """Cliente efetivo, criado a partir de um Lead.

    Nao duplicamos dados do Lead: o relacionamento OneToOne centraliza
    contato/projeto. Aqui ficam apenas atributos de pos-conversao.
    """

    lead = models.OneToOneField(
        Lead,
        verbose_name="Lead de origem",
        on_delete=models.PROTECT,
        related_name="client",
    )
    code = models.CharField(
        "Código",
        max_length=16,
        unique=True,
        editable=False,
        blank=True,
        help_text="Código sequencial legível (Ex.: CLI-000001).",
    )
    customer_since = models.DateField("Cliente desde", blank=True, null=True)
    internal_notes = models.TextField(
        "Notas internas",
        blank=True,
        help_text="Anotacoes administrativas sobre o relacionamento.",
    )

    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ["-customer_since", "-created_at"]

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_natural_code(Client, "CLI")
        super().save(*args, **kwargs)

    @property
    def name(self):
        """Nome do cliente, herdado do Lead de origem."""
        return self.lead.name

    @property
    def city(self):
        return self.lead.city

    @property
    def phone(self):
        """Telefone do cliente formatado para exibicao (Ex.: (24) 99924-8676)."""
        return format_phone(self.lead.phone)

    @property
    def phone_raw(self):
        """Telefone apenas com digitos (armazenamento / busca)."""
        return only_digits(self.lead.phone)

    @property
    def whatsapp_url(self):
        """Link do WhatsApp gerado dinamicamente — nunca persistido."""
        return whatsapp_url(self.lead.phone)

    def __str__(self):
        return f"{self.name} — {self.city}"