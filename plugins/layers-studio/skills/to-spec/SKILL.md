---
name: "to-spec"
description: "Turn the current conversation into a written spec (problem, solution, user stories, decisions, scope) as a doc. Use for 'to spec', 'write the spec/PRD', or after a grilling session."
---

*Adapted from Matt Pocock's `to-spec` skill (mattpocock/skills, MIT), for chat instead of a code repo.*

This skill takes what has already been discussed in the conversation and produces a spec. Do NOT interview the user; just synthesize what you already know. If a critical decision was never discussed, list it under Open Questions rather than inventing an answer.

## Process

1. Reread the conversation (and any attached files) and pull out the problem, the decisions made, and the vocabulary the user uses. Use the user's own terms throughout.
2. Sketch how you'd know the thing works: the few observable outcomes that prove success. Check with the user that these match their expectations.
3. Write the spec with the template below as a doc (the user's preferred document format), not a long chat message.

<spec-template>

## Problem Statement

The problem the user is facing, from the user's perspective.

## Solution

The solution, from the user's perspective.

## User Stories

A LONG, numbered list of user stories, each in the format:

1. As an <actor>, I want a <feature>, so that <benefit>

This list should be extensive and cover all aspects of the feature or plan.

## Decisions

The decisions that were made: structure, components or modules, data, interactions, tools, pricing, sequencing — whatever applies to this kind of project. No file paths or code snippets; they go stale.

## Success Criteria

How we'll know it works: observable outcomes, not implementation details.

## Out of Scope

What this spec deliberately does not cover.

## Open Questions

Anything still undecided.

</spec-template>