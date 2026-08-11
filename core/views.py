import json
from urllib.parse import quote

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from apps.crm.models import Lead, LeadSource, LeadStatus


def home(request):
    return render(request, "pages/home.html")

# Rotulos exibidos no formulario e na mensagem do WhatsApp.
INTEREST_LABELS = [
    "Iluminação",
    "Cortinas",
    "Climatização",
    "Segurança",
    "Áudio e vídeo",
    "Controle por voz",
    "Projeto completo",
    "Gostaria de uma consultoria para entender as possibilidades",
]

PROJECT_TYPE_LABELS = {
    "residencial": "Residencial",
    "comercial": "Comercial",
}


def _whatsapp_url(message: str) -> str:
    """ Monta o link wa.me com a mensagem ja codificada. """
    number = getattr(settings, "SATI_WHATSAPP_NUMBER", "").strip()
    return f"https://wa.me/{number}?text={quote(message)}"


def _build_message(data: dict) -> str:
    """ Mensagem final do lead, no formato aprovado para o WhatsApp. """
    interests = "\n".join(f"- {label}" for label in data["interests"])
    lines = [
        "Olá!",
        "",
        "Gostaria de solicitar um orçamento para um projeto de automação.",
        "",
        f"Nome: {data['name']}",
        f"Tipo: {PROJECT_TYPE_LABELS[data['project_type']]}",
        f"Cidade: {data['city']}",
        "",
        "Interesses:",
        "",
        interests,
    ]
    if data.get("description"):
        lines += ["", "Detalhes:", "", data["description"]]
    lines += ["", "Obrigado!"]
    return "\n".join(lines)


@require_POST
def create_lead(request):
    try:
        payload = json.loads(request.body or b"{}")
    except json.JSONDecodeError:
        return JsonResponse(
            {"ok": False, "errors": {"__all__": "Não foi possível processar sua solicitação."}},
            status=400,
        )

    name = (payload.get("name") or "").strip()
    phone = (payload.get("phone") or "").strip()
    city = (payload.get("city") or "").strip()
    project_type = (payload.get("project_type") or "").strip()
    description = (payload.get("description") or "").strip()
    raw_interests = payload.get("interests")

    errors = {}
    if not name:
        errors["name"] = "Preencha o seu nome."
    if not phone:
        errors["phone"] = "Informe o seu WhatsApp."
    else:
        digits = "".join(ch for ch in phone if ch.isdigit())
        if len(digits) < 8:
            errors["phone"] = "Informe um WhatsApp válido."
    if not city:
        errors["city"] = "Informe a cidade do projeto."
    if project_type not in PROJECT_TYPE_LABELS:
        errors["project_type"] = "Selecione o tipo de projeto."
    if not isinstance(raw_interests, list) or not raw_interests:
        errors["interests"] = "Selecione ao menos um interesse."

    if errors:
        return JsonResponse({"ok": False, "errors": errors}, status=400)

    interests = [label for label in INTEREST_LABELS if label in raw_interests]

    if getattr(settings, "SATI_PERSIST_LEADS", True):
        lead = Lead.objects.create(
            name=name,
            phone=phone,
            city=city,
            project_type=project_type,
            interests=", ".join(interests),
            optional_description=description,
            lead_source=LeadSource.LANDING_PAGE,
            status=LeadStatus.NEW,
        )
        lead_id = lead.pk
    else:
        # Ambiente serverless (Vercel): sem SQLite persistente. O lead segue
        # apenas para o WhatsApp; nenhuma escrita no banco é tentada.
        lead_id = None

    message = _build_message(
        {
            "name": name,
            "phone": phone,
            "city": city,
            "project_type": project_type,
            "interests": interests,
            "description": description,
        }
    )

    return JsonResponse(
        {
            "ok": True,
            "lead_id": lead_id,
            "whatsapp_url": _whatsapp_url(message),
        }
    )