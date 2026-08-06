# COMPONENTS.md

# Componentes da Interface - SATI

## Objetivo

Este documento define todos os componentes reutilizáveis da interface da SATI.

Todo componente deve possuir uma única responsabilidade e ser reutilizado sempre que possível.

Nenhum componente deve ser criado sem necessidade.

---

# Organização

Todos os componentes devem ser armazenados em:

```
core/templates/components/
```

Cada componente deve possuir uma responsabilidade bem definida.

---

# Regras Gerais

Todos os componentes devem:

- possuir apenas uma responsabilidade;
- ser reutilizáveis;
- utilizar HTML semântico;
- respeitar o Design System;
- não conter estilos inline;
- não conter JavaScript inline;
- ser facilmente compreendidos.

---

# Lista de Componentes

## Navbar

Arquivo

```
components/navbar.html
```

Responsabilidade

- Exibir a identidade visual da empresa.
- Permitir navegação entre páginas.
- Exibir CTA principal quando necessário.

---

## Hero

Arquivo

```
components/hero.html
```

Responsabilidade

- Apresentar a empresa.
- Comunicar a proposta de valor.
- Direcionar o usuário para a ação principal.

---

## About

Arquivo

```
components/about.html
```

Responsabilidade

Apresentar a empresa.

Explicar:

- quem somos;
- nossa missão;
- nossos diferenciais.

---

## Services

Arquivo

```
components/services.html
```

Responsabilidade

Apresentar os serviços oferecidos pela SATI.

Cada serviço poderá ser exibido através de um card reutilizável.

---

## Service Card

Arquivo

```
components/service_card.html
```

Responsabilidade

Representar visualmente um único serviço.

Pode ser reutilizado em qualquer página.

---

## Process

Arquivo

```
components/process.html
```

Responsabilidade

Mostrar como funciona o atendimento da SATI.

Exemplo:

Contato

↓

Visita

↓

Projeto

↓

Instalação

↓

Suporte

---

## CTA

Arquivo

```
components/cta.html
```

Responsabilidade

Convidar o visitante para entrar em contato.

Deve possuir apenas um objetivo:

gerar conversão.

---

## Footer

Arquivo

```
components/footer.html
```

Responsabilidade

Encerrar a página contendo:

- informações da empresa;
- contatos;
- links rápidos;
- redes sociais.

---

## Button

Arquivo

```
components/button.html
```

Responsabilidade

Padronizar todos os botões do sistema.

Não criar múltiplos modelos sem necessidade.

---

## Section Title

Arquivo

```
components/section_title.html
```

Responsabilidade

Padronizar títulos das seções.

Sempre reutilizar.

---

## Section Subtitle

Arquivo

```
components/section_subtitle.html
```

Responsabilidade

Padronizar subtítulos das seções.

---

# Componentes Futuros

Quando necessário poderão ser adicionados:

- testimonial_card
- project_card
- partner_card
- faq
- modal
- form_contact
- timeline
- statistics
- gallery

Esses componentes somente deverão ser implementados quando existir uma Sprint correspondente.

---

# Regras para Criação

Um novo componente somente poderá ser criado quando:

- possuir responsabilidade própria;
- existir possibilidade de reutilização;
- simplificar a manutenção do projeto.

Caso contrário, utilizar HTML diretamente na página.

---

# Regras para Alteração

O OpenCode nunca deve:

- renomear componentes;
- mover componentes;
- alterar componentes utilizados por outras páginas sem solicitação.

Toda alteração estrutural deverá estar documentada em uma Sprint.

---

# Convenção de Nomes

Todos os componentes devem utilizar:

- letras minúsculas;
- palavras separadas por "_".

Exemplos:

```
navbar.html
hero.html
service_card.html
section_title.html
```

---

# Evolução

A lista de componentes deverá crescer apenas conforme novas necessidades do projeto.

Não criar componentes antecipadamente.

---

Fim do documento.