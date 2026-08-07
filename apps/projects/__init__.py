"""Modulo de Projetos do SATI OS.

O Projeto e o centro operacional da plataforma: todo evento operacional
(Estoque, Financeiro, Dashboard, Garantia) passara a existir dentro de um
Projeto em milestones futuros. Este milestone cria APENAS a fundacao —
sem deducao de estoque, sem registros financeiros, sem calculo de preco ou
metricas de dashboard.
"""

default_app_config = "apps.projects.apps.ProjectsConfig"