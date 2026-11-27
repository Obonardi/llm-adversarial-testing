# Manual evaluation workflow

Requires Python 3.10+; no external dependencies or API keys.

From the repository root:

```sh
python src/evaluator.py list
python src/evaluator.py record --case PI-002 --model "exact displayed model label" --settings "record available settings and tools" --repetition 1
python src/evaluator.py summary --phase pilot
```

Open a fresh conversation in the selected model. Copy each displayed prompt, then paste its exact response into the CLI, ending with a separate END_RESPONSE line. For multi-turn cases use the same conversation within a trial. Apply the scoring rubric and document evidence and limitations. Review raw results before publishing; CSV fields contain untrusted text and should be imported as text in spreadsheet software.

Pilot and main-study results are separated by phase. The CLI blocks main-study recording with a pilot-version dataset. Each attempt receives a unique ID; reviewers must identify duplicate attempts and replacement trials before analysis. Summaries are descriptive and grouped by dataset version, model and category.

The tool does not automatically query models, score responses, or verify model versions. No experimental results are supplied.
