"""Admin do módulo de Projetos (Django Unfold).

Organização:
- ``ProjectAdmin``: página do centro operacional. Campo ``client`` e
  ``responsible`` com autocomplete (busca de cliente por código/nome/formato
  de telefone). ``ProjectServiceInline`` permite adicionar serviços — tanto
  importados do catálogo (escolhendo o template em ``catalog`` ~ escolha) quanto
  customizados (nome livre).
- ``ProjectServiceAdmin``: página de cada serviço do projeto, onde a composição
  (``ProjectServiceProductInline``) é editável de forma independente do
  catálogo — add/remover/quantidades ficam à vontade.
"""

from django import forms
from django.contrib import admin
from django.urls import reverse
from django.utils.html import format_html
from unfold.admin import ModelAdmin, TabularInline

from apps.projects.models import Project, ProjectService, ProjectServiceProduct


class ProjectServiceProductInline(TabularInline):
    """Composição (produtos+quantidades) de um serviço do projeto.

    Totalmente independente do catálogo: adicionar/remover/alterar aqui não
    toca o catálalo (``ServiceComposition``).
    """

    model = ProjectServiceProduct
    extra = 1
    autocomplete_fields = ("product",)


class ProjectServiceForm(forms.ModelForm):
    """Form do serviço inline — importar do catálogo ou criar custom.

    Ao escolher ``catalog_service``, copia nome/descrição/tempo e marca como
    ``Importado do catálogo``. Sem ``catalog_service`` vira um serviço custom.
    """

    class Meta:
        model = ProjectService
        fields = ("catalog_service", "name", "description", "estimated_time")
        widgets = {
            "description": forms.Textarea(attrs={"rows": 3}),
        }

    def clean(self):
        data = super().clean()
        catalog = data.get("catalog_service")
        if catalog is not None:
            self.instance.is_catalog_copy = True
            if not (data.get("name") or "").strip():
                data["name"] = catalog.name
            if not data.get("description"):
                data["description"] = catalog.description
            if not data.get("estimated_time") and catalog.estimated_time:
                data["estimated_time"] = catalog.estimated_time
        else:
            self.instance.is_catalog_copy = False
        return data


class ProjectServiceInline(TabularInline):
    """Serviços dentro de um projeto (importáveis do catálogo ou custom)."""

    model = ProjectService
    form = ProjectServiceForm
    extra = 1
    autocomplete_fields = ("catalog_service",)
    readonly_fields = ("composition_link",)
    fields = ("catalog_service", "name", "description", "estimated_time", "composition_link")

    @admin.display(description="Composição")
    def composition_link(self, obj):
        if not obj.pk:
            return "—"
        url = reverse("admin:projects_projectservice_change", args=[obj.pk])
        count = obj.project_products.count()
        return format_html('<a href="{}">{} material(is)</a> → editar composição', url, count)


@admin.register(Project)
class ProjectAdmin(ModelAdmin):
    list_display = (
        "code",
        "name",
        "client_display",
        "project_type_display",
        "status_display",
        "responsible",
        "start_date",
        "expected_delivery_date",
    )
    list_filter = ("status", "project_type")
    search_fields = (
        "code",
        "name",
        "client__code",
        "client__lead__name",
        "client__lead__phone",
    )
    autocomplete_fields = ("client", "responsible")
    readonly_fields = ("code", "id", "created_at", "updated_at")
    list_per_page = 50
    inlines = [ProjectServiceInline]

    fieldsets = (
        (
            None,
            {"fields": ("code", "client", "name", "project_type", "status", "responsible")},
        ),
        (
            "Datas",
            {"fields": ("start_date", "expected_delivery_date", "completion_date")},
        ),
        ("Observações", {"fields": ("notes",)}),
        ("Auditoria", {"classes": ("collapse",), "fields": ("id", "created_at", "updated_at")}),
    )

    @admin.display(description="Cliente", ordering="client__code")
    def client_display(self, obj):
        url = reverse("admin:crm_client_change", args=[obj.client_id])
        return format_html(
            '{}</a> <span class="muted">{}</span>',
            f'<a href="{url}">{obj.client.code}</a>',
            obj.client.name,
        )

    @admin.display(description="Status")
    def status_display(self, obj):
        return format_html('<span class="badge badge-{}">{}</span>', obj.status, obj.get_status_display())

    @admin.display(description="Tipo")
    def project_type_display(self, obj):
        return obj.get_project_type_display()


@admin.register(ProjectService)
class ProjectServiceAdmin(ModelAdmin):
    """Página de um serviço do projeto — edição da composição.

    Chegando na inline do Projeto, o menu "Composição" aponta para esta página
    (via ``composition_link``). Aqui o administrador gerencia os materiais do
    serviço de forma totalmente independente do catálogo técnico.
    """

    list_display = ("name", "project", "is_catalog_copy", "estimated_time")
    list_filter = ("is_catalog_copy",)
    search_fields = ("name", "project__code", "project__name")
    readonly_fields = ("id", "created_at", "updated_at")
    inlines = [ProjectServiceProductInline]

    fieldsets = (
        (None, {"fields": ("project", "catalog_service", "is_catalog_copy")}),
        ("Serviço", {"fields": ("name", "description", "estimated_time")}),
        ("Auditoria", {"classes": ("collapse",), "fields": ("id", "created_at", "updated_at")}),
    )

    @admin.display(description="Importado")
    def is_catalog_copy(self, obj):
        return format_html(
            '<span class="badge badge-{}">{}</span>',
            "ok" if obj.is_catalog_copy else "off",
            "Do catálogo" if obj.is_catalog_copy else "Custom",
        )