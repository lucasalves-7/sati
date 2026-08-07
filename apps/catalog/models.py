"""Modelos do catalogo tecnico do SATI OS.

Base de conhecimento de produtos e servicos padronizados que futuros modulos
(Projetos, Estoque, Financeiro) consumirao. Este milestone guarda apenas a
estrutura — nao ha deducao de estoque, calculo de preco ou automacao.
"""

from django.db import models

from apps.common.models import TimeStampedModel, UUIDModel


class ProductCategory(UUIDModel, TimeStampedModel):
    """Agrupamento de produtos (Ex.: Eletrica, Iluminacao, Cortinas)."""

    name = models.CharField("Nome", max_length=120)
    active = models.BooleanField("Ativo", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Categoria de produto"
        verbose_name_plural = "Categorias de produtos"

    def __str__(self):
        return self.name


class Product(UUIDModel, TimeStampedModel, models.Model):
    """Item de estoque compravel para uma instalacao.

    Sem campo de preco de venda: o custo de material e registrado em
    ``purchase_price`` e o preco praticado sera calculado em milestones
    futuros, a partir desta base.
    """

    class Unit(models.TextChoices):
        UN = "un", "Unidade"
        M = "m", "Metro"
        M2 = "m2", "Metro²"
        ML = "ml", "Metro linear"
        PT = "pt", "Ponto"
        PC = "pc", "Par de condutores"
        JOGO = "jogo", "Jogo"
        ROLO = "rolo", "Rolo"

    name = models.CharField("Nome", max_length=160)
    sku = models.CharField("SKU", max_length=64, blank=True)
    category = models.ForeignKey(
        ProductCategory,
        verbose_name="Categoria",
        on_delete=models.PROTECT,
        related_name="products",
        null=True,
        blank=True,
    )
    supplier = models.CharField("Fornecedor", max_length=160, blank=True)
    purchase_price = models.DecimalField(
        "Preço de compra",
        max_digits=12,
        decimal_places=2,
        default=0,
    )
    unit = models.CharField(
        "Unidade",
        max_length=12,
        choices=Unit.choices,
        default=Unit.UN,
    )
    current_stock = models.DecimalField(
        "Estoque atual",
        max_digits=12,
        decimal_places=2,
        default=0,
    )
    minimum_stock = models.DecimalField(
        "Estoque mínimo",
        max_digits=12,
        decimal_places=2,
        default=0,
    )
    active = models.BooleanField("Ativo", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"

    def __str__(self):
        return self.name


class ServiceCategory(UUIDModel, TimeStampedModel):
    """Representativo de servico (Ex.: Instalacao, Projeto, Manutencao)."""

    name = models.CharField("Nome", max_length=120)
    active = models.BooleanField("Ativo", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Categoria de serviço"
        verbose_name_plural = "Categorias de serviços"

    def __str__(self):
        return self.name


class Service(UUIDModel, TimeStampedModel):
    """Servico padrao a ser executado em um projeto.

    A materia-prima tipica de cada servico e definida pelas composicoes
    (``ServiceComposition``), sem preco de venda — calculo futuro.
    """

    name = models.CharField("Nome", max_length=160)
    category = models.ForeignKey(
        ServiceCategory,
        verbose_name="Categoria",
        on_delete=models.PROTECT,
        related_name="services",
        null=True,
        blank=True,
    )
    description = models.TextField("Descrição", blank=True)
    estimated_time = models.DurationField(
        "Tempo estimado",
        blank=True,
        null=True,
        help_text="Duração prevista de execução do serviço.",
    )
    active = models.BooleanField("Ativo", default=True)

    class Meta:
        ordering = ["name"]
        verbose_name = "Serviço"
        verbose_name_plural = "Serviços"

    def __str__(self):
        return self.name


class ServiceComposition(UUIDModel, TimeStampedModel):
    """Material padrao consumido por um servico.

    Define WHAT produtos entram em cada servico e em que quantidade — a
    base para o futuro calculo de custo e precificacao.
    """

    service = models.ForeignKey(
        Service,
        verbose_name="Serviço",
        on_delete=models.CASCADE,
        related_name="compositions",
    )
    product = models.ForeignKey(
        Product,
        verbose_name="Produto",
        on_delete=models.PROTECT,
        related_name="compositions",
    )
    quantity = models.DecimalField(
        "Quantidade",
        max_digits=12,
        decimal_places=2,
        default=1,
    )

    class Meta:
        ordering = ["service__name", "product__name"]
        verbose_name = "Material do serviço"
        verbose_name_plural = "Materiais do serviço"

    def __str__(self):
        return f"{self.product.name}: {self.quantity}"