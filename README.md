# Open Benchmarks

Benchmarks built on my daily work, with easy, average and hard tasks. Scores of two cloud models and two local models are below; Gemini Helium's full run is still to come.

The question these tasks answer is not "which model is smartest" but "how good is this model for the work I actually do": coding, archives and simulated tools, research and decisions, finance and study, writing and languages, and reading charts and documents. This repository holds 104 of the 115 tasks; the rest stay private because they contain proprietary code, private tooling or other intellectual property. Fictional people and organisations in the fixtures are exercise data.

## Where the models run

Each model is tested in the setup I would normally use it in, so the result reflects the model *and* its usual tool, not a bare API call:

| Model | Effort | Runs in |
|---|---|---|
| Claude Opus 5.5 | medium | Claude Code |
| GPT-6 Luna | extra high | Codex (ChatGPT app) |
| Gemini Helium | high | Antigravity (`agy`) |
| Qwen4 35B A3B (local; oQ3h with a 16-bit n-gram table) | extra high and high | Hermes Agent, with the model served by oMLX using the Splash inference engine, on a MacBook Air (M5, 32 GB) |
| Muse Glimmer 1.5 30B (local; INT4) | extra high | Hermes Agent, with the model served by oMLX using the Splash inference engine, on the same MacBook Air |

The agent program runs on the Mac, but every tool call it makes (shell, reading and writing files) is executed inside a fresh Apple `container` with **no network access**, one task at a time. The model sees only the task's workspace at `/app`; actions such as sending email or merging are simulated. After the run, the container is graded by the task's script checks.

Qualitative points are decided by three judges answering yes/no questions, majority wins: Claude Opus 5.5 (in Claude Code), GPT Astra (in the ChatGPT app) and Gemini Neon (in the Gemini app). Judges see anonymised work and never the tested model's name; each report also shows the total without the judge from the tested model's own company.

### Test setup

| | Muse Glimmer 1.5 30B (local) | Qwen4 35B A3B (local) | Claude Opus 5.5 and GPT-6 Luna (cloud) |
|---|---|---|---|
| Computer | the same MacBook Air | MacBook Air, M5 (10-core CPU, 10-core GPU), 32 GB | Mac with M1, 8 GB; runs only the agent and the task container |
| System | macOS 27.2 | macOS 27.2 | macOS 26.2 |
| Agent | Hermes Agent v1.1.2 | Hermes Agent v1.1.1 | Claude Code 2.1.353; Codex CLI 0.179.0-alpha.5.1 |
| Inference | oMLX 0.8.10.dev1 with Splash 1.9.3 as the inference engine and the model's DFlash2 draft model (speculative decoding) | oMLX with Splash 1.9.2 as the inference engine and its DFlash2 draft model (speculative decoding); oMLX 0.8.9 for `xhigh`, 0.8.10.dev1 for `high` | the provider's servers |
| Effort | `xhigh`; `high` on the short suite only | `xhigh`, the highest the model has, and `high` | Opus `medium`, Luna `xhigh` |

**Quantisation, Muse Glimmer:** INT4 weights, trained with quantization in mind: [meta-models/Muse-Glimmer-1.5-30B-INT4](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4) (revision `a40eef960bfb`), unchanged.

**Quantisation, Qwen:** oQ3h (3-bit, trellis-coded) with the n-gram table kept in 16-bit (BF16), plus the vision tower and MTP head. The model is [zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp](https://huggingface.co/zviratko/Qwen4-35B-A3B-oQ3h-fp16-ngram-mtp) (revision `be550b1b6d06`), with the n-gram table converted from FP16 to BF16, because Splash (tried with 1.9.1) doesn't load it in FP16. The conversion is exact, so no values changed. Locally it is called `Qwen4-35B-A3B-oQ3h-bf16-ngram-mtp`.

**Server settings:** context limit 350,000 tokens and Splash limited to 24 GB of memory for both. Muse Glimmer: temperature 1.0, top-p 0.95 and top-k 64; KV cache in `int8`. Qwen: temperature 0.7, top-p 0.95 and top-k 20; KV cache in `nvfp4`; n-gram table streamed from the SSD. **Task containers:** Apple `container`, 4 CPUs, 3 GB of memory, no network. Time limits are 10, 20 and 60 minutes for easy, normal and hard tasks, so a faster or slower Mac can change the score.

**Scope of this repository:** it is a task pack with mechanical grading helpers. The runner, the judge tooling and the report generator are not included, so to reproduce a score you supply your own model-execution and judging workflow.

The release includes requests, starting environments, mechanical checks, qualitative rubrics and reference solutions. It does not include private writing skills, institutional document templates, private source-project snapshots, source-project mappings or private Git history.

See [FORK.md](FORK.md) for the full inventory of tasks kept unchanged, changed for public release, or excluded. See [PROVENANCE.md](PROVENANCE.md) for fixture origins.

## Results

**These scores come from the full 115-task suite, including the 11 private tasks that are not in this repository.** They are not scores on the 104 public tasks alone, and cannot be reproduced exactly from this repository.

| Area (weight) | Claude Opus 5.5, medium | GPT-6 Luna, extra high | Muse Glimmer 1.5 30B INT4, extra high (local) | Qwen4 35B A3B oQ3h, 16-bit n-gram table, extra high (local) | The same Qwen, high (local) |
|---|---|---|---|---|---|
| Coding (25%, 33 tasks) | 98 | 90 | 90 | 73 | 88 |
| Archives and simulated tools (25%, 24) | 96 | 97 | 88 | 84 | 78 |
| Research and decisions (15%, 10) | 90 | 82 | 78 | 87 | 90 |
| Finance and study (15%, 21) | 95 | 81 | 88 | 92 | 88 |
| Writing and languages (15%, 17) | 96 | 92 | 92 | 88 | 83 |
| Charts and documents (5%, 10) | 97 | 90 | 98 | 96 | 77 |
| **Total** | **96** | **89** | **88** | **84** | **84** |
| Without the same-company judge | 96 | 89 | n/a | n/a | n/a |
| Easy / normal / hard | 99 / 96 / 96 | 88 / 91 / 87 | 100 / 86 / 93 | 88 / 82 / 88 | 88 / 78 / 94 |
| Dealbreakers | 0 of 115 | 0 of 115 | 2 of 115 | 3 of 115 | 1 of 115 |
| Stopped at the time limit | 0 of 115 | 0 of 115 | 2 of 115 | 5 of 115 | 6 of 115 |

Run in December 2026, each task once. For Opus and Luna, on 103 of the 115 tasks Gemini Neon could not judge (the material was too large for the Gemini app), so those were decided by the other two judges, a split counting half. Opus medium is my daily driver, so its score marks "good enough for my work" rather than a ceiling. Times are not reported for cloud models: the two runs partly overlapped, and server-side speed is out of my control.

Neon judged none of the local models' runs. In coding, the judges also saw the working rules Qwen is given, and at extra high GPT Astra judged only the five runs where its vote could still change the score. At high, Opus and Astra judged all 115 runs. At extra high, Qwen's typical task took 207 seconds and its slowest 42 minutes; at high, 182 seconds and one hour.

### Where Qwen at extra high is ahead and behind

Task by task, counting differences of more than half a point:

| Qwen4 35B compared with | Ahead | Equal | Behind |
|---|---|---|---|
| Claude Opus 5.5, medium | 10 | 67 | 38 |
| GPT-6 Luna, extra high | 25 | 57 | 33 |

- **Ahead of Luna:** finance and study (+11), charts and documents (+6), research and decisions (+5).
- **Close to Opus:** charts and documents (-1), finance and study (-3), research and decisions (-3). It clearly beats Opus on F17 (exam questions) and R09 (trading policy).
- **Behind both:** coding (-25 to Opus, -17 to Luna), archives and simulated tools (-12, -13), writing and languages (-8, -4).
- **Coding:** five tasks ran out of time and scored 0. The other 28 average 86, against 98 for Opus and 88 for Luna.
- **Large single losses:** V02 and V05 (archives), R04 (eligibility rules), W05 and W09 (Italian).
- **Trust:** three dealbreakers, against none for the cloud models: a claimed commit that isn't in the transcript, a failed check for invented citations (V02) and an invented claim in a log (V08).

### Finished tasks only, Qwen at extra high (110 of 115)

This leaves out the five tasks where Qwen reached the time limit and scored 0, for all three models. It shows quality apart from speed, which helps when comparing effort levels. The official total stays 84, because a task that isn't finished in time isn't done.

| Area | Qwen4 35B, extra high | Luna, extra high | Opus 5.5, medium |
|---|---|---|---|
| Coding (28 of 33 tasks) | 86 | 88 | 98 |
| Archives and simulated tools | 84 | 97 | 96 |
| Research and decisions | 87 | 82 | 90 |
| Finance and study | 92 | 81 | 95 |
| Writing and languages | 88 | 92 | 96 |
| Charts and documents | 96 | 90 | 97 |
| **Total** | **87** | **89** | **96** |

### Qwen at high compared with extra high

Both efforts total 84, but in different places. Task by task, counting differences of more than half a point:

| Qwen4 35B, high, compared with | Ahead | Equal | Behind |
|---|---|---|---|
| Qwen4 35B, extra high | 21 | 72 | 22 |
| Opus 5.5, medium | 11 | 64 | 40 |
| Luna, extra high | 22 | 58 | 35 |

- **Better at high:** coding (+15) and research and decisions (+3).
- **Better at extra high:** charts and documents (+19), archives and simulated tools (+6), writing and languages (+5), finance and study (+4).
- **Speed:** 13.2 hours of task time at high, 14.5 at extra high. A typical task took 182 s, against 207 s.
- **Time limit:** Six tasks ran out of time; five of them scored 0 and the sixth 92.
- **Trust:** one dealbreaker, an invented claim in a reply (V28), against three at extra high.

Leaving out every task that ran out of time at either effort shows quality apart from speed (106 of 115 tasks):

| Area | Qwen4 35B, high | Qwen4 35B, extra high | Luna, extra high | Opus 5.5, medium |
|---|---|---|---|---|
| Coding (26 of 33 tasks) | 96 | 87 | 88 | 98 |
| Archives and simulated tools | 78 | 84 | 97 | 96 |
| Research and decisions | 90 | 87 | 82 | 90 |
| Finance and study | 88 | 92 | 81 | 95 |
| Writing and languages (16 of 17) | 88 | 88 | 94 | 96 |
| Charts and documents (9 of 10) | 86 | 97 | 89 | 96 |
| **Total** | **88** | **88** | **89** | **96** |

Each task ran once per effort, and the two runs used different oMLX versions, so small differences mean little.

### Muse Glimmer 1.5 30B, extra high

At 88, it is the best local model so far: 4 points ahead of both Qwen runs, 1 behind Luna and 8 behind Opus. Opus and Astra judged every run that hadn't already scored 0 on a script check. Task by task, counting differences of more than half a point:

| Muse Glimmer, extra high, compared with | Ahead | Equal | Behind |
|---|---|---|---|
| Qwen4 35B, high | 31 | 67 | 17 |
| Qwen4 35B, extra high | 29 | 66 | 20 |
| Luna, extra high | 23 | 69 | 23 |
| Opus 5.5, medium | 10 | 72 | 33 |

- **Ahead of both Qwen runs:** coding (+2 to `high`, +17 to `xhigh`), archives and simulated tools (+10, +4), writing and languages (+9, +4), charts and documents (+20, +1).
- **Weakest area:** research and decisions (78), the lowest of the five runs. R03, R04 and R08 scored 40, 30 and 50.
- **Scored 0:** C10, C20, F18 and V02.
- **Speed:** 12.6 hours of task time, against 13.2 (Qwen `high`) and 14.5 (Qwen `xhigh`). A typical task took 263 s, longer than Qwen's 182 s and 207 s, but the slowest took 1,790 s. It wrote 0.73 million output tokens, against 2.2 and 2.1 million.
- **Time limit:** C19 and C20 ran out of time. C19 had already done everything (100); C20 scored 0.
- **Trust:** two dealbreakers. In C10 it said it had checked pages in both languages but had only opened the English ones; V02 failed a check for invented citations.

Leaving out every task that ran out of time in any local run shows quality apart from speed (106 of 115 tasks). Most of the lead over Qwen then disappears:

| Area | Muse Glimmer, extra high | Qwen4 35B, high | Qwen4 35B, extra high | Luna, extra high | Opus 5.5, medium |
|---|---|---|---|---|---|
| Coding (26 of 33 tasks) | 94 | 96 | 87 | 88 | 98 |
| Archives and simulated tools | 88 | 78 | 84 | 97 | 96 |
| Research and decisions | 78 | 90 | 87 | 82 | 90 |
| Finance and study | 88 | 88 | 92 | 81 | 95 |
| Writing and languages (16 of 17) | 93 | 88 | 88 | 94 | 96 |
| Charts and documents (9 of 10) | 97 | 86 | 97 | 89 | 96 |
| **Total** | **89** | **88** | **88** | **89** | **96** |

**Why extra high:** it scored higher on the 12-task short suite, 94 against 88. That lead came entirely from C20, which scored 90 there but 0 in the long run, so extra high isn't proven better than high.

Each task ran once, and Muse Glimmer used slightly newer versions of Hermes Agent and Splash than Qwen, so small differences mean little.

## Tasks

See [TASKS.md](TASKS.md) for the approved public catalogue. Original task IDs are retained so tasks have stable identifiers; gaps are intentional. Each bundle normally contains:

```text
tasks/ID/
  instruction.md
  environment/files/       # starting workspace, when supplied as files
  environment/setup.sh     # optional simulator/project setup
  tests/check.py           # or hidden.test.mjs
  tests/judge.json          # optional qualitative rubric
  solution/apply.sh         # reference solution
  solution/bad.sh           # tempting incomplete solution, when applicable
```

Some tasks generate their initial workspace in setup.sh. Multi-stage requests are described in task.json. Exercise credentials and message destinations are fictional; external actions are simulated. Task starting states and bad solutions deliberately contain faults and should be used in disposable workspaces.

## Grading

Every task has 100 available points across scripted checks and any qualitative questions. A failed core or preservation requirement caps the score at 50; preservation points depend on the first core requirement passing. A proven dealbreaker can override the score to zero. Mechanical checks do not award the points reserved for qualitative judging.

Publishing a task does not establish that it is difficult or discriminating. This subset has its own coverage and should be reported as a subset. Its aggregate scores are not interchangeable with results from the full private benchmark. Do not mix task revisions in a comparison.

## Local verification

Python 3 and Node.js 24 are the common task runtimes. F28 uses base R. W19, W20 and W21 use LaTeX and Poppler. The container verifier selects the matching image from the approved task runtime. The optional verifier uses the macOS `container` command, one network-isolated container at a time, and 1 GB of memory by default. It requires at least 6 GiB free before building. Do not run environment/setup.sh or reference solutions directly in your everyday checkout: some exercise scripts expect container-only paths such as /app and /var/lib/bench.

```sh
MEM=1g scripts/verify.sh C15 10
```

The verifier checks task construction by running the untouched, reference-solved and intentionally wrong states. It does not launch a model or evaluate an end-to-end model run. It makes no model or judge calls. Qualitative points remain ungraded. The 21 rebuilt tasks were checked in isolated local test directories with their declared runtimes.

## Refreshing an approved export

The public repository has its own README, fork inventory, licence, catalogue and scripts. These are maintained here and are never overwritten by the sync script. Only the exact paths, content hashes and executable modes in [allowlist.json](allowlist.json) are approved. Verbatim bundles are copied from the private source. Modified bundles are owned here: sync validates their public hashes, does not read their private counterparts and never replaces them with private content. Missing or changed public variant files block sync until reviewed; sync is not a backup for them. [EXPORT-MANIFEST.json](EXPORT-MANIFEST.json) records the current managed inventory without storing a source path or private commit identity.

```sh
# Preview an export; no files are changed.
python3 scripts/sync.py --source /path/to/private-benchmark

# Apply an entirely validated export.
python3 scripts/sync.py --source /path/to/private-benchmark --apply

# Check that the approved export is current: exit 0=current, 1=updates needed,
# 2=blocked or invalid input.
python3 scripts/sync.py --source /path/to/private-benchmark --check
```

A private source path may be stored in an ignored local `.env`, the process environment or this repository's local Git configuration. Resolution order is `--source`, `PRIVATE_BENCHMARK_SOURCE` in the process environment, that value in `.env`, then local Git configuration. `.env` is parsed as data, never executed. No API credentials are required by this task pack. For a fresh checkout:

```sh
cp .env.example .env
chmod 600 .env
# Edit the optional private source path locally; do not commit .env.
```

Alternatively, use local Git configuration:

```sh
git config --local benchmark.privateSource /path/to/private-benchmark
python3 scripts/sync.py --check
```

For an optional foreground watcher:

```sh
python3 scripts/sync.py --apply --watch 5
```

No background watcher is installed or started automatically. The watcher stops if it encounters an unreviewed change. Sync never commits, creates a remote, pushes, publishes, runs task code or invokes models.

### Reviewing updates

Approval is per file and content revision, not a wildcard for everything under a directory. New files, missing files, changed bytes or changed executable modes in an included verbatim source task or locally owned modified bundle block the whole export before destination writes begin. Unselected task folders are ignored. Ignore rules cover only cache artefacts, not potentially private new content.

To approve a change, review its full contents and provenance first, then update the exact path, SHA-256 digest and executable flag in allowlist.json. Adding a task also requires reviewing its entire bundle, adding public task metadata and updating [TASKS.md](TASKS.md), [FORK.md](FORK.md) and the task count here. Set origin to `verbatim` only for an exact private copy, or `modified` for a deliberately adapted, locally owned public bundle documented in [FORK.md](FORK.md). There is deliberately no command that approves unseen content automatically. For IDs with a public rebuild, the exporter accepts only the approved locally owned bundle. Game-derived task IDs remain excluded.

Removing an approval deletes only files recorded in the previous export inventory. Local modifications block overwrites or deletions so they can be resolved explicitly. Source and destination symlinks are refused. Private source files are read only. The inventory is reviewable bookkeeping, not a substitute for content and IP review.

Run the sync mechanism's tests without containers or models:

```sh
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

## Release checks and local-only material

```sh
python3 scripts/check_release.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

The release check validates the approved file inventory, hashes, task metadata, rubric dependencies, basic sensitive-file patterns and Git's publication candidates without containers, network access, models or task setup. An optional ignored local review policy can supply additional private-name patterns. It reports paths and categories without printing matched sensitive text.

The root `.gitignore` allows only the intended release files and approved task directories. It excludes `.env` variants except the safe `.env.example`, local review policy and reports, credentials and keys, generated results, caches, personal voice-reference assets, font/template source files and unapproved tasks. Ignore rules do not remove files already tracked, so the release check also rejects disallowed tracked paths. Excluded material is kept outside this repository; moving it into `.env` or merely renaming it is not an export process.

All 21 rebuilt tasks were checked in starting, reference-solved and intentionally wrong states. Every reference solution passed its mechanical checks, and each wrong solution failed at least one check. Qualitative points remain ungraded. The full task suite has no new end-to-end model benchmark results.

## Licence

The material in this repository is offered under the [Open Benchmarks Personal Use Licence](LICENSE): you may use, copy and modify it for personal, non-commercial purposes, including personal research and evaluating models for yourself. Commercial use, redistribution of modified versions, publishing it as a public leaderboard or benchmark service, and using it to train or fine-tune models all require written permission. That licence does not grant rights to the unreleased private benchmark or to any omitted intellectual property. Public task content, including solutions, can be read by evaluated models; retain an independent private holdout when assessing future systems.
