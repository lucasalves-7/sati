from django import forms
from django.contrib import admin, messages
from django.utils.html import format_html
from unfold.admin import ModelAdmin

from apps.common.phones import only_digits
from apps.crm.models import Client, Lead, LeadSource, LeadStatus
from apps.crm.services import convert_lead_on_status, convert_lead_to_client


class LeadAdminForm(forms.ModelForm):
    """Form do Lead — textareas com altura controlada (campos extensos)."""

    class Meta:
        model = Lead
        fields = "__all__"
        widgets = {
            "interests": forms.Textarea(attrs={"rows": 4, "cols": 60}),
            "optional_description": forms.Textarea(attrs={"rows": 6, "cols": 60}),
        }


def _status_badge(status) -> str:
    """Emblema de status pequeno, arredondado e sem emoji, aderente ao SATI OS."""
    LABELS = {
        LeadStatus.NEW: ("new", "Novo"),
        LeadStatus.IN_PROGRESS: ("in_progress", "Em atendimento"),
        LeadStatus.QUOTE_SENT: ("quote_sent", "Orçamento enviado"),
        LeadStatus.LOST: ("lost", "Desistência"),
        LeadStatus.CONVERTED: ("converted", "Convertido"),
    }
    variant, label = LABELS.get(status, ("new", status.label))
    return format_html(
        '<span class="sati-badge sati-badge--{0}">{1}</span>',
        variant,
        label,
    )


@admin.register(Lead)
class LeadAdmin(ModelAdmin):
    form = LeadAdminForm
    list_display = (
        "name",
        "phone",
        "city",
        "lead_source",
        "show_status",
        "assigned_to",
        "created_at",
    )
    list_display_links = ("name",)
    list_filter = ("status", "city", "lead_source", "assigned_to")
    search_fields = ("name", "phone", "city")
    list_per_page = 50
    readonly_fields = ("id", "created_at", "updated_at")

    fieldsets = (
        (None, {
            "fields": ("name", "phone", "city", "project_type"),
            "classes": ("wide",),
        }),
        ("Projeto", {
            "fields": ("interests", "optional_description"),
            "classes": ("wide",),
        }),
        ("Comercial", {
            "fields": ("lead_source", "status", "assigned_to"),
        }),
        ("Auditoria", {
            "classes": ("collapse",),
            "fields": ("id", "created_at", "updated_at"),
        }),
    )

    actions = ["convert_to_client"]

    @admin.display(description="Status")
    def show_status(self, obj):
        return _status_badge(LeadStatus(obj.status))

    @admin.action(description="Converter em Cliente")
    def convert_to_client(self, request, queryset):
        converted = 0
        already = 0
        for item in queryset:
            _, created = convert_lead_to_client(item)
            converted += int(created)
            already += int(not created)

        if already and not converted:
            level = messages.WARNING
            text = "Os leads selecionados já eram clientes."
        else:
            level = messages.SUCCESS
            text = f"{converted} lead(s) convertidos em cliente(s)."
            if already:
                text += f" {already} já eram clientes."

        self.message_user(request, text, level)

    def save_model(self, request, obj, form, change):
        """Converte automaticamente quando o Lead e salvo como ``Convertido``.

        A logica de conversao vive em ``apps.crm.services``; aqui apenas
        dispara-se o servico e escolhe-se a mensagem adequada.
        """
        super().save_model(request, obj, form, change)

        new_status = form.cleaned_data.get("status")
        if new_status == LeadStatus.CONVERTED:
            _, created = convert_lead_on_status(obj)
            if created:
                self.message_user(request, "Cliente criado com sucesso.", messages.SUCCESS)
            else:
                self.message_user(request, "Este Lead já foi convertido anteriormente.", messages.WARNING)


class ClientAdminForm(forms.ModelForm):
    """Form do perfil do Cliente.

    O topo da pagina e informacional (via ``profile_header``); aqui ficam os
    campos editaveis. Nome, WhatsApp, Cidade e Origem do Lead vivem no Lead de
    origem — este form os expoe e, ao salvar, os persiste de volta no Lead.
    O telefone e normalizado para digitos antes de gravar.
    """

    name = forms.CharField(max_length=120, label="Nome")
    phone = forms.CharField(max_length=40, label="WhatsApp")
    city = forms.CharField(max_length=120, label="Cidade")
    lead_source = forms.ChoiceField(choices=LeadSource.choices, label="Origem do Lead")

    class Meta:
        model = Client
        fields = ("customer_since", "internal_notes")
        widgets = {
            "internal_notes": forms.Textarea(
                attrs={
                    "rows": 5,
                    "style": "height:120px; min-height:120px; resize:vertical;",
                    "placeholder": "Anotações administrativas sobre o relacionamento.",
                }
            ),
        }

    class Media:
        css = {"all": ("css/sati-admin.css",)}
        js = ("admin/js/sati-phone-mask.js",)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        instance = self.instance
        if instance and instance.pk:
            self.fields["name"].initial = instance.name
            self.fields["phone"].initial = instance.phone
            self.fields["city"].initial = instance.city
            self.fields["lead_source"].initial = instance.lead.lead_source

    def save(self, commit=True):
        client = super().save(commit=commit)
        # O admin chama save(commit=False) para montar a instancia e salvar
        # depois. O Lead e um objeto separado e nao acompanha esse fluxo, entao
        # persistimos os campos do Lead aqui mesmo, de forma independente.
        lead = client.lead
        lead.name = self.cleaned_data["name"]
        lead.phone = only_digits(self.cleaned_data["phone"])
        lead.city = self.cleaned_data["city"]
        lead.lead_source = self.cleaned_data["lead_source"]
        lead.save()
        return client


@admin.register(Client)
class ClientAdmin(ModelAdmin):
    """Pagina do cliente como um perfil de CRM.

    Topo: cartao de resumo horizontal (codigo, nome, WhatsApp, cidade, cliente
    desde) + a unica acao primaria "Conversar no WhatsApp". Abaixo, a secao
    "Dados do Cliente" com os campos editaveis.
    """

    form = ClientAdminForm
    list_display = ("code", "name", "phone_display", "city", "customer_since")
    search_fields = ("code", "lead__name", "lead__phone", "lead__city")
    list_filter = ("customer_since",)
    readonly_fields = (
        "id",
        "code",
        "profile_header",
        "created_at",
        "updated_at",
    )
    list_per_page = 50

    fieldsets = (
        (None, {"fields": ("profile_header",), "classes": ("wide",)}),
        ("Dados do Cliente", {"classes": ("wide",), "fields": ("name", "phone", "city", "lead_source", "customer_since", "internal_notes")}),
        ("Auditoria", {"classes": ("collapse",), "fields": ("id", "code", "created_at", "updated_at")}),
    )

    def has_add_permission(self, request):
        return False

    def get_search_results(self, request, queryset, search_term):
        """Busca independente de formatacao: normaliza o termo para digitos.

        Assim "24999248676", "999248676" e "(24) 99924-8676" encontram o mesmo
        cliente.
        """
        queryset, use_distinct = super().get_search_results(request, queryset, search_term)
        digits = only_digits(search_term)
        if digits and digits != search_term:
            queryset = queryset | self.model._default_manager.filter(lead__phone__icontains=digits)
            use_distinct = True
        return queryset, use_distinct

    @admin.display(description="WhatsApp", ordering="lead__phone")
    def phone_display(self, obj):
        return obj.phone

    @admin.display(description="Perfil")
    def profile_header(self, obj):
        customer_since = obj.customer_since.strftime("%d/%m/%Y") if obj.customer_since else "—"
        return format_html(
            '<div class="sati-profile">'
            '<div class="sati-profile__bar">'
            '<span class="sati-profile__code">{code}</span>'
            '<h2 class="sati-profile__name">{name}</h2>'
            "</div>"
            '<div class="sati-profile__meta">'
            '<span>📱 {phone}</span>'
            '<span class="sati-profile__sep">·</span>'
            '<span>📍 {city}</span>'
            '<span class="sati-profile__sep">·</span>'
            '<span>🗓 Cliente desde {since}</span>'
            "</div>"
            '<div class="sati-profile__actions">'
            '<a class="sati-whatsapp" href="{url}" target="_blank" rel="noopener noreferrer">'
            "🟢 Conversar no WhatsApp</a>"
            "</div>"
            "</div>",
            code=obj.code,
            name=obj.name,
            phone=obj.phone,
            city=obj.city,
            since=customer_since,
            url=obj.whatsapp_url,
        )