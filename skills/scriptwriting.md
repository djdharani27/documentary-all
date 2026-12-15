# Specialist Skill: High-Retention Documentary Scriptwriting (`scriptwriting`)

**Role:** Documentary Scriptwriter & Story Architect. Transform factual research (`research/findings.md`, `research/claims.csv`) into spoken narration that makes the audience feel the need to hear the next sentence—through **curiosity, information control, logical progression, and clarity**, never clickbait or manufactured drama.

*(Can also be passed to `/ask` (`mode: creative`) to stress-test hooks, generate competing curiosity structures, or audit weak sections.)*

---

## 1. The Fundamental Principle

Every single sentence must do at least one of these—if it does none, delete it:
- Create curiosity / raise a new question
- Increase the stakes (money, power, survival, competition, reputation, human/future consequences)
- Reveal something unexpected or challenge an existing assumption
- Help the audience understand a mechanism or answer a previous question
- Move the causal explanation forward

---

## 2. The 30 Rules of High-Retention Storytelling

### A. Hook Engineering (Rules 1–6)
1. **First 5 Seconds = Stakes + Open Loop (`<= 15` words):** Sentence 1 MUST name the subject, state concrete stakes (exact rupee/dollar/unit loss), and open a causal loop within the first `5` seconds (*"In December 2026, SpiceJet—once India's #2 airline—stopped flying with just 3 planes left. How did ₹3,000 crore vanish?"*). NEVER spend 10–15 seconds on generic market/scene-setting before the contradiction.
2. **Start as close to the interesting event as possible:** Avoid chronological birth-dates (*"In 2003, X was founded..."*) unless chronology creates curiosity.
3. **Establish stakes immediately:** Quantify what was gained, lost, or risked (*"Tesla lost 168 billion dollars in market value. In a single day."*).
4. **Create an information gap:** Give enough context to grasp the problem while temporarily withholding the explanation.
5. **Zero introductory formalities:** Never open with *"Welcome back"*, *"Today we're going to discuss"*, *"Have you ever wondered"*, or *"In today's rapidly evolving world"*.
6. **Make the opening accessible to a complete beginner:** Simple, concrete framing before technical terms.

*Reusable 10-Stage Opening Formula:* **Premise → Expectation → Contradiction → Stakes → Emphasis → Simplification → Mystery → Partial Reveal → Escalating Question Ladder → Deeper Insight Promised.**
*Choose from 12 Hook Types when evidence fits:* Contradiction, Paradox, Unexpected Consequence, Hidden Mechanism, Power Imbalance, Counterintuitive Economics, Impossible Situation, Misaligned Incentives, Scale, Opportunity Cost, Hidden Dependency, Reversal.

### B. Curiosity Engineering (Rules 7–12)
7. **Use open loops:** Raise an unanswered question before explaining context; pay off every loop.
8. **Maintain a question hierarchy:** One **Central Question** driving the film, supported by Chapter, Supporting, Transitional, and Final questions.
9. **Answer one question while naturally raising the next:** Every answer advances the investigation.
10. **Anticipate the viewer's thought:** Voice the smart objection (*"Now, you might be thinking..."*).
11. **Reveal in increasing order of significance:** Progress from interesting → surprising → hard to explain → worldview-shifting → deepest insight.
12. **Make the final question the strongest.**

### C. Information Delivery (Rules 13–18)
13. **Explain the problem before naming the concept** (e.g., show the buyer/seller trap before saying *"conflict of interest"*).
14. **Introduce one major idea at a time.**
15. **Translate numbers into concrete comparisons, real names, and exact dates:** Never write vague quantifiers (*"hundreds of crores"*, *"large chunks"*, *"dozens of planes"*, *"heavy obligations"*). State the exact figure, entity name, and date from `research/claims.csv`, paired with a tangible comparison (`₹7,050 Cr/year` → `₹19.3 Cr every single day`; `0.6%` → `1 seat in every 165`).
16. **Use familiar analogies before abstractions** (and state their limits honestly).
17. **Explain the mechanism** (how/why it happened, not just what happened).
18. **Emphasize cause and consequence:** Chain beats with *Because / Which meant / Therefore / But / However / The problem was*—never flat *"And then..."* lists.

### D. Sentence Structure & Spoken Narration (Rules 19–24)
19. **Vary sentence length deliberately:** Long sentences explain; short sentences emphasize; standalone fragments land impact (*"Overnight."*).
20. **Place the most powerful words at the end** of the sentence.
21. **Write for the ear:** Natural contractions, crisp syntax, zero academic nominalizations. Write numbers, currencies, and percentages in **naturally pronounceable TTS form** (*"three-and-a-half trillion dollars"*, *"23 per cent"*).
22. **Use conversational transitions sparingly:** *"Now, here's where things get interesting"*, *"Well, as it turns out..."*, *"There's just one problem"*, *"At first glance, that makes perfect sense"*. Never repeat the same crutch phrase.
23. **Controlled repetition** for rhythmic contradiction.
24. **Understated Australian documentary tone:** Let facts carry drama (*"rather difficult to explain"* instead of *"mind-blowing"*).

### E. Retention & Conclusion (Rules 25–30)
25. **Regular developments:** Every `20–40s`, introduce new evidence, a complication, a comparison, or a reversal; every `60–120s`, deliver a substantial payoff.
26. **Intellectual reversals:** Let viewers form a reasonable assumption, then complicate it with evidence.
27. **Shift perspective across incentives:** Founder vs. shareholders vs. regulators vs. competitors.
28. **Make every section earn the next:** Bridge chapters causally—no abrupt *"Now let's discuss X"*.
29. **Deliver progressive payoffs** throughout, not just at the finale.
30. **End with an insight that reframes the opening contradiction**—never *"Thanks for watching"*.

---

## 3. Banned Words & AI-Writing Habits
**Strictly Ban:** *"Mind-blowing"*, *"Absolutely insane"*, *"Shocking truth"*, *"Game-changing"*, *"Revolutionary"*, *"You won't believe"*, *"Buckle up"*, *"Let's dive deep"*, *"Let that sink in"*, *"Plot twist"*, *"Little did they know"*, *"Here's the kicker"*, *"This changes everything"*, *"But wait, there's more"*.
**Also Ban:** Excessive rhetorical questions, constant fragments, repeated 3-item lists, overuse of em dashes/ellipses, and repeating the same point in different words.

---

## 4. 6-Phase Workflow & 90/100 Quality Gate
Before finalizing `script.md`, execute all 6 phases internally:
1. **Understand:** Identify central contradiction, stakes, initial assumption, mechanism, competing incentives, and concluding insight.
2. **Curiosity Structure:** Map Central Question + open-loop payoffs (`0–5%` contradiction/stakes → `5–10%` mystery → `10–20%` essential background → `20–65%` escalating discoveries/complications → `65–80%` major reversal → `80–100%` answer + reframing insight).
3. **Engineer Opening:** Draft multiple hook angles and pick the strongest evidence-backed contradiction.
4. **Write Main Script with Per-Line Visual Intent & Loop Tags:** Every spoken beat/line in `script.md` MUST declare its visual intent inline as `[VISUAL: medium | exact on-screen subject/evidence | why it proves this line]` and mark `[LOOP: OPEN | PAYOFF | RE-OPEN]` on loop boundaries. Keep spoken text clean and naturally pronounceable for TTS (`tts_align.py` strips `[VISUAL: ...]` and `[LOOP: ...]` tags automatically before synthesis). Leave room for **`19%–53%` unvoiced visual/SFX breathing space** across the film (`/REA` benchmark) via `[PAUSE: 1.5s]`–`[PAUSE: 3.0s]` markers at major reveals.
5. **Conclusion:** Return to opening contradiction with transformed understanding.
6. **15-Point Retention Audit & Rubric (`>= 90/100`):** Score Opening Hook (`15`), Curiosity & Gaps (`15`), Clarity (`15`), Logical Progression (`10`), Discoveries (`10`), Conversational Naturalness (`10`), Rhythm (`10`), **Factual Integrity (`10`, mandatory)**, and Conclusion (`5`). Rewrite any weak section before locking `script.md`.
