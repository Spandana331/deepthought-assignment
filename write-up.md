# Design Rationale: The Daily Reflection Tree

**Author:** Assignment submission for DT Fellowship  
**Date:** April 2026

---

## 1. Why These Questions

The core design challenge was this: how do you write questions that are honest without being leading? Each axis required a different answer.

**Axis 1 (Locus of Control)** posed the hardest framing problem. The psychology here — Rotter's locus scale, Dweck's growth mindset — is well-known enough that a self-aware employee will immediately recognize what "internal" looks like and self-report accordingly. The solution was to avoid abstract "I believe..." framings entirely and instead anchor every question to a *specific moment*: "When something didn't go as planned, what was your first instinct?" Behaviour in moments is harder to rationalize than beliefs about yourself. The secondary follow-up question (A1_Q_CHOICE or A1_Q_MOMENT, depending on the branch) presses further into a concrete instance, raising the signal reliability.

The opening question ("one word for today") is deliberately non-psychological — it's a tone-setter. Choosing "Productive" vs "Frustrating" reveals something real without the employee feeling assessed. The decision node immediately routes them into the appropriate follow-up branch, so the word choice has structural weight even though it feels conversational.

**Axis 2 (Contribution vs Entitlement)** required the most care with tone. Psychological entitlement, as Campbell et al. (2004) describe it, is *invisible to the person holding it*. The goal is not to catch anyone out — it's to make the frame visible. The questions therefore avoid words like "recognition" or "credit" in question stems, reserving them for answer options. This way, choosing "I felt my contributions weren't being noticed" is the employee's own framing, not one imposed by the question. The follow-up question for contribution-oriented employees (A2_Q_DEPTH — "did you do something nobody will credit you for?") is designed to validate a pattern without triggering defensiveness. The follow-up for entitlement-oriented employees (A2_Q_NOTICE — "what does a version of yourself you'd respect focus on?") uses an identity reframe: instead of confronting the entitlement directly, it invites the employee to articulate their own ideal, which almost always leans toward contribution.

**Axis 3 (Radius of Concern)** built on Maslow's 1969 self-transcendence concept and Batson's perspective-taking research. The progression of the opening options (just me → team → specific colleague → external users) is intentional: it moves from narrow to wide radius without ranking them. The key design choice in Axis 3 was the "Ripple" question (A3_Q_RIPPLE) for self-centric paths — it doesn't *challenge* the narrow frame, it *extends* it. "Think of one outcome of your effort that someone else will feel" is an invitation to discover outward impact, not a correction.

---

## 2. Branching Design: Trade-offs

The tree uses a **signal-tally model** rather than a hard binary per question. This means:

- Each question node tags an answer option with a signal (`axis1:internal` or `axis1:external`)
- Decision nodes compare tallied signals across the entire axis so far
- The final decision per axis routes to a reflection based on the *dominant* signal

**Why tallies instead of single-question routing?**  
A single question can misfire — a normally self-aware employee has a rough moment and clicks "Wait for someone to fix it." One-question routing would send them down the "external" path for the rest of the axis, distorting the reflection. The tally model absorbs noise. It's more psychologically accurate, because locus of control is a *stable disposition* that shows up across multiple responses, not a single answer.

**The main trade-off** is complexity: the tree has 9 decision nodes, which is more than the 4-node minimum. This was deliberate — it allows each axis to have a mid-point decision (for early routing) and a final decision (for reflection routing), making the tree resilient to mixed-signal paths without ballooning the total question count.

**What I'd do differently:** Add a "Neutral" signal for questions where neither pole is clear (e.g., "I'm not sure"). Currently, every option is tagged to one pole, which forces a signal even when the employee's answer is genuinely ambiguous. A `null` signal option that doesn't affect the tally would make the tree more honest about uncertain cases.

---

## 3. Psychological Sources

| Axis | Primary sources | Key concept used |
|------|----------------|-----------------|
| Axis 1 | Rotter (1954) — Locus of Control; Dweck (2006) — Growth Mindset | Behaviour-in-moments as more reliable than self-reported beliefs |
| Axis 2 | Campbell et al. (2004) — Psychological Entitlement Scale; Organ (1988) — Organizational Citizenship Behavior | Entitlement is invisible to its holder; questions must surface it indirectly |
| Axis 3 | Maslow (1969) — self-transcendence; Batson (2011) — perspective-taking | Outward concern as a *source* of meaning, not a sacrifice of self-interest |

The connections between axes are intentional. Someone who recognises their agency (Axis 1 → internal) is better positioned to ask "what did I give?" (Axis 2), because agency implies authorship of action, and authorship implies responsibility for contribution. Similarly, someone who shifts to contribution thinking (Axis 2) naturally begins to ask "who did I contribute *to*?" — which opens Axis 3's question of radius. The bridge nodes reinforce these transitions explicitly.

---

## 4. What I'd Improve With More Time

1. **Adaptive summary templates.** The current summary uses one of two templates per axis. A richer version would cross-reference axes — e.g., "You showed internal locus but entitlement orientation — that's an interesting combination: you feel in control of outcomes, but you're tracking whether your effort is returned. Worth exploring why."

2. **Session history.** A returning employee's previous session could seed the opening question — "Last time you said today was frustrating. This time?" This turns a single reflection into a longitudinal practice.

3. **More nuanced "Neutral" handling.** As noted above, some answer options are weakly tagged. I'd add `null` signals for genuinely ambiguous answers and handle ties in tallies with a third "balanced" reflection path per axis.

4. **Qualitative micro-capture.** Without breaking the "no free text" constraint, I'd add a final optional step: a single word the employee types to describe the feeling they're leaving the session with. Not classified by AI — just stored and shown back to them next session. It adds continuity without introducing LLM dependency.

---

*Total tree: 33 nodes — 15 question nodes, 9 decision nodes, 6 reflection nodes, 2 bridge nodes, 1 summary, 1 start, 1 end. All paths deterministic. No LLM calls at runtime.*