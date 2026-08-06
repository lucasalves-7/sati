# CODING_STANDARDS.md

# Padrões de Desenvolvimento - SATI

## Objetivo

Este documento define os padrões de desenvolvimento do projeto SATI.

Toda implementação deve seguir estas diretrizes para manter o código organizado, consistente e de fácil manutenção.

Estas regras são obrigatórias para qualquer Sprint.

---

# Filosofia

O projeto segue uma regra simples:

> Código simples é melhor do que código inteligente.

Todo código deve priorizar:

- Clareza
- Organização
- Legibilidade
- Facilidade de manutenção

Nunca escrever código apenas para reduzir linhas.

---

# Responsabilidade

Cada arquivo deve possuir apenas uma responsabilidade.

Evitar arquivos gigantes.

Evitar componentes que fazem muitas coisas.

---

# HTML

Todo HTML deve ser:

- semântico;
- organizado;
- identado corretamente;
- fácil de ler.

Sempre utilizar elementos apropriados.

Exemplos:

- header
- nav
- main
- section
- article
- footer

Evitar excesso de divs quando houver elementos semânticos disponíveis.

---

# Templates

Todo template deve utilizar:

- {% extends %}
- {% include %}
- {% block %}

Sempre reutilizar componentes.

Evitar duplicação de código.

---

# CSS

Todo CSS deve:

- utilizar variáveis sempre que possível;
- evitar repetição;
- respeitar o Design System;
- ser organizado por responsabilidade.

Não utilizar:

- !important (exceto quando absolutamente necessário)
- estilos inline

---

# JavaScript

Todo JavaScript deve ser:

- modular;
- organizado;
- comentado quando necessário;
- escrito em JavaScript puro.

Não utilizar bibliotecas externas sem aprovação.

Evitar manipulação excessiva do DOM.

---

# Python

Todo código Python deve seguir as boas práticas do Django.

Evitar lógica desnecessária nas Views.

Sempre que possível:

- funções pequenas;
- nomes descritivos;
- responsabilidade única.

---

# Nomeação

Todos os nomes devem ser claros.

Exemplos:

Correto:

home.html

services.html

navbar.html

service_card.html

Errado:

teste.html

pagina2.html

novo.html

component1.html

---

# Comentários

Comentar apenas quando necessário.

Não comentar o óbvio.

Priorizar comentários que expliquem decisões importantes.

---

# Organização

Nunca mover arquivos sem necessidade.

Nunca criar arquivos fora da arquitetura definida.

Toda nova estrutura deverá estar documentada.

---

# Reutilização

Antes de criar qualquer componente, verificar se já existe outro capaz de atender à mesma necessidade.

Evitar duplicação.

---

# Responsividade

Todo componente deve funcionar corretamente em:

- Desktop
- Tablet
- Smartphone

A responsividade faz parte da implementação.

---

# Performance

Evitar:

- JavaScript desnecessário;
- CSS duplicado;
- carregamentos excessivos.

Sempre buscar soluções simples.

---

# Acessibilidade

Sempre considerar:

- textos alternativos quando necessário;
- navegação por teclado;
- contraste adequado;
- elementos clicáveis acessíveis.

---

# Alterações

O OpenCode nunca deve:

- alterar componentes não relacionados à Sprint;
- modificar arquitetura;
- renomear arquivos;
- mover pastas;
- criar funcionalidades não solicitadas.

---

# Git

Cada Sprint representa uma unidade lógica de desenvolvimento.

O código entregue deve estar pronto para ser revisado antes do commit.

---

# Responsabilidade do OpenCode

Ao implementar uma Sprint, o OpenCode deve:

- ler toda a documentação da pasta `/docs`;
- respeitar integralmente a arquitetura do projeto;
- seguir o Design System;
- utilizar os componentes existentes;
- cumprir exatamente os requisitos da Sprint;
- informar todos os arquivos modificados ao final da implementação.

Nenhuma decisão arquitetural deve ser tomada durante a implementação.

Caso exista dúvida, a implementação deve parar e aguardar orientação.

---

Fim do documento.