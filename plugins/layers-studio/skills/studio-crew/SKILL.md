---
name: "studio-crew"
description: "Run a virtual product studio (producer, PM, designer, architect, engineer, QA critic) to turn an idea or concept brief into an organized spec, plan, and a working build: an app, artifact, tool, game or site. Use for 'build this', 'plan this app', 'make it real'."
---

# Studio Crew

A small studio, not a 49-agent bureaucracy. Each role has one job and hands a written artifact to the next (the gstack pattern: Think → Plan → Build → Review → Ship). The Producer (you) runs the phases and keeps the user in the loop at each gate.

## Modes
- **Sprint** (default for small things): all phases in one sitting, gates are one-line confirmations.
- **Full**: for real products. Pause at each gate for the user's call.
Ask which if unclear; default to Sprint for artifacts/tools, Full for apps with users and data.

## Phase 1: PM (Spec)
Input: the user's idea or an idea-forge concept brief. If neither exists, run a 3-question mini office-hours (who, aha moment, narrowest daily version).
Write a one-page spec: goal · user stories (max 7) · MVP in/out list · success metric · non-goals.
The PM's main job is cutting scope: anything not needed for the aha moment moves to 'Later'.
**Gate:** user approves scope.

## Phase 2: Designer (Experience)
User flow (numbered screens or states) · the key screen described in detail · visual direction in one paragraph (palette mood, type feel, one signature detail specific to the subject) · empty, error and first-run states.
If a Design artifact type is available and the product has UI, produce the key screens there. Otherwise sketch the flow inline.
**Gate:** user reacts to the key screen.

## Phase 3: Architect (How)
Choose the simplest stack that works, in this order of preference:
1. A single self-contained HTML artifact (tools, calculators, games, explainers, lesson players).
2. HTML artifact + a backend the user already has connected (e.g. Supabase) for multi-user data.
3. A real repo (Vite/React, Tauri via Pake/PakePlus for desktop/mobile wrappers, Godot for games) only when 1–2 can't do it.
Write: stack + why · data model (tables/fields) · key risks · test plan (5–10 checks QA will run).
**Gate:** none in Sprint mode; in Full mode confirm anything that costs money or touches real user data.

## Phase 4: Engineer (Build)
Build in stages: skeleton → core loop/aha moment → polish. Keep code in files, not pasted in chat. Use the artifact tools to publish pages. For game ideas: core mechanic first, juice later.
Keep a running checklist in the task list.

## Phase 5: QA Critic (Review)
Adversarial review against the spec and test plan. If subagents are available, run the critic as a fresh agent that has not seen the build process, so the work isn't grading itself. Check: every user story works · first-run experience · mobile width · dark mode · error states · copy reads like a human wrote it · accessibility basics.
Output a ranked bug list; the Engineer fixes everything critical before ship.

## Phase 6: Ship + Retro
Deliver the artifact/link with a one-line summary. Then a 3-line retro: what worked, what to build next (from the Later list), and the single riskiest thing still untested. Offer /launch-lab if it has users to reach.

## Specialist add-ons (call in when relevant)
- **Game designer**: core loop, progression curve, juice list, playtest questions.
- **Data/health reviewer**: flags medical-advice risk, privacy (patient/student data), consent.
- **Localization**: Kurdish (Sorani), Arabic RTL, German.

## Rules
- Written handoffs between phases, short and scannable.
- Never skip the critic. Never ship with a known critical bug without saying so.
- Scope creep goes to the Later list, not the build.