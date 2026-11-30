# Issue tracker: Local Markdown

Issues and specs live as Markdown files under `ai-works/.scratch/`.
All paths below are relative to the repo root.

## Conventions

- One feature per directory: `ai-works/.scratch/<feature-slug>/`.
- The spec is `ai-works/.scratch/<feature-slug>/spec.md`.
- Implementation issues are separate files at
  `ai-works/.scratch/<feature-slug>/issues/<NN>-<slug>.md`, numbered from `01`.
- Record triage state in a `Status:` line near the top of each issue.
  Use the role strings in `triage-labels.md`.
- Append comments and conversation history under `## Comments`.

## Publishing and fetching tickets

When a skill says “publish to the issue tracker”, create the appropriate
spec or issue file using the paths above.

When a skill says “fetch the relevant ticket”, read the referenced file.
If only an issue number is given, resolve it within the relevant feature
directory.

## Status files for efforts with ticket dependencies

Every effort with at least one blocking dependency between its tickets needs
`ai-works/.scratch/<effort>/status.md`. This includes implementation efforts
and Wayfinder maps.

Create the file when you record the first dependency. If you work on an
existing effort with dependencies and no status file, create it from the
existing tickets. Link it from the effort's index, `spec.md` for an
implementation effort or `map.md` for Wayfinder.

Update the status file in the same session whenever you add a ticket or change
its state, title, type, or blockers. This includes releasing a claim or ruling
a ticket out of scope. Before you finish, check that every ticket appears once
and that the tables and graph match the current ticket files. Keep the file
when all tickets are closed.

Use these sections in order.

1. Start with one paragraph defining **takeable** (open, all blockers resolved,
   unclaimed), **waiting** (open, an open blocker remains), and **claimed**
   (someone is working on it). A questionnaire ticket stays claimed while
   answers come in.
2. Under `## Open`, use the columns `# | Ticket | Type | State | Waits on | Unblocks`.
   List open tickets in number order. Link each ticket by title and use `–`
   for empty cells. **Waits on** lists direct blockers that are still open.
   **Unblocks** lists open tickets that directly depend on this ticket. Use
   the ticket's recorded type when present, or a plain description such as
   `task` or `handoff` when it has no type field.
3. Below the open table, briefly explain any practical obstacle that keeps a
   takeable ticket from being worked, such as a missing checkout or a pause
   requested by the maintainer.
4. Under `### Dependency graph`, use a Mermaid `flowchart LR` with one node
   per open ticket. Label nodes `NN Title` and add a short italic note on a
   `<br/>` line for any obstacle described below the table. Draw arrows from
   blocker to blocked ticket. Use three `classDef` styles with `color:#000`
   for readable labels. Use green for takeable, yellow for claimed, and grey
   for waiting. After the graph, add a one-line legend and name the longest
   open chain and any ticket where branches converge, if present.
5. Under `## Resolved`, use the columns `# | Ticket | Type`. List every closed
   ticket in number order and link it by title. Include tickets closed as out
   of scope and record the reason in the effort's index.

## Wayfinding operations

For `/wayfinder`, use `ai-works/.scratch/<effort>/map.md` for the map and
`ai-works/.scratch/<effort>/issues/NN-<slug>.md` for its child tickets.

- The map contains Notes, Decisions-so-far and Fog.
- Each child records its question and a `Type:` line:
  `research`, `prototype`, `grilling` or `task`.
- Wayfinder uses `Status: claimed` and `Status: resolved` for execution
  progress. These are separate from the triage roles.
- Record dependencies as `Blocked by: NN, NN` near the top.
  A ticket is unblocked when every listed ticket is resolved.
- To find the frontier, scan for unresolved, unclaimed, unblocked tickets.
  Choose the first by number.
- To claim a ticket, save `Status: claimed` before starting work.
- To resolve it, append the answer under `## Answer`, set
  `Status: resolved`, and add a short finding with a relative link
  to the map’s Decisions-so-far section.

## Grilling operations

Used by `/grill-with-docs`, `/grill-me`, or `grilling`.

- Questions should use simple english, and make use of concrete example whenever it is suitable for a better comprehension.
    - Contrary to what the simple english skill says, do keep using your question iconography and presentation/structure.
- Grilling sessions that span several rounds of question should keep numbering their question upwards, instead of resetting to "Q1" for every round.

## Brain capture

Before finishing tracker, Wayfinder or grilling work, use the brain skill for
new project decisions and relevant ticket discussions, chats or work logs.
Use the current brain unless the maintainer explicitly names more than one.
The maintainer authorises saving this project material to the current brain
without asking again. Tag captures and related wiki pages with `zensical-tarn`.

Identify relevant conversations from their prompts and referenced files, even
when the working directory belongs to another project. Keep the thread ID or
source link, available timestamps and the relevant ticket, spec or map path.
For an agreed decision, capture the reason and cite the exchange in the wiki.

For grilling, capture every question and reply verbatim, in order, with speakers
and question numbers. Include follow-ups, displayed choices, submitted form
answers and corrections. Check the wording against the original. Mark unanswered
questions as open and missing turns as gaps. Attribute any surviving summary.
