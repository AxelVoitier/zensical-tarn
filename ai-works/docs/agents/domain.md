# Domain docs

This repo uses a single-context layout. Paths are relative to the repo root:

- `ai-works/docs/GLOSSARY.md` defines domain terms.
- `ai-works/docs/adr/` holds architecture decision records (ADRs).

## Before exploring

Read `ai-works/docs/GLOSSARY.md` and any ADRs relevant to the area being explored.

If these files do not exist, proceed silently. Create them through
domain-modeling when terms or decisions are resolved, rather than
creating placeholders during setup.

## Use the glossary’s vocabulary

Use the glossary’s terms in issue titles, proposals, hypotheses and
test names. Respect any distinctions and discouraged synonyms it records.

If a concept is missing, reconsider whether the project uses that concept.
Record a real vocabulary gap for domain-modeling.

## Surface decision conflicts

If a proposal contradicts an existing ADR, identify the ADR and explain
why the decision may need to be reopened.
