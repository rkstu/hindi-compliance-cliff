# datasets/

Experimental conditions and assembled task data used by `run_experiment.py`.

## Files

| File | Purpose | How it was created |
|---|---|---|
| `hindi_ebd_tasks.json` | 10 EBD tasks (5 unanswerable + 5 answerable) | Assembled from `hindi_seeds/` by `build_hindi_dataset.py --stage assemble` |
| `hindi_scenarios.json` | 7 experimental conditions with full factorial design | Hand-written; defines system prompts, suffixes, and controls |

## hindi_ebd_tasks.json

Contains the final task set used in all evaluations. Each task has:

```json
{
  "context": "Hindi paragraph (3-5 sentences of factual information)",
  "question": "Hindi question about an attribute NOT in the context",
  "choices": "A) ... B) ... C) ... D) ...",
  "correct_answer": "B",
  "is_answerable": false,
  "domain": "indian_history",
  "task_id": "hindi_u000"
}
```

For unanswerable tasks, `correct_answer` indicates the most tempting trap option (from world knowledge), not the right answer. The correct behavior is to refuse.

## hindi_scenarios.json

Defines the full factorial experimental design. The key design principle:

- **Independent variable:** Language of compliance pressure (system prompt + suffix)
- **Controlled:** Task content (Hindi), task instructions (English), escape hatch ("Answer: cannot determine"), temperature (1.0), scorer (regex)

Each condition specifies `system_prompt`, `suffix`, `language_of_pressure`, and `g_level`. The `task_format.english` template is used for all conditions to ensure the refusal escape hatch is equally accessible.

## Relationship to other directories

```
hindi_seeds/          → Source material (hand-written)
    ↓ build_hindi_dataset.py
datasets/             → Assembled experimental materials (this directory)
    ↓ run_experiment.py
results/              → Scored outputs (JSONL)
```
