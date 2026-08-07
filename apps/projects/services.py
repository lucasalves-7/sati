"""Serviços de negócio do módulo de Projetos.

Executa a importação de serviços a partir do catálogo técnico: cria uma
**cópia independente** do template dentro do projeto. O ponto-chave é a
dissociação: após a cópia, alterar o serviço do projeto (nome, tempo,
produtos, quantidades) nunca toca o template ``catalog.Service`` de origem.
"""

from django.db import transaction

from apps.catalog.models import Service
from apps.projects.models import ProjectService, ProjectServiceProduct


@transaction.atomic
def import_service_to_project(project, catalog_service: Service) -> tuple[ProjectService, bool]:
    """Importa ``catalog_service`` para ``project`` criando uma cópia própria.

    Cria um ``ProjectService`` com nome/descrição/tempo copiados e gera novas
    linhas de ``ProjectServiceProduct`` a partir das composições do catálogo,
    com quantidades próprias. Retorna ``(project_service, created)``.

    Independência garantida:
    - o projeto tem os próprios ``name``/``description``/``estimated_time``;

    composição (``ProjectService`` -> ``ProjectServiceProduct``);
    - ``catalog_service`` é apenas rastreio (SET_NULL), nunca fonte dos dados
      atuais do projeto;
    - se o serviço já foi importado, retorna o existente sem duplicar.
    """
    existing = ProjectService.objects.filter(
        project=project, catalog_service=catalog_service
    ).first()
    if existing:
        return existing, False

    project_service = ProjectService.objects.create(
        project=project,
        catalog_service=catalog_service,
        is_catalog_copy=True,
        name=catalog_service.name,
        description=catalog_service.description,
        estimated_time=catalog_service.estimated_time,
    )
    for composition in catalog_service.compositions.select_related("product"):
        ProjectServiceProduct.objects.create(
            project_service=project_service,
            product=composition.product,
            quantity=composition.quantity,
        )
    return project_service, True


def create_custom_service(project, name: str, description: str = "", estimated_time=None) -> ProjectService:
    """Cria um serviço totalmente customizado dentro do projeto.

    ``is_catalog_copy=False``: sem referência ao catálogo. Após a criação o
    registro se comporta exatamente como um serviço importado, com composição
    (``ProjectServiceProduct``) livremente editável.
    """
    return ProjectService.objects.create(
        project=project,
        is_catalog_copy=False,
        name=name,
        description=description,
        estimated_time=estimated_time,
    )