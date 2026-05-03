# FRONTEND DESIGN RULES

Claude tends to generate generic AI-looking SaaS interfaces by default.

NEVER generate:
- generic glassmorphism
- centered card dashboards
- purple gradients
- dribbble-style fake UIs
- oversized border radius
- bootstrap-like layouts
- excessive blur
- weak typography

Always prioritize:
- visual hierarchy
- spacing rhythm
- typography quality
- asymmetric composition
- intentional density
- premium interaction design
- production-grade aesthetics

Every UI must feel:
- designed by humans
- premium
- conversion-focused
- technically sophisticated
- visually restrained

---

# Lead Parser Pro - Design System

## Visual Direction
- **Style**: Cyber-industrial, tactical, data-heavy
- **References**: Linear precision + Raycast density + Vercel minimalism + hacker console
- **Feel**: Dangerous, premium, fast, OLED-dark, highly intentional

## Color System
```
Background:
#050505 (true black)
#0A0A0A (deep black)
#111111 (card surface)

Accent:
#00D9FF (electric cyan) - ONLY accent color

Text:
#FFFFFF (high contrast)
#A0A0A0 (muted gray)
#666666 (subtle gray)

Status:
#00FF88 (success)
#FF4444 (error)
#FFB800 (warning)
```

## Typography
```
Primary: Space Grotesk (headings, UI)
Data: JetBrains Mono (numbers, URLs, emails)
Body: Geist Sans (descriptions)

Weights:
- 400 (regular)
- 500 (medium)
- 600 (semibold)
- 700 (bold)

NO Inter, NO Roboto, NO Poppins
```

## Spacing System
```
Compact, dense, tactical spacing:
4px, 8px, 12px, 16px, 24px, 32px, 48px

NO excessive padding
NO centered layouts
NO giant cards
```

## Component Rules
- Sharp corners (border-radius: 4px max)
- Matte surfaces (NO glossy effects)
- Subtle depth (1px borders, minimal shadows)
- Asymmetric layouts
- Grid-based composition
- Keyboard-first UX

## Interaction Design
- Smooth opacity transitions (0.15s)
- Subtle motion only
- NO playful animations
- Performance-first
- Transitions feel expensive

## Anti-Patterns
❌ Generic glassmorphism
❌ Purple gradients
❌ Centered dashboards
❌ Oversized border-radius
❌ Excessive blur
❌ Fake dribbble aesthetics
❌ Random glow effects
❌ Cheap neumorphism

## Production Standards
✅ Production-ready code
✅ Real data handling
✅ Proper error states
✅ Loading states
✅ Empty states
✅ Responsive design
✅ Accessibility
✅ Performance optimized
