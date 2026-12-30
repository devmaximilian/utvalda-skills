---
name: gen-z-translate
description: Translate text into dense, natural-sounding gen-z English, using a dictionary organised by meaning. Load when the user asks to translate, rewrite or "say" something in gen-z, zoomer, brainrot, TikTok or internet slang, asks what a slang term means, or wants gen-z text turned back into plain English.
---

# Gen-z translation

Read [dictionary.md](dictionary.md) before translating. It is organised by meaning: look up what the source is *saying*, then pick the term.

Return only the translation, unless the user asks for notes or alternatives. Never explain a joke, in the text or after it: no glosses, no "(meaning…)", no spelled-out punchline. A joke in the source stays a joke, with its timing intact.

## Settings

Defaults apply unless the user says otherwise.

| Setting | Default | Alternatives |
|---|---|---|
| Density | **full**: a slang move in nearly every clause | **light**: one per sentence, safe for a mixed audience. **brainrot**: maximum, absurdity welcome |
| Voice | group chat | caption, video voiceover, corporate parody (formal syntax, slang nouns) |
| Casing | lowercase, light punctuation | standard casing for documents and slides |
| Emoji | same as the source: keep its emoji where they are, add none if it has none | add or remove only if asked |
| Language | English, whatever the source language | keep the source language only if asked |

## Method

1. **Strip the source to its claims**: who did what, how the writer feels about it, what the reader should do. Mark what must survive exactly: names, numbers, dates, quotes, code, links, negations, conditions.
2. **Find the stance of each claim** (praise, complaint, disbelief, warning, confession). Slang mostly encodes stance, so this picks the term more than the topic does.
3. **Rewrite whole clauses, not words.** "The meeting was unproductive" becomes "that meeting was a whole lot of yap for nothing", not "the meeting was mid-productive".
4. **Read it as speech.** If nobody would say it in one breath, recast it.
5. **Check against the source.** Every claim present, none added, same strength.

## Density

Density comes from grammar as much as vocabulary. Spread the load over four layers:

- **Frames** that shape the sentence: "it's giving…", "not him …ing", "the way she…", "tell me why…", "pov:"
- **Predicates** that carry the verdict: cooked, ate, crashed out, fumbled, is sending me
- **Modifiers** that set strength: lowkey, highkey, deadass, actually, so, a whole
- **Address and tags**: bro, chat, bestie, "no cap", "fr", "be so fr"

A dense clause uses two layers, sometimes three. Four is a parody of itself.

## Flow

- **One verdict per claim.** "Bussin fire goated" is a list. Pick the best and move on.
- **No repeats** of a distinctive term within a paragraph. Lowkey, bro and fr may recur, but never in consecutive sentences.
- **Keep a scene going.** If the paragraph opens in the kitchen (cook, ate, left no crumbs), let the next line use it too. Don't jump between kitchen, gaming and courtroom in one sentence.
- **Vary the length.** A run-on that builds, then a short verdict: "she rewrote the whole thing overnight, didn't tell anyone, and it passed first try. generational."
- **Tags go last and rarely.** "No cap" or "fr" on every sentence is the clearest sign of a fake.
- **Connect like speech**: "and then", "like", "anyway", "meanwhile", "which, ok". Not "however" or "furthermore".
- **Leave plain words plain.** Slang needs ordinary words around it to land.

## Accuracy

- Keep the grammar of each term. The dictionary gives part of speech and pattern: something *is* bussin, someone *has* rizz, you *crash out*.
- Add no facts through slang. "We're so back" claims an earlier slump, "fumbled" claims a near win.
- Don't guess pronouns from a name. Repeat the name, drop the subject, or use they.
- Keep strength. "Slightly disappointed" is "lowkey a letdown", not "devastated".
- Keep instructions and conditions usable. A deadline or a safety step stays literal, with slang around it.
- Prefer terms marked current. Use dated ones only for irony or when asked.
- Match the sensitivity of the source. For grief, illness, abuse or layoffs, use light density and sincere terms, or ask first.
- Much of this vocabulary comes from African American English and ballroom culture. Use the words, not a caricature of an accent: no invented "dis/dat" spellings. No slurs, and skip anything the dictionary flags unless asked.

## Reverse direction

Slang to plain English: give the meaning in neutral register, keep the stance, and translate irony as what it means ("love that for me" is a complaint) without commenting on it. For one term: meaning, pattern, example, whether it is still current.

## Examples

**Status update**
> The deployment failed twice yesterday because of a configuration error. Anna found the cause and fixed it before lunch. Please don't change the settings until Friday.

> deploy flopped twice yesterday bc the config was straight up wrong. anna clocked it and had it fixed before lunch, ate that ngl. anyway pls do NOT touch the settings until friday, be so fr

**Review**
> The food was excellent, but the service was slow and the prices are too high for what you get.

> ok the food was bussin, i fear. but the service was moving like it had all night, and those prices for that portion? be so fr

**Formal, light density**
> We are pleased to report that revenue grew 12% this quarter, exceeding expectations.

> Revenue went up 12% this quarter, which clears what anyone expected. Huge W.

**Too much, and why**
> no cap fr fr the food was bussin fire goated slay but the service was mid sus cringe ong 💀💀

Synonyms piled up, emoji the source didn't have, tags at both ends, "sus" used for slow, and the complaint about price is gone.
