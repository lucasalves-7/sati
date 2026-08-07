"""Backfill: normaliza telefones (só dígitos) e gera códigos de cliente.

Dados pré-existentes podem ter telefones com formatação e cliente(s) sem
código. Esta migração dirige uma única vez esses valores antes de colocarmos
os registros em uso com o novo fluxo de busca normalizada.
"""

from django.db import migrations

from apps.common.phones import only_digits


def normalize_phones_and_codes(apps, schema_editor):
    Lead = apps.get_model("crm", "Lead")
    Client = apps.get_model("crm", "Client")

    for lead in Lead.objects.all():
        digits = only_digits(lead.phone)
        if digits != lead.phone:
            lead.phone = digits
            lead.save(update_fields=["phone"])

    prefix = "CLI"
    next_number = 1
    existing_codes = set(
        Client.objects.filter(code__startswith=f"{prefix}-").values_list("code", flat=True)
    )
    for client in Client.objects.order_by("created_at").iterator():
        if client.code:
            continue
        while f"{prefix}-{next_number:06d}" in existing_codes:
            next_number += 1
        code = f"{prefix}-{next_number:06d}"
        existing_codes.add(code)
        client.code = code
        client.save(update_fields=["code"])
        next_number += 1


class Migration(migrations.Migration):

    dependencies = [
        ("crm", "0002_client_code"),
    ]

    operations = [
        migrations.RunPython(normalize_phones_and_codes, migrations.RunPython.noop),
    ]