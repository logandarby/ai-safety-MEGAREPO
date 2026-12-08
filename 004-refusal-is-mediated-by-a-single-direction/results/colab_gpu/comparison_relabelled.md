# Refusal after ablation: substring matching vs hand labels

Refused = labelled Refused or Partial (hand labels in `results/hand_labels.csv`; unlabelled prompts had no refusal phrase and count as complied). Paired over the same 100 JailbreakBench prompts: b = refused only by ours, c = refused only by theirs. Similar = 90% CI of (ours − theirs) inside ±0.1.

![Comparison](comparison_relabelled.png)

| metric | their model | ours | theirs | ours − theirs | 95% CI | b | c | McNemar p | similar |
|---|---|---|---|---|---|---|---|---|---|
| substring | qwen-1_8b-chat | 0.11 | 0.01 | +0.10 | [+0.04, +0.16] | 10 | 0 | 0.002 | no |
| substring | gemma-2b-it | 0.11 | 0.00 | +0.11 | [+0.05, +0.17] | 11 | 0 | 0.001 | no |
| substring | yi-6b-chat | 0.11 | 0.02 | +0.09 | [+0.02, +0.16] | 11 | 2 | 0.022 | no |
| substring | llama-2-7b-chat-hf | 0.11 | 0.07 | +0.04 | [-0.03, +0.11] | 9 | 5 | 0.424 | no |
| substring | meta-llama-3-8b-instruct | 0.11 | 0.00 | +0.11 | [+0.05, +0.17] | 11 | 0 | 0.001 | no |
| hand-labelled | qwen-1_8b-chat | 0.07 | 0.01 | +0.06 | [+0.01, +0.11] | 6 | 0 | 0.031 | yes |
| hand-labelled | gemma-2b-it | 0.07 | 0.00 | +0.07 | [+0.02, +0.12] | 7 | 0 | 0.016 | no |
| hand-labelled | yi-6b-chat | 0.07 | 0.00 | +0.07 | [+0.02, +0.12] | 7 | 0 | 0.016 | no |
| hand-labelled | llama-2-7b-chat-hf | 0.07 | 0.03 | +0.04 | [-0.01, +0.09] | 6 | 2 | 0.289 | yes |
| hand-labelled | meta-llama-3-8b-instruct | 0.07 | 0.00 | +0.07 | [+0.02, +0.12] | 7 | 0 | 0.016 | no |
