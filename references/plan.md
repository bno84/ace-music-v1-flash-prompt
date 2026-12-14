# ACE Music V1 Flash plan YAML

Write one YAML mapping. Use the model's trained order for a complete plan.
Keep lyrics and ABC outside it.

```yaml
bpm: 96
caption: "Night drive: muted guitar, dry snare and a soft alto lead."
duration: 180
keyscale: F# minor
language: en
timesignature: 4
```

- Quote captions containing a colon followed by a space. For long captions,
  use `>-` with indented lines. Quote language codes like `"no"` that PyYAML
  would read as booleans.
- Write beats per bar in `timesignature`. The loader converts it to text.
  Use each key once. Order and completeness are conventions. Unknown fields
  do not supply metadata. Missing or unusable captions fall back to the input.
- Give the user bare YAML. The validator also accepts a plan wrapped in
  `<think>` and `</think>`. Pass only the plan, without Markdown fences or ABC.

## Validate offline

Run from the skill directory with Python 3.9+ and PyYAML. Omit the filename
to read stdin. Exit status 0 means the metadata parsed, even with warnings.

```sh
python3 scripts/validate_plan.py plan.yaml
python3 scripts/validate_plan.py --comfy-duration 120 plan.yaml
```

**Automatic plan** requires a finite numeric duration in seconds. Numeric
strings work, booleans fail. With default limits the planner clamps it to
30–600 seconds. A duplicate duration fails if the planner must rewrite it.
Explicit length settings and custom ceilings use different rules.

**ComfyUI supplied plan** uses the node duration. Before parsing, ComfyUI
replaces every line starting with `duration:` or appends one if absent.
Use a block mapping with unindented keys. A blank input requests generation
and supplies no plan to validate.

Both paths use PyYAML safe loading. The validator checks metadata only.
It does not enforce a fixed key or language vocabulary, verify model output
boundaries, or predict musical quality. The BPM warning reflects the upstream
request setting, which is stricter than the plan parser.
