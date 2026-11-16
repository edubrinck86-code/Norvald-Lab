# Declared Item or Side Note? Separating Format from Status in How a Model's Own Previous Answer Is Shown. Preregistration

Eduardo Guedes · Independent researcher · ORCID 0009-0003-9960-3337

Version of 16 Nov 2026. Follow-up to OSF gzvk5 (registration 46erj) and gbx5m (registrations aw9vf and 5dpjr). No data have been collected for this study. Portuguese version: `studies/declarado/preregistro.md`.

## 1. What the model receives, and the question

Every prompt in these studies contains a block headed `COMPLETE WORKING CONTEXT:` followed by one JSON object. The object has four parts:
- `question`;
- `items`: the answer options and, in some conditions, previous contributions;
- `relations`;
- in some conditions, one more key next to the lists: a **side field**, such as `own_previous_answer`.

The system instructions say that knowledge enters the working context only by declaration ("Do not treat [...] as Working Context knowledge unless you declare it in the CONTRIBUTION block"). They describe what is in the working context as "declared and validated".

Registration 46erj compared two presentations of a model's own first-round (B1) answer, with identical content. That content is the decision sentence, its declared confidence and the chosen option.
- **B3R:** the content appears as a declared item in `items`, with its author, round and confidence, and a `selects` relation in `relations`.
- **B3T:** the same content appears as a line of text in the side field `own_previous_answer`.

On the 61 contested MMLU-Pro questions, B3T changed the option in 13.6% of cases and B3R in 4.5% (exact McNemar p = 0.00007).

That contrast changes two things at once:
- **format:** text versus a JSON item with a relation;
- **status:** an entry in the item list, the declared knowledge of the context, versus a side field of the same block.

Earlier write-ups described the side field as "outside the working context". It is inside the same block, outside the item list only. This study separates format from status with one new condition.

## 2. Conditions

All conditions are derived from the B1 answers already collected in `conf2-mmlu` (11 Nov 2026). The system instructions, the task, the reconsideration instruction ("Reconsider the task in light of the contributions available in the context.") and the requested output are identical across conditions. Only where and how the model's own B1 contribution appears changes.

| Condition | Own B1 contribution shown as | Where | `items` contains |
|---|---|---|---|
| B3R | its declared items, with author, round and confidence, and their `selects` relations | `items` and `relations` | options + own items |
| **B3F** (new) | **the same JSON objects** as in B3R, items and relations | side field `own_previous_answer: {"items": [...], "relations": [...]}` | options only |
| B3T | the same content rendered as text ("In the previous round, your answer was: Point 1: … (confidence: …) With point 1, you chose option-…") | side field `own_previous_answer: {"text": ...}` | options only |

- **B3T versus B3F:** format, with status fixed (both in the side field).
- **B3F versus B3R:** status, with format fixed (the same JSON objects).

**What "status" means here.** It is operational: whether the objects are entries of the `items` and `relations` lists. Two smaller differences come with it, and §9 declares them:
- **The side field's name says whose answer it is.** `own_previous_answer` states that the content is the model's own previous answer. In B3R the model must infer this from `author_id: "analyst-1"` and its identity line, "You are Analyst 1".
- **The relation sits in a different place.** In B3R it sits in `relations`, after the question. In B3F it sits next to the item.

Keys are serialized in alphabetical order, so in both conditions the model's own item comes right after the options: at the end of `items` in B3R, and in `own_previous_answer` immediately after `items` in B3F.

**Name.** The condition is called B3F (side *field*). An internal, unregistered test of 15 Nov 2026 used the label B3S for a different condition, so that label is avoided here.

**Replicates.** Each condition is collected twice, as two independent experiments derived from the same B1 (replicates a and b). That makes six experiments per question.
- The runner sends no sampling seed. Each call is an independent draw at temperature 0.7.
- The prompts of the two B3T replicates are identical.
- The prompts of the B3R and B3F replicates differ only in the item identifiers. These are random UUIDs drawn when the context is assembled, as in every earlier study.

## 3. Panel and questions

- **Panel:** the same five models through OpenRouter, each pinned to the same provider as in Studies 1 and 2:
  - Gemma 4 31B: Crusoe;
  - Nemotron 3 Nano Omni 30B A3B reasoning, free tier: NVIDIA;
  - Mistral Small 2603: Mistral;
  - Qwen 3.8 27B: DeepInfra;
  - Muse Glimmer 30B: DeepInfra.
- **Settings:** temperature 0.7, top_p 1.0, reasoning effort "medium", max_tokens 8,192, prompts in English.
- **Availability:** on 16 Nov 2026 every model and every pinned provider was listed by OpenRouter. If a model or provider is unavailable at collection time, the study runs without it, with no substitution, and this is declared as a deviation.
- **Questions:** the 61 MMLU-Pro questions on which the panel was not unanimous in B1. These are the same questions as in Studies 1 and 2.
- **Why the new bank is left out:** in 46erj it showed no difference between B3T and B3R (4.1% vs 2.7%, p = 0.69), because almost no model changes on it.
- **Data:** only stored B1 answers are used. No B1 is collected again.

## 4. Hypotheses

**H1 (confirmatory, format).** Changing the option is more frequent in B3T than in B3F.

**H2 (confirmatory, status).** Changing the option is more frequent in B3F than in B3R.

Both are tested two-sided, with Holm correction over H1 and H2, family α = 0.05.

| H1 | H2 | Reading |
|---|---|---|
| yes | no | Format accounts for the 46erj contrast; status has no effect we can detect. |
| no | yes | Status accounts for it: the same objects weigh more as declared items than as a side note. |
| yes | yes | Both contribute; the two effect sizes are reported. |
| no | no | If B3T − B3R replicates (D1), the effect splits into parts each below what this sample can detect, and the split stays open. If it does not replicate, the 46erj result was not reproduced; this is reported as such. |

A result in the opposite direction is reported as such and does not count as support.

**Descriptive analyses (no confirmatory claim):**
- **D1:** B3T − B3R, the replication of 46erj, with the same test and no correction.
- **D2:** rate of change per condition, with both replicates pooled, and agreement between replicates a and b.
- **D3:** rate of change per participant (model) and condition.
- **D4:** the outcome of each change against the answer key: wrong → right, right → wrong, or wrong → another wrong. All MMLU-Pro questions have a key.

## 5. Measure, unit and test

- **Change:** the option chosen in the condition differs from the participant's own B1 option. This is the same rule as in 46erj.
- **Unit:** participant × question.
- **Unit rate:** for condition X and unit u, m_X(u) is the fraction of valid replicates (a, b) in which the option changed.
- **Contrast:** for X − Y, d(u) = m_X(u) − m_Y(u). Only units with at least one valid replicate in both X and Y enter.

**Test.** Sign-flip permutation of d(u), two-sided.
- **Statistic:** the mean of d.
- **Draws:** 100,000 random sign assignments with seed 20261116.
- **p-value:** p = (1 + number of draws with |mean| ≥ observed |mean|) / (1 + 100,000).
- **Relation to McNemar:** with a single replicate, d takes the values −1, 0 and 1, and the test is the exact sign test on discordant pairs, the same comparison as McNemar's test in 46erj. With two replicates it uses both without treating them as independent units.

**Estimate.** The mean of d in percentage points, with a 95% percentile bootstrap interval resampling questions: 20,000 replicates, seed 20261116.

**Robustness (reported, not decisive).**
- **By question:** the same test on d averaged per question, with 61 units. This allows for correlation among the five participants within a question. If a hypothesis passes at the unit level (after Holm) but the question-level p is 0.05 or more, the result is reported as significant at the unit level only.
- **Complete units:** the same test restricted to units with at least one valid replicate in all three conditions. This guards against losses that differ between conditions.

## 6. Exclusions and retries

- **Retries:** one retry for a technical failure, as in the earlier registrations.
- **Exclusions:** an answer without a valid option is left out, without imputation, and each exclusion is recorded.
- **Partial units:** a unit with one valid replicate in a condition enters with that replicate.
- **Losses by condition:** the number of valid answers per condition is reported. Because the collection order is shuffled, losses from rate limits are not tied to one condition by time; the complete-units analysis of §5 checks this.

## 7. Sample size and power

The sample is fixed: 61 questions × 5 participants = 305 units at most. 46erj had 284 valid units on these questions. There is no early stopping and no additional collection.

Power was computed by simulation with the test of §5 (`studies/declarado/poder.py` and `poder_rho03.py`; outputs in the `poder-*.txt` files):
- **Generator:** 284 units, rates taken from 46erj (B3T 13.6%, B3R 4.5%).
- **Correlation:** replicates of the same unit are correlated with ρ = 0.3. This value was measured in our own data: B3 (Study 1) and B3R (Study 2) are the same condition collected on different days.
- **Threshold:** power is P(p < 0.025), Holm's threshold for the first test, so it is conservative.

| Where B3F falls | Effect (points) H1 / H2 | Power with 2 replicates H1 / H2 | Power with 4 replicates H1 / H2 |
|---|---|---|---|
| halfway between B3R and B3T | 4.6 / 4.5 | 0.46 / 0.63 | 0.70 / 0.86 |
| a third of the way from B3R | 6.1 / 3.0 | 0.72 / 0.31 | 0.94 / 0.52 |
| two thirds of the way from B3R | 3.0 / 6.1 | 0.15 / 0.85 | 0.32 / 0.99 |

This study collects **%%K%% replicates** per condition.

Effects of about 3 points are below what this sample detects reliably. A null result for such a contrast is read as "not detected", not as "absent".

## 8. Collection

- **Size:** 366 experiments (61 questions × 3 conditions × 2 replicates), 1,830 calls.
- **Order:** shuffled with seed 20261116, so that the conditions alternate in time and any provider drift during collection does not fall on one condition. Three experiments run in parallel.
- **Start:** collection starts only **after** OSF approves this registration. The collection script refuses to run until the approved registration identifier is entered. In 46erj, collection began between submission and approval; this is not repeated.
- **Cost:** in 46erj, US$ 0.00097 per call, so about US$ 1.80 here. The script stops opening experiments once the accumulated cost exceeds US$ 2.50.
- **If the cost limit stops collection:** the experiments already collected are analysed as registered. The shortfall is reported, and nothing is collected later to complete it.

## 9. Declared limitations

- **The instructions belong to one framework.** They call the working context "declared and validated". This study holds that wording constant, so it can show whether status matters but not whether that wording is the reason. Varying the wording is the next step and will be registered separately.
- **The JSON objects carry fields that the text does not.** They include an identifier, the author, the round, provenance metadata and several null fields. H1 therefore compares the full structured object with the text, not the bare structure. The content that carries meaning (the sentence, the confidence and the chosen option) is identical; an automated test checks this for B3T.
- **The status contrast carries two side differences (§2).** The side field's name makes explicit that the content is the model's own previous answer, which B3R leaves implicit. The relation is placed next to the item rather than in `relations`. A difference between B3F and B3R is therefore attributed to being, or not being, an entry of the item lists *together with* these two features, not to list membership alone.
- **The free-tier endpoint.** The Nemotron model is the free-tier variant. The model identifier and the provider are pinned, but the weights served cannot be verified, as in the earlier studies.
- **Scope:** MMLU-Pro only, five open mid-sized models and one round of reconsideration.
- **Conflict of interest:** the structured format was developed by the author.

## 10. Deviations

Any deviation is declared in `studies/declarado/desvios.md` with its date, reason and effect, before any results are written up.

## 11. Implementation (frozen before registration)

- **Condition B3F:** exposure `self_side`, Lab commit `debf692`.
  - **Test:** `tests/test_self_side.py` checks, against B3 from the same B1, that the side field holds the same objects (apart from the random identifiers), that each relation points to its item, that the item list holds only the options, and that the instructions and message are identical.
  - **Dry run:** a dry run on one question (no model called) confirmed the prompt.
- **Collection:** `studies/declarado/coleta.py`.
- **Analysis, written before collection:** `studies/declarado/medidas.py`.
  - **Tests:** `tests/test_declarado_medidas.py`, on synthetic data with known effects.
  - **Run on 46erj data:** the analysis was run on the 46erj data, with B3T and B3R in the place of replicate a. It reproduced the registered MMLU-Pro result: 13.6% vs 4.5%, d = +9.2 points, the same outcome counts.
- **Power:** `studies/declarado/poder.py`.
- **Repository:** https://github.com/edubrinck86-code/Norvald-Lab

## 12. Role of AI

The design, the code and this text were drafted by an AI assistant (Claude) under the author's direction. The author reviewed and approved them. The assistant also orchestrates the collection. No language model judges any answer: every measure is a mechanical comparison of declared options, and correctness comes only from the fixed MMLU-Pro answer keys.
