# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Existing Django project (Django 6, Python). Stack is fixed and not open for change:

- Django Templates, HTML5, CSS3, Vanilla JavaScript
- No frontend framework (no React/Vue/Angular/Bootstrap/Tailwind/jQuery)
- Single app `core`; static assets under `core/static/`; templates under `core/templates/`
- Files at root: `manage.py`, app `config/`, app `core/`

## Users

Primary: residential and commercial (home and business) owners in Brazil, researching home and building automation and seeking an individual quote. They land on the site wanting to understand SATI's offering and enter contact.

## Product Purpose

SATI is a Portuguese-language corporate site whose job is to present the company, transmit confidence, and convert visits into commercial contact. Success = the visitor trusts the company and submits a quote/contact request, not on-page transactions. The site is a marketing surface; no account, commerce, or logged-in functionality exists or is planned here.

## Positioning

SATI positions itself as a premium technology company — integrated, turnkey home & corporate automation projects (consultation, project, install, ongoing support) — delivering a single connected ecosystem per client, never as a hardware installer. The public identity claims personalized projects, integration with major automation platforms (Alexa, Google Home, etc.), intelligent security (cameras, sensors, monitoring), and specialized support.

## Operating Context

Site language is pt-BR (`<html lang="pt-BR">`). Visual and architectural decisions are governed by bindings the project itself maintains in `docs/` and must be honored by future work:

- `docs/ARCHITECTURE.md` — structure, stack, no-frontend-framework rule, sprint-driven flow
- `docs/VISUAL_IDENTITY.md` + `docs/ART_DIRECTION.md` — brand look and feel
- `docs/DESIGN_SYSTEM.md`, `docs/COMPONENTS.md`, `docs/CODING_STANDARDS.md` — components, conventions

## Capabilities and Constraints

Current live routes: `/` (home) only. Planned futures in `docs/ROUTES.md`: `/sobre/`, `/servicos/`, `/projetos/`, `/contato/`. Admin at `/admin/`.

Documented service lines (from the site's own copy):

- Automação Residencial (lighting, climate, curtains, smart devices)
- Automação Corporativa (productivity and efficiency for business environments)
- Segurança Inteligente (cameras, sensors, monitoring)
- Controle por Voz (Alexa, Google Home)
- Projetos Personalizados
- Suporte Especializado

Undecided product facts (not invented):
- Real contact channels (email, phone, WhatsApp) and a real "Solicitar Orçamento" destination. Current copy uses placeholders (`contato@sati.com.br`, `(24) 99999-9999` placeholder phone; CTA links to `#`). The client must supply the real values before these become real fields — see Evidence on Hand.
- Real case studies / portfolio/projects gallery and the `/projetos/` route are not confirmed yet and must not be fabricated; the `/projetos/` page itself is only a documented future route, not established content.

State explicitly undecided facts instead of inventing them.

## Brand Commitments

Name, language and tone are set:

- Brand: SATI, name shown in `logo1.png` asset and footer `SATI` wordmark.
- Taglines in use: "Tecnologia para ambientes inteligentes." and "Tecnologia que trabalha. Você vive."
- Must read as a premium tech company — never an installer.
- Language: Portuguese (Brazil, pt-BR).
- Visual identity is deliberately bound by the project's own `docs/VISUAL_IDENTITY.md` and `docs/ART_DIRECTION.md` (dark ground, white text, blue accent-only, Poppins, fine lines/grids/soft glow, negative space; no neon/sci-fi/circuits, no dominant blue, no photo-dependent hero — "Typography + Graphic, never Text + Photo"). These are the incumbent visual rules the project has committed to.

## Evidence on Hand

Real, on-repo material today:

- Full home landing implemented under `core/templates/` (`pages/home.html` including components: hero, about, services, differentials, cta, footer, navbar) and `core/static/css/*`.
- Shape/narrative intent documented in `docs/` (STRATEGY/ART/VISUAL/DESIGN_SYSTEM/COMPONENTS/ARCHITECTURE/ROUTES/CODING_STANDARDS).
- Logo asset `core/static/images/logo1.png`, `favicon.png`.

Absences that must not be fabricated:

- No real contact details, no real phone/WhatsApp, no real email beyond the placeholder.
- No real customer testimonials, case studies, project gallery, pricing, or deployment/ASA numbers.
- No live demo/autonomous installation imagery.

## Product Principles

1. The site converts: every section exists to move the visitor toward a quote/contact request; design serves trust and action, not decoration.
2. Premium-over-installer: position as a technology company offering integrated, personalized end-to-end automation.
3. Quality over volume: negative space, few elements, high legibility, restrained motion and color (blue accent only) — never excess or decoration without purpose.
4. Nobody-gets-lost: honesty about open/undecided facts; never invent real contact, proof, or claims the client hasn't provided.
5. Web-first, accessible, responsive: mobile-first, keyboard navigable, good contrast; works on desktop, tablet, and smartphone.

## Accessibility & Inclusion

Required (per project's own `docs/VISUAL_IDENTITY.md` and `docs/DESIGN_SYSTEM.md`): high contrast, keyboard navigation, visible focus, comfortable readable type, large click targets, semantic HTML. Language is pt-BR. No additional accessibility standard is established. A SVG network graphic on the page is marked decorative/`aria-hidden`; ensure any non-decorative image has a text equivalent.