from django.db import models

# Constantes de dominio — pensadas para evoluir junto com o futuro CRM.
STATUS_NEW = "novo"
STATUS_CHOICES = [
    (STATUS_NEW, "Novo"),
    ("captado", "Captado"),
    ("qualificado", "Qualificado"),
    ("proposta", "Proposta"),
    ("fechado", "Fechado"),
    ("perdido", "Perdido"),
]

LEAD_SOURCE_LANDING_PAGE = "landing_page"
LEAD_SOURCE_CHOICES = [
    (LEAD_SOURCE_LANDING_PAGE, "Landing Page"),
    ("instagram", "Instagram"),
    ("google", "Google"),
    ("indicacao", "Indicação"),
    ("outro", "Outro"),
]


class Lead(models.Model):
    """ Lead de entrada do futuro CRM da SATI.

    Representa o primeiro passo da jornada do cliente: a solicitacao de orçamento.
    Os campos foram pensados para evoluírem junto com o CRM (status, origem, timestamps).
    """

    class ProjectType(models.TextChoices):
        RESIDENCIAL = "residencial", "Residencial"
        COMERCIAL = "comercial", "Comercial"

    name = models.CharField("Nome", max_length=120)
    phone = models.CharField("WhatsApp", max_length=32)
    city = models.CharField("Cidade", max_length=120)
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
        max_length=60,
        choices=LEAD_SOURCE_CHOICES,
        default=LEAD_SOURCE_LANDING_PAGE,
    )
    status = models.CharField(
        "Status",
        max_length=60,
        choices=STATUS_CHOICES,
        default=STATUS_NEW,
    )
    created_at = models.DateTimeField("Criado em", auto_now_add=True)
    updated_at = models.DateTimeField("Atualizado em", auto_now=True)

    class Meta:
        verbose_name = "Lead"
        verbose_name_plural = "Leads"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.city} ({self.get_project_type_display()})"