# EcoTrack Pulse Design System (Handoff)

## Design Identity
- **Name**: Luminous Ecological Tracking
- **Style**: Optimistic, Lightweight, Clean
- **Palette**: Mint Green (#10b981), Soft Warm Sand (#f9f9ff), Dark Slate (#1e293b)
- **Typography**: Nunito Sans (Friendly, Rounded)
- **Radius**: 16px (Soft Rounded)

## Core Templates & Screen Inventory
1. **Hero Landing Page** ({{DATA:SCREEN:SCREEN_77}})
   - Key IDs: `scroll-hero-graphic`, `scroll-hero-text`
   - Interaction: Scroll-based shrink & migrate.
2. **Onboarding Questionnaire** ({{DATA:SCREEN:SCREEN_70}})
   - Key IDs: `commute-option-walk`, `commute-option-transit`, `commute-option-drive`, `onboarding-next-btn`
3. **Main Dashboard** ({{DATA:SCREEN:SCREEN_94}})
   - Key IDs: `carbon-metric-total`
4. **AI Micro-Actions Feed** ({{DATA:SCREEN:SCREEN_95}})
   - Key IDs: `accept-goal-btn`

## Technical Notes
- Tailwind CSS used throughout for rapid prototyping and easy binding.
- All interactive elements tagged with semantic IDs for database integration.
- Responsive Desktop-first layout.