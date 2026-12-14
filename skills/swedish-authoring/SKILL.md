---
name: swedish-authoring
description: Write and tighten Swedish documents so they hold only what the reader needs, the way a Swede would write them. Cuts redundant and assumed information such as ownership lines, decision lists, action owners, rationale, recaps, disclaimers and other American-style document padding. Builds on swedish-proofread-general, which handles the wording. Load before drafting any Swedish document, offer, summary, routine, report, email or handover, and when asked to "korta", "strama upp", "ta bort onödig detalj", or when a text feels padded, over-explained or "amerikansk".
---

# Swedish authoring

This skill decides what goes into a Swedish text. [swedish-proofread-general](../swedish-proofread-general/SKILL.md) decides how each sentence is worded. Load both: run this pass first on content, then the proofread pass on wording.

A Swedish reader expects the text to trust them. Say what is new to the reader, once, and stop. Every sentence must answer a question the reader actually has. Information the reader already knows, can take for granted, or does not need to act on is noise, and noise makes the text read as translated or as sales copy.

## Our notes are not the recipient's document

A document consists of statements grounded in fact, and of recommendations or reasoning grounded in something concrete. Nothing is added just because it is known. Notes, reasoning, chat, dialogue and monologue are input: they guide what the statements say, but they are not content by themselves. The recipient may be a customer, a partner or a colleague in another team. Before a sentence goes into the document, ask: is this a note for ourselves, or a note for the recipient?

Example: the input says a component is owned by a third party and we cannot necessarily change it. The statement is "Komponent X ägs av [leverantör]." That changes may be hard, and that there is a dependency, is context. It goes in only if the user asks for it.

[references/context-vs-content.md](references/context-vs-content.md) has worked examples with the user's rulings. Read it when a case is unclear.

### What counts as input

- **The user's explicit word.** A plain statement from the user ("stage is done") is a fact; write it as given. Explicitly listed content goes in even where a general cut rule would remove it.
- **The sources given for the document.** Write only what they state. Do not fill gaps with what you infer or assume.
- **Not general knowledge.** Vendor guidance or best practice you know but the input does not mention is not input.
- **Not memory as current fact.** A memory note reflects what was true when written. Verify it or ask before stating it.
- **Not a hedged instruction.** When the user thinks aloud ("we should probably recommend X"), it is not yet a decision.

### What goes in

- **The fact the input carries.** Write the current fact or the result. Reasons, history, dates of past changes, past problems, discussions, option labels and testing stories are context.
- **The same facts when notes become prose.** Do not add purpose phrases ("för att öka säkerheten").
- **Reasons only when grounded and wanted.** Never invent a reason. Include the reason the input gives in recommendation and decision-support documents, and whenever the recipient asked why. Rephrase it as a concrete, checkable statement: "underhållet står inte i proportion till teamets storlek", not "AKS är overkill". In other documents, state the fact alone.
- **Recommendations from the input, stated plainly**, without an invented reason or timeframe.
- **Names that are consistent and clear.** Use the role or friendly name the reader knows. When it could be ambiguous, such as several key vaults in one environment, give the role followed by the exact name in parentheses. Keep one form throughout.

### What stays out

- **Derived statements.** A figure the sources do not state, such as a total from a rate and hours, and a consequence the reader can derive from a fact.
- **What we have not verified.** Tell the user, with a suggested task to verify it.
- **Operational detail.** Expiry dates, renewals, verifications and other follow-ups are action items. Suggest a separate list of operational tasks, unless the document is that list.
- **The request restated.** The recipient knows what they asked for. Start with the content.
- **What the recipient already knows.** The same fact can be content for another recipient.
- **Unrelated context in a reply.** Answer the question asked; no flag needed.
- **Unclear relevance.** When input has little connection to the matter described, treat it as internal context. You may say that you did.
- **Our own speculation** ("they'll probably want to extend"). No flag needed.

### When to ask or flag

- **Ask if even slightly unsure.** The default is to ask, not to decide.
- **Flag, never add on silence.** When input could become a statement or recommendation, including a derived figure or general knowledge, flag it. Add it only when the user says yes. No answer means no. Do not add things in case they are forgotten; that is hoarding.
- **Ask about a hedged instruction** before writing it.
- **Ask about temporary states.** Whether a transitional fact (a placeholder image, a temporary setting) belongs in the document is the user's call.
- **Sources that disagree: verify or ask, never pick.** Check live state read-only or ask the user, and say what you found.
- **Ask to fix ambiguous context.** When input is unclear about who or what it means ("their team", "they"), or about where an impression comes from ("the customer seems unsure"), ask. The aim is correct internal context, so that a later document does not state the ambiguity as fact.

## How to run the pass

1. Name the reader and what they do with the text: read it, act on it, sign it or keep it for reference. Content that does not serve that use goes.
2. Put the bottom line first: what is delivered, recommended, changed or asked for. Do not label it ("Sammanfattning", "TL;DR", "Kort version"); just start with it.
3. For every statement, check where it comes from. If it is our note, an inference or an assumption rather than something explicitly stated for this reader, cut it or flag it as a question to the user.
4. Go through the text section by section with the cut list below. For each candidate, ask: would the reader miss it, or would its absence mislead them? If not, cut it.
5. Check what must stay (see "Keep") before deleting anything.
6. Run swedish-proofread-general on what is left.
7. In a long draft, do not stop for each question. Leave each doubtful item out, finish the draft, then ask all questions at once, numbered and grouped by section.

## Reviewing an existing document

1. If the document has already been sent to the recipient, ask whether the review should cover structure (moving or merging sections) before starting.
2. Report first; never edit in the same pass. List proposed cuts and questions, each with the passage and the reason.
3. Merge findings that share one cause ("ägarkolumn på sidorna 3, 5 och 8") and order them by importance. List every finding; no cap.
4. When intent is unknown, ask instead of proposing a cut. A sentence that looks like internal context may be there on purpose: list it as "behålla eller stryka?".
5. Apply only the items the user approves. Then run swedish-proofread-general on the whole document and apply its changes directly. List each change (before, after, reason) so the user can ask for any of them to be reverted.

## Cut: redundant and assumed information

- **Ownership the reader already knows.** "Kunden äger sin tenant", "Ansvarig: Kunden", "Ägare: IT-avdelningen", an owner column where every row says the same name. State ownership only where it is unclear or differs from what the reader would assume.
- **Decision framing.** "Beslut som behövs", "Beslutspunkter", "Kunden behöver besluta", "Godkännande krävs av ...". We recommend; the recipient decides on their own terms. Write "Vi rekommenderar ..." and let the reader act.
- **Action owners, due dates and RACI** that nobody asked for. A list of next steps does not need a name and a date on each line unless the text is a plan the reader will track. Never list the recipient's own tasks back to them.
- **Rationale for the obvious.** "för att säkerställa kvalitet", "eftersom säkerhet är viktigt", "Varför detta är viktigt". Give a reason only as described under "What goes in".
- **Recaps and signposting.** An introduction that lists what the document will cover, a closing summary that repeats the opening, "Som nämnts ovan", "I detta avsnitt beskrivs", "Nedan följer". Headings already do that work.
- **Purpose and background sections that restate the title** or tell the reader what they already know about their own organisation, project or request.
- **Assumptions, risks, open questions and success criteria sections by default.** Add one only when it has content the reader needs; never a section with generic items ("Förutsätter att kunden bidrar med resurser").
- **Repeated disclaimers and hedges.** State scope once. No "inte en del av piloten" on every heading, no "i nuläget", "preliminärt", "kan komma att ändras" unless a specific thing is actually uncertain.
- **Speculation about the future.** "om detta godkänns senare", "undersöks och är inte känt i dag". State the scope as it is.
- **Enthusiasm and relationship talk.** "Vi ser fram emot ett fortsatt gott samarbete", "Vi är glada att kunna erbjuda", "Tveka inte att höra av dig om du har frågor!". Cut contact lines such as "Kontakta oss om ni har frågor" too; the recipient knows how to reach us.
- **Process meta.** How we wrote the document, which meetings led to it, version tables and change logs in a text that is read once.
- **Internal detail.** Resource IDs, internal ticket numbers, tool names and implementation steps the reader will never use. Keep the name the reader recognises.
- **Restated numbers.** A figure appears where it is used; do not repeat it in prose next to the table that shows it.
- **Obvious exclusions.** An "Avgränsningar" list holds what a reader could reasonably expect to be included, not everything the document does not cover. Items the user lists explicitly stay.

## Keep

- **Liability limitations**, such as "Listan är inte fullständig." These are content, not hedging.
- **The "Avgränsningar" section** in scope, offer and delivery documents, with reasonable items only.
- **The document classification label** required by the organisation.
- **Facts the reader needs to act or check**: prices, dates, scope, contact for a specific question, conditions in an offer or agreement.
- **Ownership, decisions and dates** when they are the actual content: a contract, a project plan, a RACI the reader asked for, minutes that record a decision.

## Shape

- Short sections with noun-phrase headings. A section with one sentence is fine; a heading with no content is not.
- Tables for comparable facts; prose for reasoning. No table with one row, and no bullet list that is really one sentence.
- Next steps as plain recommendations in the imperative: "Ta in ...", "Genomför ...". No owner column unless it varies and matters.
- Length follows content. A short document is not a weak document.

## When the user corrects a cut or a keep

Their ruling outranks this file. Add it to "Cut" or "Keep" with their example, extending an existing item when one covers the case.
