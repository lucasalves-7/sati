---
name: SATI
description: Tecnologia para ambientes inteligentes.
colors:
  signal-blue: "#2563eb"
  signal-blue-deep: "#1d4ed8"
  vantablack-ink: "#0a0a0a"
  charcoal: "#1a1a1a"
  charcoal-hover: "#242424"
  pure-white: "#ffffff"
  mist: "#a3a3a3"
  haze: "#525252"
  hairline: "#2a2a2a"
  success: "#22c55e"
  warning: "#f59e0b"
  danger: "#ef4444"
typography:
  display:
    fontFamily: "Poppins, sans-serif"
    fontSize: "clamp(2.25rem, 5vw, 3.75rem)"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "normal"
  headline:
    fontFamily: "Poppins, sans-serif"
    fontSize: "2.25rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "normal"
  title:
    fontFamily: "Poppins, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 600
    lineHeight: 1.25
    letterSpacing: "normal"
  body:
    fontFamily: "Poppins, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.75
    letterSpacing: "normal"
  label:
    fontFamily: "Poppins, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 500
    lineHeight: 1.25
    letterSpacing: "0.02em"
rounded:
  sm: "4px"
  md: "8px"
  lg: "12px"
  xl: "16px"
spacing:
  xs: "4px"
  sm: "8px"
  md: "16px"
  lg: "24px"
  xl: "32px"
  xx: "48px"
  3xl: "64px"
components:
  button-primary:
    backgroundColor: "{colors.signal-blue}"
    textColor: "{colors.pure-white}"
    rounded: "{rounded.md}"
    padding: "8px 24px"
  button-primary-hover:
    backgroundColor: "{colors.signal-blue-deep}"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.pure-white}"
    rounded: "{rounded.md}"
    padding: "8px 24px"
  card:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.pure-white}"
    rounded: "{rounded.lg}"
    padding: "32px"
  card-hover:
    backgroundColor: "{colors.charcoal-hover}"
---

# Design System: SATI

## Overview

**Creative North Star: "The Quiet Instrument"**

The SATI system is a single, calm instrument for living: technology that works so the person doesn't have to. The interface stays hushed at rest and wakes only where the visitor will act — a blue button, a hovered card, an active link, a status dot. Every element on screen exists to move a visitor toward a quote or a conversation; nothing is decoration. SATI must read as a premium technology company, never an installer.

The personality is precise and hushed at the same time. Blacks are near-infinite ink, whites are pure, body text is a quiet grey, and the single accent — a signal blue — is spent sparingly. Components sit flat at rest behind hairline borders and respond by subtly lifting their surface and outlining in blue. Type is one family (Poppins); hierarchy comes from weight and scale, never from a second font. Space is the primary design currency: a 4rem section rhythm with 2rem gutters keeps every block breathing.

The hero carries the only expressive signature: an abstract SVG network of thin curved lines, a bright core, connected nodes and an extremely soft blur — "Typography + Graphic, never Text + Photo." It is the one place the system permits glow.

**Key Characteristics:**
- Near-black ink ground with layered charcoal panels; pure-white foreground text.
- A single signal-blue accent reserved for action, interactivity and status — never a background.
- Poppins only; hierarchy from weight and a 5-step size scale; uppercase letter-spaced labels.
- Flat-by-default surfaces, hairline borders, gentle curvature (8px controls, 12px panels).
- Generous negative space: 4rem rhythm, 2rem gutters, centered 1200px container.
- Thin-line connected geometry with a discreet glow — never neon, never circuits.

## Colors

A restrained triad — ink, charcoal, white — with a single spectral accent (blue) reserved almost exclusively for interaction.

### Primary
- **Signal Blue** (`#2563eb`): the accent. Active links and badges, the filled primary button, footer link hovers, the hover outline of a card, the live status dot. Never a page background.
- **Signal Blue (deep)** (`#1d4ed8`): the hover/pressed state of the filled primary button.

### Neutral
- **Vantablack Ink** (`#0a0a0a`): page and section background. Near-black, softer than absolute for comfortable long reads.
- **Charcoal** (`#1a1a1a`): card surfaces and the navbar bar; the second layer of the composition.
- **Charcoal (hover)** (`#242424`): the lifted state of a surface on hover.
- **Pure White** (`#ffffff`): primary text, primary button text, the wordmark.
- **Mist** (`#a3a3a3`): secondary text — descriptions, nav links, footer links, helper text.
- **Haze** (`#525252`): muted/disabled text, e.g. the footer copyright line.
- **Hairline** (`#2a2a2a`): 1px borders and dividers — always subtle, never louder than the content.

### Status (reserved, unused on the landing today)
- **Success** (`#22c55e`), **Warning** (`#f59e0b`), **Danger** (`#ef4444`): functional states, tokenized for future needs. None are applied on the current page.

### Named Rules
**The Accent Rule.** Signal blue appears in action and sign of life — primary buttons, hovers, links, badges, status dots — at roughly ≤10% of any screen. Its rarity is the point; a screen where blue dominates has broken, not fixed, the system.

## Typography

**Display Font:** Poppins (fallback `sans-serif`)
**Body Font:** Poppins (fallback `sans-serif`)

**Character:** A single geometric sans — clean, modern, confident, without serif drama. Because only one family exists, hierarchy is carried entirely by weight (regular → semibold → bold) and a strict five-step size scale. The effect is technical without feeling cold.

### Hierarchy
- **Display** (700, `clamp(2.25rem, 5vw, 3.75rem)`, line-height 1.25): the hero claim — very few words, at most ~12ch. A promise, not a paragraph.
- **Headline** (700, `2.25rem`, 1.25): section titles and the closing call-to-action title.
- **Title** (600, `1.25rem`, 1.25): card titles, e.g. a service or a differential.
- **Body** (400, `1rem`; longer reads `1.125rem`, line-height 1.75): descriptions and feature copy; never huge blocks, wrap at ~46ch.
- **Label / Badge** (500, `0.875rem`, uppercase, `0.02em` letter-spacing): section eyebrows ("SERVIÇOS") and the hero badge, always uppercase and letter-spaced.

### Named Rules
**The Single Family Rule.** Poppins is the only typeface. Never introduce a second family for "contrast"; differentiation comes from weight and scale.
**The Eyebrow Rule.** Every section opens with the small uppercase label in signal blue. It sets the section apart without shouting a heading first.

## Layout

A centered `1200px` container with a consistent `2rem` horizontal padding at every breakpoint. Vertical rhythm is a `4rem` section lift; inner panel padding is `2rem`.

- **Navbar** (4rem high): a 3-column grid `1fr auto 1fr` (logo / centered menu / spacer) so the nav stays perfectly centered regardless of logo width.
- **Hero**: full viewport height minus navbar, centered stack; title `max-width: 12ch`, description `max-width: 46ch`, then a single primary action and the network graphic (up to 560px wide).
- **Services**: centered header, then a `repeat(3, 1fr)` card grid at `2rem` gap.
- **Differentials**: centered header, then a `repeat(2, 1fr)` card grid at `2rem` gap.
- **Footer**: 3-column grid (brand / navigation / contact) at `3rem` gap, hairline top border, centered ending strip.

Responsive behavior is mobile-first: grids collapse to a single column on small screens and type scales from the `clamp`. Breakpoints at `640 / 768 / 1024 / 1280px` govern grid column counts and composition.

## Elevation & Depth

The system is **flat and layered by tonal surfaces**, not shadows. The `--shadow-*` tokens exist in the token file but no component applies them; depth is conveyed by surface lightness and a hairline border. A card rests at Charcoal (`#1a1a1a`) and on hover lightens to Charcoal-hover (`#242424`) while its hairline warms to signal blue.

The single exception is the hero's **network graphic** — an SVG using a radial glow plus an extremely soft Gaussian blur (stdDeviation 14) around thin lines and nodes. It is an introspective, planar glow confined to the hero; everything else stays flat, which confirms the flat-by-default rule.

### Named Rules
**The Flat-by-Default Rule.** Surfaces rest flat and shadowless. Depth is a hover response only: a surface lightening plus a blue hairline. The shadow tokens are residue, not the rule.
**The Glow-Reserved Rule.** Glow and blur belong to the hero network graphic alone; anywhere else they are out of season.

## Shapes

A moderate, comfortable radius language — corners are never harsh-square and never over-rounded; edges are gently curved.

- **Buttons / controls**: `8px` (`0.5rem`, `--border-radius-md`) — a control corner, not a pill.
- **Cards / panels**: `12px` (`0.75rem`, `--border-radius-lg`) — comfortably curved containers.
- **Small chips**: `4px` (`0.25rem`) where used.
- **Status dot**: fully round (`50%`) — the only full-circle shape, reserved for the live-status indicator.

## Components

### Navigation

A `4rem` full-width bar in Charcoal (`#1a1a1a`), fixed at the top (z-30), with a `1fr auto 1fr` grid that keeps the menu centered. Links are Mist, medium 500 at `0.875rem`, warming to Pure White on hover; text transitions run at `--transition-fast` (150ms). The current CSS renders the bar always solid; the scroll-transparent-to-solid blur behavior described in the docs is not yet implemented.

### Buttons

- **Shape:** `8px` radius, semibold `0.875rem`, padding `8px 24px`, `150ms ease`.
- **Primary:** Pure White on Signal Blue (`#2563eb`); hover shifts to Signal Blue deep (`#1d4ed8`).
- **Secondary (ghost):** Pure White on transparent with a `1px` Hairline border; hover warms the border to Pure White.
- **Focus:** maintain a visible `:focus-visible` outline (a11y floor).

### Cards / Containers

- **Corner style:** `12px`.
- **Background:** Charcoal (`#1a1a1a`); hover → Charcoal-hover (`#242424`).
- **Border:** `1px` Hairline; hover border → Signal Blue.
- **Internal padding:** `2rem`.
- **Shadow strategy:** none — flat; the hairline plus lift is the whole depth story.
- Used identically by the services grid and the differentials grid.

### Eyebrow (Badge)

Every section carries the same label: uppercase, `0.875rem`, medium weight, `0.02em` letter-spacing, in Signal Blue, sitting `1rem` above its title. This is how a visitor scans the page hierarchy at a glance.

### Icons & Status

The live-status indicator is an `8px` full-circle dot in Signal Blue beside a Mist "active" caption — the only fully saturated shape that communicates life. Icon strokes elsewhere are thin, simple, geometric, aligned to the brand's fine-line language.

### Network Graphic (hero signature)

An inline SVG (`graphic-network`) in a `640x480` viewBox: thin curved connection paths in signal blue at varied opacity, a central core node with a thin ring, connected satellite nodes, and a layered radial halo plus `feGaussianBlur` (stdDeviation 14). The design reads as connected environments, not circuits or sci-fi. It is decorative and is exposed accessibly via `role="img"` with a title and description; it is intended for the hero slot the page currently fills with a placeholder box.

## Do's and Don'ts

### Do:
- **Do** keep the accent on the act: filled primary buttons, hovers, links, eyebrows, the status dot — never a section background.
- **Do** let panels sit flat (Charcoal) behind a hairline border and only lighten, never shadow, on hover.
- **Do** use Poppins only and let weight plus the size scale carry hierarchy.
- **Do** breathe: 4rem section rhythm, 2rem gutters, 2rem card padding, ~12ch hero title, ~46ch body.
- **Do** give every interactive element a visible `:focus-visible` outline.

### Don't:
- **Don't** apply a drop shadow to any resting surface — flat is the contract; the `--shadow-*` tokens stay unused.
- **Don't** use signal blue as a dominant page background; it is an accent, never a canvas fill.
- **Don't** add neon, circuit-board, sci-fi, hologram, or floating-dashboard decoration; the glow language belongs to the hero alone.
- **Don't** introduce a serif or a second font — weight and scale from the one family are the hierarchy.
- **Don't** write huge pixel-heavy paragraphs; cap body copy at ~46ch with generous line-height.
- **Don't** invent real quotes, proof numbers, contact details, or case studies the client has not provided (see PRODUCT.md — Evidence on Hand).
