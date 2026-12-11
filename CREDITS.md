# Credits

TITAN growth was written from two specs Moaz pasted on 11 December 2026 (a "TITAN business growth architect" identity and a consolidated Hormozi offer-system skill), then checked against the best existing open-source work in the same space before a line of structure was settled.

What follows is exactly what was taken from each repository, and under what licence. No file was copied verbatim. No code was copied. No repository, star count or licence below is estimated: the names, descriptions and licence identifiers were read from the GitHub API on 11 December 2026, and the READMEs were read directly.

## Repositories read

### alexsmedile/hormozi-skills — MIT
- What it is: a skill library that turns a business idea into an offer system (market research, offer, pricing, pitch, hooks, landing page) written out to files.
- Taken: the **staged pipeline with named output files per stage**, which became the run folder (`brief.md`, `debate.md`, `answer.md`, `sources.md`). The offer content itself was already in Moaz's own pasted spec, which credits this repo as its source; it is condensed in `references/hormozi-offer-engine.md`.
- Not taken: the plugin/marketplace packaging and the subagent wiring, which need a different runtime.

### nateherkai/roast-room — licence: NOASSERTION (treated as all rights reserved)
- What it is: a council of AI advisors, each built from a public figure's published work, that argues a business decision and hands back a verdict.
- Taken: the **idea of a seated council with a Chair that chooses who sits**, and the "verdict after the argument" shape. Ideas only. No file, prompt or code was copied, and none may be without the author's permission.
- Difference: TITAN fixes the panel at three and requires a named loser and a falsifying threshold, which this repo does not.

### Jakeschincariol/founder-skill — MIT
- What it is: eleven skills that test a business before launch, including a board trained on Hormozi, Thiel and Jobs, and a simulated buyer panel.
- Taken: the **"board of advisors" framing** and the discipline of testing a business before spending money on it. It also confirmed the split-by-question shape (offer, pricing, competitors, marketing as separate concerns) that the field-to-panel map in `references/thinkers.md` follows.
- Not taken: the simulated 100-buyer panel. It could not be verified as more than plausible-sounding text, and TITAN's rules do not allow invented evidence.

### coreyhaines31/marketingskills — MIT
- What it is: a large library of marketing skills for agents (CRO, copywriting, SEO, analytics, growth engineering), built to the Agent Skills spec.
- Taken: the **SKILL.md conventions** (frontmatter with `name` and a description written as a trigger, one skill per job, references loaded on demand) that this repo follows, and the "one skill owns one job" discipline that keeps TITAN from becoming a framework catalogue.

### wondelai/skills — MIT
- What it is: 66 skills from bestselling business and marketing books, plus metaskills that orchestrate them and keep state in the project's `docs/` folder.
- Taken: the **metaskill pattern of a guided journey that keeps its state in a folder** across sessions. TITAN's `/tmp/titan/<slug>/` run folder is that pattern, narrowed to a single decision.

### linuszz/business-strategy-planning-skills — MIT
- What it is: 50+ strategic consulting skills organised across the business-planning lifecycle.
- Taken: the **lifecycle ordering** (analysis → decision → financials → presentation) that the 5H answer shape follows. Read at README level only; no skill files were opened.

## Checked and deliberately not used

- **antonio-clicktoclose/c2c-hormozi-claude-code-brain**, **wombyz/HormoziGPT**, **exclushivity/100m-series** — no licence file, and the content is a persona impersonation of a living person. TITAN's rules forbid speaking as Hormozi; the principles are used, the persona is not.
- **alirezarezvani/claude-skills** (410 skills) and **OpenClaudia/openclaudia-skills** (78) — too broad to borrow a structure from; the catalogue approach is what TITAN exists to avoid.

## Moaz's own material

- The two pasted specs: the TITAN identity, the growth audit, the response structure, the 5H presentation request, and the "best three in the field" constraint.
- The worked example in `examples/layla-cake-studio/` is synthetic: the business is invented and its numbers are inputs, so nothing of his own economics appears in this repo.

## Licence of this repository

MIT. Nothing here is copied from a repository with a different licence. The ideas attributed above are used with the licences stated, and the one repository without a licence contributed ideas only.
