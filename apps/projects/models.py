"""Modelos do módulo de Projetos do SATI OS.

O Projeto é o centro operacional da plataforma: todo evento (Estoque,
Financeiro, Dashboard, Garantia) passará a existir dentro de um Projeto em
milestones futuros. Este milestone cria APENAS a fundação — sem dedução de
estoque, sem registros financeiros, sem cálculo de preço ou métricas.
"""

from django.conf import settings
from django.db import models

from apps.common.codes import generate_natural_code
from apps.common.models import TimeStampedModel, UUIDModel
from apps.catalog.models import Product, Service
from apps.crm.models import Client


class ProjectType(models.TextChoices):
    RESIDENTIAL = "residencial", "Residencial"
    COMMERCIAL = "comercial", "Comercial"


class ProjectStatus(models.TextChoices):
    PLANNING = "planejamento", "Planejamento"
    APPROVED = "aprovado", "Aprovado"
    IN_PROGRESS = "em_andamento", "Em andamento"
    COMPLETED = "concluido", "Concluído"
    CANCELLED = "cancelado", "Cancelado"


class Project(UUIDModel, TimeStampedModel):
    """Centro operacional: um projeto para um cliente.

    Os serviços internos vivem em ``project_services`` (via ``ProjectService``)
    e as composições (produtos) de cada serviço em ``ProjectServiceProduct``.
    """

    code = models.CharField(
        "Código interno",
        max_length=16,
        unique=True,
        editable=False,
        blank=True,
        help_text="Código sequencial legível (Ex.: PRJ-000001).",
    )
    client = models.ForeignKey(
        Client,
        verbose_name="Cliente",
        on_delete=models.PROTECT,
        related_name="projects",
        help_text="Busque pelo código, nome ou telefone do cliente.",
    )
    name = models.CharField("Nome do projeto", max_length=200)
    project_type = models.CharField(
        "Tipo de projeto",
        max_length=20,
        choices=ProjectType.choices,
        default=ProjectType.RESIDENTIAL,
    )
    status = models.CharField(
        "Status",
        max_length=20,
        choices=ProjectStatus.choices,
        default=ProjectStatus.PLANNING,
    )
    responsible = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        verbose_name="Responsável",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="responsible_projects",
    )
    start_date = models.DateField("Data de início", null=True, blank=True)
    expected_delivery_date = models.DateField("Entrega prevista", null=True, blank=True)
    completion_date = models.DateField("Data de conclusão", null=True, blank=True)
    notes = models.TextField("Observações", blank=True)

    class Meta:
        verbose_name = "Projeto"
        verbose_name_plural = "Projetos"
        ordering = ["-created_at"]

    def save(self, *args, **kwargs):
        if not self.code:
            self.code = generate_natural_code(Project, "PRJ")
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.code} — {self.name}"


class ProjectService(UUIDModel, TimeStampedModel):
    """Serviço real dentro de um projeto.

    Pode nascer de dois caminhos:

    1. **Importado do catálogo** (``is_catalog_copy=True``): o template é
       copiado para o projeto — nome, descrição, tempo e composição passam a
       pertencer a esta cópia. Alterá-la NUNCA toca o ``Service`` original
       do catálogo (referido apenas em ``catalog_service``, como rastreio).
    2. **Customizado** (``is_catalog_copy=False``): criado manualmente dentro
       do projeto e, após a criação, comporta-se idêntico ao importado.
    """

    project = models.ForeignKey(
        Project,
        verbose_name="Projeto",
        on_delete=models.CASCADE,
        related_name="project_services",
    )
    catalog_service = models.ForeignKey(
        Service,
        verbose_name="Serviço de catálogo (origem)",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="+",
        help_text="Template do catálogo que originou esta cópia (apenas rastreio).",
    )
    is_catalog_copy = models.BooleanField(
        "Importado do catálogo",
        default=False,
    )
    name = models.CharField("Nome", max_length=200)
    description = models.TextField("Descrição", blank=True)
    estimated_time = models.DurationField(
        "Tempo estimado",
        blank=True,
        null=True,
        help_text="Duração prevista de execução (copiada do catálogo ou livre).",
    )

    class Meta:
        verbose_name = "Serviço do projeto"
        verbose_name_plural = "Serviços do projeto"
        ordering = ["-created_at"]

    def __str__(self):
        label = " (importado)" if self.is_catalog_copy else ""
        return f"{self.name}{label}"


class ProjectServiceProduct(UUIDModel, TimeStampedModel):
    """Um material dentro da composição de um serviço específico do projeto.

    A quantidade é INDEPENDENTE do catálogo: adicionar, remover ou alterar aqui
    NUNCA afeta o ``ServiceComposition`` do catálogo. As linhas são cópias
    geradas no momento da importação do serviço.
    """

    project_service = models.ForeignKey(
        ProjectService,
        verbose_name="Serviço do projeto",
        on_delete=models.CASCADE,
        related_name="project_products",
    )
    product = models.ForeignKey(
        Product,
        verbose_name="Produto",
        on_delete=models.PROTECT,
        related_name="+",
    )
    quantity = models.DecimalField(
        "Quantidade",
        max_digits=12,
        decimal_places=2,
        default=1,
    )

    class Meta:
        verbose_name = "Material do serviço do projeto"
        verbose_name_plural = "Materiais dos serviços do projeto"
        ordering = ["product__name"]

    def __str__(self):
        return f"{self.product.name}: {self.quantity}"