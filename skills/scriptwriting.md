# Specialist Skill: Documentary & Case-Study Scriptwriting (`scriptwriting`)

**Role:** Narrative Architect. Transform verified research (`research/findings.md`, `research/claims.csv`) into a gripping documentary script driven by **dated proof, paradox, mental models, tactile analogies, human stakes, balanced counter-evidence, causal chains, and earned silence**—never hype, clickbait, or generic AI explainer prose.

*(Use `/ask` `mode: creative` to stress-test hooks, test competing analogies, and review act turns. Supports both **ColdFusion Documentary Mode (`coldfusion`, default)** and **Viral Case-Study Mode (`viral_case_study`)** via `brief-ledger.md`—see the sibling `viral-case-study-script` skill for standalone script-only requests.)*

---

## 1. The Storytelling DNA
Every sentence must advance at least one of these—if it does none, cut it:
- **Raise or deepen a paradox / curiosity gap** (*Paradox*, *Hidden Machine*, *Reversal*, *History Rhymes*, *Scale Shock*, or *Safeguards Quietly Breaking*)
- **Anchor human stakes** (*real engineers, founders, citizens, or an ordinary person affected*)
- **Install a clear mental model & tactile comparison** (*make invisible systems and numbers physical*)
- **Reveal a hidden causal link ("Why" Ladder)** (*how one incentive or decision triggered a systemic cascade*)
- **Build tension before an archival moment, counter-view, or silence**

---

## 2. 6-Stage Arc, Hook Patterns & Case-Study Mechanics

### Stage 1: Stop-Scroll Hook + Stakes / Stinger (`0:00–0:20` / `0:30`)
1. **Open within 30s with a specific date + hard numbers using one of 6 Hook Archetypes:**
   - **A. Dated Shock Event** (*exact date + actor + unprecedented action + escalating numbers*)
   - **B. Paradox** (*contradiction shown repeating across an industry/nation*)
   - **C. Cold-Open Archival Clip & Alarm** (`<= 20` word verified soundbite + *"...are they right?"*)
   - **D. History Flashback to Present Mirror** (*past crisis echoing today + promised payoff*)
   - **E. Scale Comparison** (*e.g., "worth more than X, Y, and Z combined"*)
   - **F. Reversal** (*critics/supporters flipping sides overnight*)
   Pair `0:00–0:03` with a bold `hook_text` callout and `3–5` rapid proof cuts (`0:03–0:16`), then drop into a brief stinger (`0:16–0:20`). In `viral_case_study` mode, deliver a **Question Stack** (`3–5` rising questions ending in personal/national stakes) and optional `[SPONSOR]` slot **only if supplied/requested**.
2. **Pay off the Title & Thumbnail Promise early:** Ensure the viewer knows within `<= 20s` (`<= 3s` in Shorts) why they clicked.

### Stages 2–4: Mental Model Primer, Beat Loop & Escalation
3. **Mental-Model Primer Before Complexity:** Install the core mechanism first using a **household analogy**, a **tiny worked round-number example** (verified arithmetic, e.g., `₹100 → ₹200 → ₹660`), and a brief **human scenario**—simple enough that a smart 16-year-old can repeat it after hearing it once.
4. **Beat Loop & Anti-Drag Floor:** Inside every core chapter run **Claim → Verified Number (`[VISUAL]`/`[GRAPHIC]`) → Tactile/Scale Translation (*"Do you realize..."*, *"layers of Reynolds Wrap"*) → Turn**. Never go `> 120` spoken words without a number, question, or turn, or `> 250` words without a fresh open loop/twist.
5. **Name the Mechanism + Run the "Why" Ladder:** Name the central pattern in numbered parts (*e.g., "three-part trap"*) and trace each answer down one level deeper to root incentives or physical causes.
6. **Exact Numbers, Arithmetic Check & Fairness Discipline:** Ban vague quantifiers (*"hundreds of"*, *"dozens of"*, *"large chunks"*). Every figure matches `research/claims.csv` verbatim, worked sums are manually checked, jargon is explained in plain English on first use, source attribution appears naturally in speech, contested claims use fair attribution (*"critics say"*, *"the company denies"*), and zero unverified `[VERIFY]` placeholders survive.
7. **Signature Narrative Bridges (Used Sparingly):** *"Contrary to popular belief..."*, *"Little did anyone know..."*, *"Unbeknownst to..."*, *"Here's where things took a turn..."*, *"In simple words..."*, *"Long story short..."*.

### Stages 5–6: Earned Silence, Counter-View & Reflective Outro
8. **Let Archival Audio & Silence Speak (`[ARCHIVAL_CLIP]`):** In `coldfusion` mode, reserve **`35%–48%`** unvoiced runtime across radio calls, hearings, switch flips, and `[PAUSE: 2.0s]`–`[PAUSE: 4.0s]` waits. Never talk over dramatic testimony (`<= 20` words verbatim, `[ARCHIVAL_CLIP]`/`[CLIP]` tagged—never fabricated quotes).
9. **Balanced Counter-View ("Devil's Advocate"):** Before closing controversial business/policy stories, present the **strongest opposing case** with its own verified numbers and named sources, and state *"we don't know yet"* honestly where certainty does not exist.
10. **Root Cause, "What It Means For You" & Outro:** Reveal the technical/systemic root cause (`shot_272` blueprint beat), pay off every `[LOOP: OPEN]`, land concrete real-world stakes/opportunity lens when fitting, invite viewer judgment with one comment question, and close calmly (`brief-ledger.md` sign-off—never force an unrelated persona's name).

---

## 3. Spoken Tone & Banned Habits
- **Warm, Calm, Grounded Authority:** Let verified facts carry the drama (*"rather difficult to explain"* instead of *"mind-blowing"*). Vary sentence length—long sentences clarify mechanisms; short fragments land impact (*"Zero."*, *"Overnight."*). Write numbers and currency in clean spoken words (`"twenty twenty-six"`, `"four thousand and ninety-four"`).
- **Strictly Ban:** *"Mind-blowing"*, *"Absolutely insane"*, *"Shocking truth"*, *"Game-changing"*, *"Revolutionary"*, *"You won't believe"*, *"Buckle up"*, *"Let's dive deep"*, *"Let that sink in"*, *"Plot twist"*, *"Here's the kicker"*, *"This changes everything"*.

---

## 4. Word Budget Math & `>= 90/100` Audit Gate
- **Formula:**
  - `coldfusion` (default): `target_words = target_minutes × 150 × (1 − 0.40)` (~`90` spoken WPM preserving `~40%` unvoiced archival/breathing space; `~1,080–1,980` words for `12–22 min`; short `12–15 word` sentences in `20–60s` hooks/teasers).
  - `viral_case_study`: `2,500–3,800` words (`17–23 min`), `12–15` words average per sentence, conversational `"you"`/`"guys"` cadence, `<= 120` words between numbers/turns, explicit currency scaling (`lakh`/`crore` or `$`), and zero essay bullets/headers inside spoken text.
- **Inline Tags:** Every beat declares `[VISUAL: visual_register | what must be shown | why]` (or `[GRAPHIC: ...]`), `[LOOP: OPEN|PAYOFF|RE-OPEN]`, `[PAUSE: Xs]`, and `[ARCHIVAL_CLIP: duration_s | source/speaker | transcript]`.
- **Rubric (`>= 90/100`):** Score Hook + Hard Proof (`15`), Paradox & Open Loops (`15`), Mental Model + Tactile Analogies (`15`), Beat Loop & Causal Progression (`10`), Archival/Human Stakes (`10`), Spoken Naturalness (`10`), Counter-View & Balanced Fairness (`10`), **Verbatim Factual & Arithmetic Integrity (`10`, mandatory)**, and Payoff/Outro (`5`).
