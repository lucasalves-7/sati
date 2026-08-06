# ARCHITECTURE.md

# Arquitetura do Projeto SATI

## Objetivo

Este documento define a arquitetura oficial do projeto SATI.

Toda implementação deve seguir esta documentação. Nenhuma decisão estrutural deve ser tomada sem antes atualizar este documento.

O objetivo é manter o projeto organizado, consistente e escalável durante todo o seu ciclo de desenvolvimento.

---

# Sobre a SATI

A SATI é uma empresa especializada em automação residencial e corporativa.

O site tem como principal objetivo apresentar os serviços da empresa, transmitir confiança ao visitante e converter acessos em contatos comerciais.

O foco do projeto é simplicidade, qualidade e boa experiência do usuário.

---

# Stack Oficial

O projeto utiliza exclusivamente:

- Python
- Django
- Django Templates
- HTML5
- CSS3
- JavaScript (Vanilla)

Não utilizamos frameworks frontend.

Não utilizar:

- React
- Vue
- Angular
- Bootstrap
- Tailwind
- jQuery

---

# Estrutura do Projeto

```
SATI/

config/
core/
docs/
media/
manage.py
```

## Config

Responsável pelas configurações globais do Django.

Exemplo:

- settings.py
- urls.py
- wsgi.py
- asgi.py

Nenhuma lógica de negócio deve existir nesta pasta.

---

## Core

Aplicação principal do projeto.

Todo o desenvolvimento acontece inicialmente dentro deste aplicativo.

Enquanto não existir necessidade técnica, novos aplicativos Django não deverão ser criados.

---

## Templates

Toda interface do sistema será construída utilizando Django Templates.

Estrutura:

```
templates/

base.html

components/

pages/
```

### components

Contém componentes reutilizáveis.

Exemplos:

- navbar
- footer
- botões
- cards
- formulários

### pages

Contém páginas completas do sistema.

Exemplos:

- home
- serviços
- contato

---

## Static

Todos os arquivos estáticos ficam nesta pasta.

Estrutura prevista:

```
static/

css/

js/

images/

icons/
```

---

## Media

Armazena arquivos enviados pelo sistema.

No momento não existe upload de arquivos.

---

## Docs

Toda documentação oficial do projeto.

Nenhuma decisão importante deve ficar apenas em conversas.

Tudo deve ser documentado.

---

# Filosofia de Desenvolvimento

O projeto segue os seguintes princípios:

- Simplicidade antes de complexidade.
- Organização antes de velocidade.
- Componentização quando necessário.
- Código legível acima de código inteligente.
- Reutilização sempre que possível.
- Alterações pequenas e controladas.

---

# Organização

Antes de implementar qualquer funcionalidade, deve existir uma Sprint correspondente na pasta:

```
docs/sprints/
```

Nenhuma implementação deve ocorrer sem documentação.

---

# Fluxo Oficial

Arquitetura

↓

Documentação

↓

Sprint

↓

Implementação

↓

Revisão

↓

Commit

---

# Crescimento do Projeto

O projeto começa utilizando apenas o aplicativo **core**.

Novos aplicativos Django somente poderão ser criados quando existir uma justificativa técnica clara.

Exemplos:

- blog
- dashboard
- orçamento
- autenticação

Até esse momento, todo desenvolvimento permanece centralizado no **core**.

---

# Responsabilidade do OpenCode

O OpenCode atua exclusivamente como implementador.

Ele deve:

- respeitar esta arquitetura;
- nunca criar estruturas diferentes das documentadas;
- nunca mover arquivos sem solicitação;
- nunca alterar partes não relacionadas à Sprint;
- seguir rigorosamente toda documentação presente na pasta `/docs`.

Caso exista conflito entre uma Sprint e a arquitetura, a arquitetura prevalece.

---

Fim do documento.