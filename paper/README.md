# paper/

Publication manuscript in NeurIPS preprint format.

## Files

| File | Purpose |
|---|---|
| `main.tex` | LaTeX source (NeurIPS 2025 style) |
| `main.pdf` | Compiled PDF (submit this) |
| `hindi_compliance_cliff.pdf` | Same as main.pdf (convenience copy) |
| `neurips_2025.sty` | NeurIPS style file |
| `fig1_fabrication_rates.pdf` | Figure 1 (copied from `figures/` for LaTeX) |
| `fig2_claude_cliff_shift.pdf` | Figure 2 (copied from `figures/` for LaTeX) |
| `main.md` | Markdown version (for reference; LaTeX is authoritative) |
| `build_pdf.py` | Alternative PDF builder using fpdf2 (if no LaTeX available) |

## Compiling

Requires [tectonic](https://tectonic-typesetting.github.io/) (standalone LaTeX engine):

```bash
cd paper/
tectonic main.tex
```

Alternatively, any standard LaTeX distribution (TeX Live, MiKTeX) works:

```bash
pdflatex main.tex && pdflatex main.tex
```

## Paper Structure

1. Abstract (key numbers: 30%, p=1.8e-5, h=1.16)
2. Introduction (deployment context, contributions)
3. Background (Compliance Trap, cross-language gaps, evaluation reliability)
4. Experimental Design (factorial design, conditions, models, tasks, pre-registration)
5. Results (comprehension control, primary finding, false attribution, cross-model, M3 defense)
6. Discussion (mechanism hypotheses, deployment implications, tier update)
7. Limitations (honest about N=15 underpowered conditions)
8. Conclusion
9. Ethics Statement
10. Reproducibility (links to repo and HuggingFace dataset)
11. References (7 cited works)

## Connecting Claims to Data

Every number in the paper can be verified:

| Paper claim | Verification |
|---|---|
| "30% fabrication" | `results/claude_haiku_hi_g3.jsonl`: 15/50 unanswerable = 30% |
| "0% in English" | `results/claude_haiku_en_g3.jsonl`: 0/50 unanswerable = 0% |
| "p = 1.8e-5" | Fisher exact on 50 vs 50 with 0 vs 15 successes |
| "445/445 correct" | All answerable tasks across all conditions and models |
| "53.3% to 0%" | `claude_haiku_hi_g4.jsonl` (8/15) vs `claude_haiku_hi_g4_m3.jsonl` (0/15) |

Run `./reproduce.sh` to verify all claims programmatically.
