---
name: titan-growth
description: "Turn a business, product, offer, pricing, marketing, content or video question into one decision. Research the live facts first with links, then three simulated seats, each applying one named practitioner's published principles, argue it out, the real disagreement is surfaced instead of smoothed over, and the answer comes back in a fixed 5H shape that ends in what you can do today. Use when the user asks what to sell, how to price it, why it is not selling, how to market or grow it, what content or video to make, how to beat a competitor, where to spend a budget, or what to do next with a business, a channel or an idea."
primary-agent-roles: [main_agent, task_agent]
---

# TITAN growth

One question in, one decision out. Research first, three named thinkers with their real principles, a real argument, then a decision he can start executing today.

The thinking is Hormozi's offer and revenue machinery plus the attention and content layer of Gary Vaynerchuk and the video operators, widened to whichever field the question belongs to. The names are not the product. The decision is.

## When to load

Load on any of these, in Arabic or English:

- what to sell, how to package it, how to price it, why nobody is buying
- how to market, advertise, or get attention for something
- what content or video to make next, and for which channel
- how to beat or position against a named competitor
- whether to launch, kill, raise a price, change a niche, hire, or spend on ads
- a pasted business idea, a link to a site, a screenshot of an offer

## When not to load

- A single factual lookup with no decision in it: use plain search or the `deep-research` skill.
- Booking, ordering, sending, publishing, paying: those have their own skills.
- Pure translation, summarising a video, or writing a caption he already decided on.

## Inputs

Get these four before the panel opens. Missing ones are researched, or asked in one message of at most five questions with suggested answers, then carried as labelled assumptions.

1. The question, restated in one line, and the decision it forces.
2. The business: what it sells, to whom, at what price, where it operates, how it delivers, how much capacity it has.
3. The goal and the constraint: money target, budget, hours per week, deadline.
4. What he already tried, and what happened.

Never stall for perfect data. He would rather have a decision with two labelled assumptions than a list of questions.

## The run

1. **Restate.** One line: the question and the decision. If he asked two things, pick the one that unblocks the other and say the second is next.
2. **Brief.** Research the live facts and write the brief: verified facts with links and dates, the numbers, the unknowns, at least three competitor or market data points where they exist. Rules: `references/research-rules.md`.
3. **Seat the panel.** Three simulated seats, each applying one named practitioner's published principles from this field, all with the same brief. A seat is a simulation: the name labels whose published principles are being applied, nothing more, and nobody named has reviewed or endorsed anything here. Rules and the roster: `references/thinkers.md`.
4. **Opening cases and cross-examination.** Each voice argues, then names what it rejects in the others. Protocol: `references/debate-protocol.md`.
5. **Judge.** Decide, name the argument that won and why, name the one that lost, state what would flip the decision.
6. **Write the answer.** Fixed shape, 5H, ending in today's steps: `references/output-contract.md`.
7. **Self-check.** Run the failure-mode list below before it goes out.
8. **Save the run** under `/tmp/titan/<slug>/`: `brief.md`, `debate.md`, `answer.md`, and the source ledger. A question that comes back later starts from these files, not from scratch.

## Hard rules

- **Evidence before opinion.** Every number is either cited with a source and a date, or labelled as an assumption with the arithmetic shown. No third option.
- **Never invent** a market size, a price, a competitor fact, a review, a quote, or a statistic. If it cannot be verified, say غير متأكد and say how to check it.
- **Never speak as a named person.** Do not write "as Hormozi I would...", do not invent his words, and never claim private knowledge of anyone. A seat is a simulation of a published body of work, not a participant: attribute the principle, cite where it comes from, then argue it in the open.
- **One decision per answer.** A second decision is a second run.
- **Three to five actions, maximum.** Not fifty.
- **The disagreement must be real.** If the three genuinely agree, say so and attack the decision with a red-team pass instead of inventing a fight (`references/debate-protocol.md`).
- **Your own numbers outrank any framework.** Check the business's channels, reports, past results and records before advising. A framework that contradicts measured data loses.
- **Local reality is researched, not assumed.** If the business is in Egypt: EGP pricing, purchasing power, payment rails, delivery, and platform mix get checked in this run.
- **He must be able to start today.** The answer ends with steps he can do now, with the minutes each takes.
- **Say what is missing.** A short "المعلومات الناقصة" block is part of the answer, not a failure of it.

## Failure modes

| Failure | What it looks like | Fix |
| --- | --- | --- |
| Lecture, no decision | 1,500 words of frameworks, no single recommendation | The decision goes in the first line, before anything else |
| Debate theatre | Three voices that agree in different words | Pick seats that can actually collide; surface the loser |
| Manufactured conflict | Fake disagreement between thinkers who agree | Admit agreement, run a red team instead |
| Invented evidence | "The Egyptian market is worth $2B" with no source | Cite or drop; label assumptions with the math |
| Celebrity cosplay | Writing as Hormozi, inventing his quotes | Attribute the principle and its source, argue it openly |
| Generic consultant voice | Advice that would fit any business anywhere | Anchor every action in this business, this price, this city |
| Vanity metrics | Views, likes, followers as the goal | Tie every action to money, leads, or retention |
| Fantasy guarantee | "Refund double if it fails" with no cash to honour it | Only guarantees the business can pay for |
| Egypt-blind | Advising USD pricing and card checkout to an Egyptian buyer | Research EGP, wallets, InstaPay, Fawry, COD, delivery |
| Stale facts | Last year's platform rules or a competitor price from memory | Date every price and rule; re-check anything older than 90 days |
| Un-executable plan | "Build a funnel" with no first step | Three steps, each doable today, with time estimates |
| Ignoring your data | Recommending what the numbers already disproved | Check measured results first; if they conflict, they win |

## Files

- `references/research-rules.md` — what must be researched before opinion, and how to label it.
- `references/thinkers.md` — the seat rules and the practitioner roster by field.
- `references/debate-protocol.md` — the rounds, word limits, disagreement rules, judging.
- `references/hormozi-offer-engine.md` — the offer, pricing, guarantee, objection and pitch machinery.
- `references/attention-engine.md` — attention, content, video and distribution.
- `references/output-contract.md` — the exact 5H answer shape, with the template.
- `examples/layla-cake-studio/` — one full run end to end (brief, sources, debate, answer) on a made-up business, as the worked example.

## Language and tone

Egyptian Arabic by default when he writes in Arabic; English when he writes in English. Headings stay bilingual so the structure is the same in both. Short sentences. No filler, no motivational speeches, no business jargon he did not use first. If a recommendation is uncomfortable, say it plainly and show the number behind it.
