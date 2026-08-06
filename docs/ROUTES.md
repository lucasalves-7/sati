# ROUTES.md

# Rotas do Projeto - SATI

## Objetivo

Este documento define todas as rotas oficiais do projeto SATI.

Toda nova página deverá possuir uma rota documentada antes de ser implementada.

Nenhuma URL deve ser criada sem atualização deste documento.

---

# Estrutura de Navegação

Atualmente o projeto possui apenas uma aplicação Django:

- core

Todas as rotas pertencem inicialmente a este aplicativo.

---

# Rotas Implementadas

## Página Inicial

URL

```
/
```

Nome

```
home
```

Responsabilidade

Apresentar a empresa, seus serviços e direcionar o visitante para o contato.

Status

✅ Planejada

---

# Rotas Futuras

## Sobre

URL

```
/sobre/
```

Nome

```
about
```

Objetivo

Apresentar a história, missão, visão e valores da SATI.

Status

🔜 Futura

---

## Serviços

URL

```
/servicos/
```

Nome

```
services
```

Objetivo

Apresentar detalhadamente todos os serviços oferecidos.

Status

🔜 Futura

---

## Projetos

URL

```
/projetos/
```

Nome

```
projects
```

Objetivo

Exibir projetos realizados e estudos de caso.

Status

🔜 Futura

---

## Contato

URL

```
/contato/
```

Nome

```
contact
```

Objetivo

Disponibilizar formulário, telefone, WhatsApp e localização.

Status

🔜 Futura

---

# Rotas Administrativas

As rotas administrativas são gerenciadas pelo Django.

```
/admin/
```

Não devem ser alteradas sem necessidade.

---

# Convenções

Todas as URLs devem:

- utilizar letras minúsculas;
- utilizar hífen apenas quando necessário;
- terminar com "/";
- possuir um nome (`name`) definido.

Exemplo:

```python
path("", views.home, name="home")
```

---

# Arquivos Responsáveis

As rotas deverão ser organizadas em:

```
core/urls.py
```

As views correspondentes deverão estar em:

```
core/views.py
```

---

# Organização

Cada rota deve possuir apenas uma responsabilidade.

As views devem ser simples e objetivas.

Quando houver necessidade de maior complexidade, considerar a separação em múltiplas views ou módulos, mantendo a arquitetura documentada.

---

# Evolução

Novas rotas somente poderão ser adicionadas após atualização deste documento.

Toda Sprint que criar uma nova página deverá atualizar este arquivo.

---

# Responsabilidade do OpenCode

O OpenCode deve:

- utilizar apenas as rotas documentadas;
- não criar novas URLs por iniciativa própria;
- não alterar nomes de rotas existentes;
- manter consistência entre URLs, views e templates.

---

Fim do documento.