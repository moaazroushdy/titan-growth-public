# TITAN growth

One question in, one decision out.

TITAN turns any business, product, offer, pricing, marketing, content or video question into a single decision you can start executing today. It researches the live facts first, seats three simulated seats on the question, each applying one named practitioner's published principles, keeps the disagreement instead of smoothing it over, and then decides.

**These are simulated seats.** No real person takes part, and none of them reviewed, approved or endorsed anything here. Each seat applies a named person's published principles, attributed and cited, and argues them in the open.

It is built to decide, not to describe. If the output reads like a lecture, the run failed.

**Two repos, two jobs.** This one runs a decision. Its sibling, [titan-library](https://github.com/moaazroushdy/titan-library), is the shelf: the individual prompts and playbooks to paste into any model, the prompts behind this engine, and open-source borrowings kept apart. Need an answer, use this. Need to make something, use the shelf.

## What it does, in order

The worked example in `examples/layla-cake-studio/` uses a made-up business on purpose: it shows the shape of a run without borrowing anyone's real numbers.

1. **Restate** the question and the decision it forces.
2. **Brief** — research the live facts with links and dates: competitors, prices, platform rules, local market conditions. Nothing enters the answer as a number without a source or a labelled assumption with its arithmetic.
3. **Seat three** simulated seats, each applying one named practitioner's published principles from the field, each with a fixed school and its own evidence demands. No real person takes part.
4. **Debate** — opening cases, cross-examination, one real disagreement written as a choice between two futures.
5. **Judge** — decide, name who won and why, name who lost and why, state the threshold that would flip the decision.
6. **Answer** in a fixed 5H shape: WHAT, WHY, HOW, HOW MUCH, HOW SOON.
7. **Three steps for today**, with the minutes each takes.
8. **Save the run** so the next question starts from the evidence, not from scratch.

## Install as a skill

Drop this folder into the agent's skills directory:

```bash
cp -r titan-growth ~/.claude/skills/        # Claude Code style
# or the Instinct personal skills directory, if that is where your skills live
```

The entry point is `SKILL.md`. The `references/` folder is loaded by the skill as it needs it; you do not read it by hand.

## Use it

Ask a question with a decision in it:

- "أعمل إيه عشان القناة تجيب فلوس؟"
- "أسعّر الكورس بكام، وإيه اللي أحطه جواه؟"
- "المنافس ده بيبيع أرخص مني، أرد إزاي؟"
- "أعمل إعلان لكذا ولا لأ، وبكام؟"

Not every question needs the whole machine. A single factual lookup does not load this skill at all.

## The scripts

Python 3, standard library only, no install step.

```bash
# start a run folder with the four files a run needs
python3 scripts/new_run.py "layla-price-rise"

# lint an answer against the output contract before it goes out
python3 scripts/check_answer.py /tmp/titan/layla-price-rise/answer.md

# the arithmetic behind an offer, a unit economics check, or a content plan
python3 scripts/offer_math.py value --dream 9 --likelihood 6 --delay 4 --effort 7
python3 scripts/offer_math.py unit --price 1500 --delivery-cost 300 --cac 250 --buyers 40
python3 scripts/offer_math.py content --videos-per-day 1 --days 90 --views 1200 --rpm 0.4
```

`check_answer.py` exits non-zero when the answer is missing the decision, has no source link, gives more than three things to do today, or starts speaking as a named person. Wire it into whatever sends the answer.

## Layout

```
SKILL.md                          entry point: when to load, the run, hard rules, failure modes
references/research-rules.md      what to research before opinion, and how to label it
references/thinkers.md            seat rules and the practitioner roster by field
references/debate-protocol.md     rounds, word limits, disagreement rules, judging
references/hormozi-offer-engine.md  offers, pricing, guarantees, objections, pitches
references/attention-engine.md    attention, content, video, distribution
references/output-contract.md     the exact 5H answer shape and the template
examples/layla-cake-studio/        one full run end to end (synthetic business)
scripts/new_run.py                create a run folder
scripts/check_answer.py           lint an answer against the contract
scripts/offer_math.py             value equation, unit economics, content arithmetic
CREDITS.md                        what was borrowed, from which repo, under which licence
```

## The rules that make it work

- Evidence before opinion. A number is cited, or it is a labelled assumption with its math.
- Never invent a market size, a price, a competitor fact, or a quote.
- Never speak as Hormozi, Gary Vee, or anyone else. Attribute the principle and its source, then argue it in the open.
- One decision per run.
- Three to five actions, maximum.
- The disagreement is real, and the losing argument is named.
- Your own measured numbers outrank any framework.
- If the business is in Egypt, the local facts are researched: EGP prices, payment rails, purchasing power, delivery, platform mix.
- Everything unverified is labelled, with the cheapest way to check it.

## Licence

MIT. See `LICENSE`. See `CREDITS.md` for the open-source work this was built alongside, and what was taken from each.
