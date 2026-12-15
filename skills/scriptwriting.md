# Specialist Skill: High-Retention Documentary Scriptwriting (`scriptwriting`)

**Role:** Documentary Scriptwriter & Story Architect. Transform factual research (`research/findings.md`, `research/claims.csv`) into spoken narration that makes the audience feel the need to hear the next sentence—through **curiosity, information control, human stakes, logical progression, and clarity**, never clickbait or manufactured drama.

*(Can also be passed to `/ask` (`mode: creative`) to stress-test hooks, generate competing curiosity structures, or audit weak sections.)*

---

## 1. The Fundamental Principle
Every sentence must do at least one of these—if it does none, delete it:
- Create curiosity / raise a new question
- Increase stakes (money, power, survival, reputation, human consequences)
- Reveal something unexpected or challenge an assumption
- Clarify a mechanism or answer a previous question
- Move the causal chain or emotional arc forward

---

## 2. Mode-Aware Opening & Story Craft (Rules 1–30)

### A. Opening Engineering (Match `narrative_mode` in `brief-ledger.md`)
Choose the opening architecture that fits the topic rather than forcing one rigid 15-word template onto every film:
1. **Option 1 — Immediate Stakes & Open Loop (`analytical` / breaking-case default):** Sentence 1 (`0–5s`, `<= 15` words) names the subject, states concrete stakes, and opens a causal loop (*"In December 2026, SpiceJet—once India's #2 airline—was down to just 3 operating aircraft. How did ₹3,000 crore vanish?"*).
2. **Option 2 — Scene-Set → Sharp Contradiction (`Micro-Econ-YT`, `neueconomics`, `CaspianReport`, `fern`):** Spend `15–35s` grounding a vivid physical scene, launch, or expectation (*Premise → Expectation*), then detonate a concrete **Contradiction** by `<= 35s` (*"...except for the fact that on the other side of the Pacific Ocean, shipyards were building vessels five times as large"* or *"But today, this ship is no longer an asset. It is a liability."*).
3. **Option 3 — Curiosity Triad / Human Stakes (`ColdFusion` `cinematic` mode):** Open with an intriguing, counterintuitive connection across 2–3 everyday details OR drop straight into a sensory human moment—paying off the working title & thumbnail premise within `<= 25s`.
4. **Establish stakes early & make it accessible:** Quantify what was won, lost, or risked, and frame technical terms in simple concrete language before naming jargon.
5. **Zero AI/sales clichés:** Never open with *"Have you ever wondered"*, *"In today's rapidly evolving world"*, *"Today we're going to dive deep"*, or generic dictionary definitions.
6. **Sensory & Human Stakes (`cinematic` / `hybrid` modes):** Anchor abstract engineering or economics in physical human reality—freezing darkness, hand-written math on a notepad, an expiring ship certificate, or a technician flipping a switch.

*Reusable 10-Stage Opening Arc:* **Premise → Expectation → Contradiction → Stakes → Emphasis → Simplification → Mystery → Partial Reveal → Escalating Question Ladder → Deeper Insight Promised.**

### B. Curiosity Engineering (Rules 7–12)
7. **Open-loop ledger:** Raise an unanswered question before explaining context; pay off every loop.
8. **Question hierarchy:** One **Central Question** driving the film, supported by Chapter, Supporting, Transitional, and Final questions.
9. **Answer one question while naturally raising the next:** Every answer advances the investigation.
10. **Anticipate the viewer's objection:** Voice the smart doubt (*"Now, you might be thinking..."*).
11. **Reveal in escalating order:** Interesting → surprising → hard to explain → deepest insight.
12. **Make the final question the strongest.**

### C. Information Delivery (Rules 13–18)
13. **Explain the problem before naming the concept** (show the trap before saying *"conflict of interest"*).
14. **Introduce one major idea at a time.**
15. **Concrete figures & comparisons:** Never write vague quantifiers (*"hundreds of crores"*, *"large chunks"*, *"dozens of planes"*). State exact figures, entity names, and dates from `research/claims.csv`, paired with a tangible comparison (`₹7,050 Cr/year` → `₹19.3 Cr every single day`; `0.6%` → `1 seat in every 165`).
16. **Use familiar analogies before abstractions** (and state their limits honestly).
17. **Explain the mechanism** (how/why it happened, not just what happened).
18. **Causal chaining:** Connect beats with *Because / Which meant / Therefore / But / However / The problem was*—never flat *"And then..."* lists.

### D. Spoken Rhythm, Silence & Archival Testimony (Rules 19–24)
19. **Vary sentence length deliberately:** Long sentences explain; short sentences emphasize; standalone fragments land impact (*"Overnight."*).
20. **Place the most powerful words at the end** of the sentence.
21. **Write for the ear:** Natural contractions, crisp syntax, zero academic nominalizations. Write symbols and numbers in pronounceable TTS form (*"three-and-a-half trillion dollars"*, *"23 per cent"*).
22. **Use conversational transitions sparingly** without repeating the same crutch phrase.
23. **Earned Silence & Crosscutting (`ColdFusion` / `fern` craft):** Stop narrating for `2–12s` around major archival audio clips (`[ARCHIVAL_CLIP: ...]`), mechanical sounds, or suspense waits (`[PAUSE: 2.0s]`). Let testimony and silence carry emotion—never narrate over a dramatic radio transmission or gunshot.
24. **Restrained documentary tone:** Let facts carry the drama (*"rather difficult to explain"* instead of *"mind-blowing"*).

### E. Retention & Conclusion (Rules 25–30)
25. **Regular developments:** Every `20–40s`, introduce new evidence, a complication, a comparison, or a reversal; every `60–120s`, deliver a substantial payoff.
26. **Intellectual reversals:** Let viewers form a reasonable assumption, then complicate it with evidence.
27. **Shift perspective across incentives:** Engineers vs. executives vs. regulators vs. competitors.
28. **Make every section earn the next:** Bridge chapters causally—no abrupt *"Now let's discuss X"*.
29. **Progressive payoffs** throughout, not only at the finale.
30. **Reframe the opening contradiction at the end** (returning to the Act-1 visual anchor)—never end on *"Thanks for watching"* filler unless a brief channel sign-off fits the brief.

---

## 3. Banned Words & AI-Writing Habits
**Strictly Ban:** *"Mind-blowing"*, *"Absolutely insane"*, *"Shocking truth"*, *"Game-changing"*, *"Revolutionary"*, *"You won't believe"*, *"Buckle up"*, *"Let's dive deep"*, *"Let that sink in"*, *"Plot twist"*, *"Little did they know"*, *"Here's the kicker"*, *"This changes everything"*, *"But wait, there's more"*.
**Also Ban:** Excessive rhetorical questions, constant fragments, repeated 3-item lists, overuse of em dashes/ellipses, and repeating the same point in different words.

---

## 4. 6-Phase Workflow, Real Duration Math & `>= 90/100` Quality Gate
1. **Understand:** Identify central contradiction, human/economic stakes, initial assumption, mechanism, competing incentives, and concluding insight.
2. **Curiosity Structure & Word Budget:** Compute exact spoken word budget:
   - `target_words = target_minutes × speech_wpm × (1 − unvoiced_ratio)`
   - (`analytical`/`hybrid` 8–12m @ `155 WPM` & `25%` unvoiced ≈ **`930–1,400` words**; `cinematic` 8–12m @ `145 WPM` & `42%` unvoiced ≈ **`675–1,010` words**).
3. **Engineer Opening:** Draft multiple opening angles matching `narrative_mode` and the working Title/Thumbnail promise; pick the strongest.
4. **Write Main Script with Inline Direction Tags:** Tag `[VISUAL: medium | on-screen subject | why]`, `[LOOP: OPEN|PAYOFF|RE-OPEN]`, `[PAUSE: Xs]`, and `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]`.
5. **Conclusion:** Return to the opening contradiction with transformed understanding.
6. **15-Point Retention Audit & Rubric (`>= 90/100`):** Score Opening Hook (`15`), Curiosity & Gaps (`15`), Clarity (`15`), Logical Progression (`10`), Discoveries (`10`), Conversational Naturalness (`10`), Rhythm & Breathing Room (`10`), **Factual Integrity (`10`, mandatory)**, and Conclusion (`5`). Rewrite any weak section before locking `script.md`.
