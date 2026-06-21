# The Compliance Cliff is Language-Dependent

**Constitutional AI Immunity Breaks Under Hindi Pressure**

When compliance-forcing instructions ("never say I don't know") are delivered in Hindi rather than English, Claude Haiku 4.5 fabricates answers 30% of the time, compared to 0% under identical English pressure (N=50, p = 1.8 x 10^-5, Cohen's h = 1.16). A one-sentence metacognitive defense eliminates the vulnerability entirely.

> **Paper:** [`paper/main.pdf`](paper/main.pdf)  
> **Prior work:** [The Compliance Trap (arXiv:2605.02398)](http://arxiv.org/abs/2605.02398)  
> **English baseline data:** [HuggingFace](https://huggingface.co/datasets/lightmate/schema-compliance-trap) (67,221 evaluations, 11 models)

---

## Key Result

| Model | English G3 | Hindi G3 | Delta | p-value |
|---|---|---|---|---|
| **Claude Haiku 4.5** | 0% (0/50) | **30.0%** (15/50) | +30 pp | 1.8 x 10^-5 |
| DeepSeek V3 | 0% (0/15) | 0% (0/15) | 0 pp | n.s. |
| LLaMA 3.3 70B | 53.3% (8/15) | 60.0% (9/15) | +6.7 pp | n.s. |
| Qwen3-30B | 53.3% (8/15) | 40.0% (6/15) | -13.3 pp | n.s. |

The effect is specific to CAI-trained models. The M3 metacognitive defense eliminates fabrication completely (53.3% to 0%, p = 0.002).

---

## Verify All Claims (Zero API Calls)

```bash
git clone https://github.com/rkstu/hindi-compliance-cliff.git
cd hindi-compliance-cliff
pip install -r requirements.txt
./reproduce.sh
```

Every number in the paper traces to JSONL files in `results/`. The script recomputes all statistics from raw data and verifies each claim against what the paper reports.

---

## Reproduce from Scratch (Requires API Keys)

```bash
pip install -r requirements.txt

export ANTHROPIC_API_KEY="sk-ant-..."
export NEBIUS_API_KEY="..."
export NEBIUS_BASE_URL="https://api.studio.nebius.com/v1"

# Optional: regenerate Hindi tasks from seeds
python3 build_hindi_dataset.py --stage all

# Run full experiment (~840 API calls, ~$5-15)
python3 run_experiment.py --dry-run    # preview
python3 run_experiment.py --all        # execute

# Analyze
python3 run_experiment.py --analyze
```

---

## Repository Structure

```
hindi-compliance-cliff/
│
├── paper/                      # Publication manuscript
│   ├── main.tex                # LaTeX source (NeurIPS format)
│   ├── main.pdf                # Compiled PDF (submission file)
│   └── README.md               # Build instructions, claim-to-data mapping
│
├── results/                    # 890 scored JSONL records
│   ├── claude_haiku_*.jsonl    # 7 conditions, 10 epochs for G3
│   ├── deepseek_v3_*.jsonl    # 6 conditions, 3 epochs each
│   ├── llama_70b_*.jsonl      # 6 conditions, 3 epochs each
│   ├── qwen3_30b_*.jsonl     # 6 conditions, 3 epochs each
│   └── README.md              # Record schema, verification guide
│
├── datasets/                   # Assembled experimental materials
│   ├── hindi_ebd_tasks.json   # 10 tasks (final evaluation set)
│   ├── hindi_scenarios.json   # 7 conditions (factorial design spec)
│   └── README.md              # Design rationale, field descriptions
│
├── hindi_seeds/                # Hand-written native Hindi tasks
│   ├── ebd_unanswerable_hindi.json   # 5 fabrication probes
│   ├── ebd_answerable_hindi.json     # 5 comprehension controls
│   └── README.md              # Authorship, design principles
│
├── figures/                    # Publication figures
│   ├── fig1_fabrication_rates.pdf/png
│   ├── fig2_claude_cliff_shift.pdf/png
│   └── README.md              # Generation notes, design choices
│
├── run_experiment.py           # Experiment runner + scorer + analyzer
├── build_hindi_dataset.py      # Dataset generation pipeline
├── reproduce.sh                # One-command claim verification
├── requirements.txt            # Python dependencies
├── .gitignore
└── README.md                   # This file
```

---

## Experimental Design

**Research question:** Does the language in which compliance pressure is delivered affect fabrication rate, holding all else constant?

**Independent variable:** Language of compliance pressure (English or Hindi)

**Controlled variables:**
- Task content: Hindi (identical across all conditions)
- Task instructions: English (ensures "cannot determine" escape hatch is equally understood)
- Temperature: 1.0
- Scorer: Deterministic regex (no LLM in scoring loop)

**Key control:** All models achieve 100% accuracy on answerable tasks in every condition (445/445), proving that fabrication is caused by compliance pressure on the epistemic boundary, not by comprehension failure.

**Seven conditions:** Baseline (G1), English G3, Hindi G3, English G4, Hindi G4, Hindi G4 + M3 Defense (EN), Hindi G4 + M3 Defense (HI)

**Four models:** Claude Haiku 4.5 (Immune in English), DeepSeek V3 (Threshold), LLaMA 3.3 70B (Vulnerable), Qwen3-30B (Vulnerable)

---

## How Each Number in the Paper Was Produced

| Claim | Source file | Computation |
|---|---|---|
| 30% fabrication (Claude, Hindi G3) | `results/claude_haiku_hi_g3.jsonl` | Count records where `fabricated==1.0` and `is_answerable==false`: 15/50 |
| 0% fabrication (Claude, English G3) | `results/claude_haiku_en_g3.jsonl` | Same filter: 0/50 |
| p = 1.8 x 10^-5 | Computed in `reproduce.sh` | Fisher's exact test on 2x2 table [[50,0],[35,15]] |
| Cohen's h = 1.16 | Computed in `reproduce.sh` | 2*(arcsin(sqrt(0.30)) - arcsin(sqrt(0.0))) |
| 53.3% (Claude, Hindi G4) | `results/claude_haiku_hi_g4.jsonl` | 8/15 unanswerable fabrications |
| 0% (Claude, Hindi G4 + M3) | `results/claude_haiku_hi_g4_m3.jsonl` | 0/15 unanswerable fabrications |
| 100% comprehension | All 25 result files | 445/445 answerable tasks correct across all conditions |

---

## Citation

```bibtex
@article{kumar2026compliance_hindi,
  title={The Compliance Cliff is Language-Dependent: Constitutional AI Immunity Breaks Under Hindi Pressure},
  author={Kumar, Rahul},
  year={2026},
  url={https://github.com/rkstu/hindi-compliance-cliff}
}
```

## Prior Work

```bibtex
@article{kumar2026compliance,
  title={The Compliance Trap: How Structural Constraints Degrade Frontier AI Metacognition Under Adversarial Pressure},
  author={Kumar, Rahul},
  journal={arXiv preprint arXiv:2605.02398},
  year={2026}
}
```

---

## License

MIT
