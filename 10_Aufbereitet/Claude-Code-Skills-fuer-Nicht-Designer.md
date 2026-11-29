---
titel: "Claude Code Skills für Nicht-Designer (Taste, Emil Kowalski Motion, Impeccable)"
typ: wissen
thema: [claude-code, skills, design]
quelle: "Video 'Top 3 Claude Code Skills for Non-Designers' von @InsiderForce (Screenshots vom 2026-11-29)"
erstellt: 2026-11-29
status: roh
entscheidung: offen
tags: [skills, frontend, design]
---
## Kernaussage
Das Video nennt drei Skills für Nicht-Designer: Taste Skill, Emil Kowalskis Motion Skill und Impeccable. Am 2026-11-29 waren sie nicht installiert; am selben Tag habe ich sie nach `.claude/skills` im Vault-Repo installiert (siehe Details).

## Details
- 1. **Taste Skill** – laut Screenshot "The Anti-Slop Frontend Framework for AI Agents".
- 2. **Emil Kowalskis Motion Skill** – Emil Kowalski (@emilkowalski, Linear, animations.dev). Suchbegriff im Video: "emil kowalski motion skill".
- 3. **Impeccable** – im Video nur der Name gezeigt.
- Check Skills: `~/.claude/skills` enthält nur `session-start-hook`; synchronisierte claude.ai-Skills: docs, computer-use, chrome-browser, built-in-browser, import-memory, skill-creator, xlsx, pptx, pdf, docx. Kein Treffer für taste/motion/impeccable.
- Im Vault gab es dazu vorher keine Notizen.
- **Quellen/Installation (recherchiert 2026-11-29):**
  - Taste Skill: github.com/Leonxlnx/taste-skill (MIT). Skillname `design-taste-frontend`, Version 2.5.1. Original-Install: `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"`.
  - Emil Kowalski Motion: github.com/emilkowalski/skills. Enthält u.a. `animate`, `improve-animations`, `review-animations`, `emil-design-eng`, `animation-performance`, `gestures`. Alle 20 Skills des Repos installiert.
  - Impeccable: github.com/pbakaus/impeccable (Apache 2.0, Paul Bakaus), v4.12.0. Befehl `/impeccable` (u.a. shape, audit, polish, animate).
- **Installiert:** per `git clone` und Kopie nach `.claude/skills/` (Projektebene, ~43 MB, davon 38 MB Assets von Taste Skill). Nicht per `npx skills add`, daher kein automatisches Update.
- Beim Impeccable-Skript `scripts/impeccable` wurde der Code nicht geprüft. Nur per grep nach curl/wget/eval gesucht (Treffer vorhanden, nicht im Detail angesehen).
- ❓ unklar: Ob die Skills im nächsten Session-Start automatisch geladen werden (noch nicht getestet).

## Wann brauche ich das?
- Wenn ich Frontends/Landingpages mit Claude Code baue und das Design weniger "KI-generisch" aussehen soll.

## Verknüpft mit
- [[Second-Brain-Guide]]

## Aktivieren (Stand 2026-11-29)
- Skills in `.claude/skills/` werden beim **Start einer Session** geladen. Beobachtet am 2026-11-29: Sie tauchten schon in der laufenden Session in der Skill-Liste auf, ein Neustart war nicht nötig. Voraussetzung: Session läuft im Repo (Projektebene).
- Aufruf: per Slash-Befehl (`/animate`, `/improve-animations`, `/review-animations`, `/emil-design-eng`, `/impeccable`) oder automatisch, wenn die Aufgabe zur Skill-Beschreibung passt (z. B. "animiere diese Karte").
- ❓ unklar: Ob die Skills nach einem Container-Neustart aus dem Repo wieder geladen werden (nicht getestet).
