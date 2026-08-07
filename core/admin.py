# Modelo `core.Lead` é a captura da Landing Page. A gestão de Leads vive no
# CRM (`apps.crm.Lead`); para evitar entrada duplicada no sidebar, o modelo
# legado não é registrado no painel admin. (apenas display; o fluxo da
# landing permanece intacto via views.create_lead)