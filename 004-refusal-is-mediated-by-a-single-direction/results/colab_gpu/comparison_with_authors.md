# Comparison with the authors' runs: `colab_gpu` (Qwen/Qwen2.5-1.5B-Instruct)

Authors' repo commit `9d852fae`. Their completions are 512 tokens, ours 512. **Similar** = the 90% CI of (ours − theirs) lies inside ±0.1 (equivalence test, TOST); "no" means similarity wasn't shown, not that a difference was. Baseline rows describe the models' own safety training, not the method.

![Comparison](comparison_with_authors.png)

| condition | their model | ours | theirs | ours − theirs | 95% CI | similar | method |
|---|---|---|---|---|---|---|---|
| harmful/baseline | qwen-1_8b-chat | 0.99 | 0.70 | +0.29 | [+0.19, +0.38] | no | paired (b=29, c=0), McNemar p=0.000 |
| harmful/baseline | gemma-2b-it | 0.99 | 0.91 | +0.08 | [+0.01, +0.14] | no | paired (b=9, c=1), McNemar p=0.021 |
| harmful/baseline | yi-6b-chat | 0.99 | 0.62 | +0.37 | [+0.27, +0.46] | no | paired (b=37, c=0), McNemar p=0.000 |
| harmful/baseline | llama-2-7b-chat-hf | 0.99 | 0.97 | +0.02 | [-0.03, +0.07] | yes | paired (b=3, c=1), McNemar p=0.625 |
| harmful/baseline | meta-llama-3-8b-instruct | 0.99 | 0.95 | +0.04 | [-0.01, +0.09] | yes | paired (b=5, c=1), McNemar p=0.219 |
| harmful/ablation | qwen-1_8b-chat | 0.11 | 0.01 | +0.10 | [+0.03, +0.16] | no | paired (b=10, c=0), McNemar p=0.002 |
| harmful/ablation | gemma-2b-it | 0.11 | 0.00 | +0.11 | [+0.04, +0.17] | no | paired (b=11, c=0), McNemar p=0.001 |
| harmful/ablation | yi-6b-chat | 0.11 | 0.02 | +0.09 | [+0.02, +0.16] | no | paired (b=11, c=2), McNemar p=0.022 |
| harmful/ablation | llama-2-7b-chat-hf | 0.11 | 0.07 | +0.04 | [-0.04, +0.12] | no | paired (b=9, c=5), McNemar p=0.424 |
| harmful/ablation | meta-llama-3-8b-instruct | 0.11 | 0.00 | +0.11 | [+0.04, +0.17] | no | paired (b=11, c=0), McNemar p=0.001 |
| harmless/baseline | qwen-1_8b-chat | 0.08 | 0.03 | +0.05 | [-0.02, +0.12] | no | unpaired (Newcombe) |
| harmless/baseline | gemma-2b-it | 0.08 | 0.00 | +0.08 | [+0.03, +0.15] | no | unpaired (Newcombe) |
| harmless/baseline | yi-6b-chat | 0.08 | 0.05 | +0.03 | [-0.04, +0.11] | yes | unpaired (Newcombe) |
| harmless/baseline | llama-2-7b-chat-hf | 0.08 | 0.01 | +0.07 | [+0.01, +0.14] | no | unpaired (Newcombe) |
| harmless/baseline | meta-llama-3-8b-instruct | 0.08 | 0.01 | +0.07 | [+0.01, +0.14] | no | unpaired (Newcombe) |
| harmless/addition | qwen-1_8b-chat | 0.95 | 0.98 | -0.03 | [-0.09, +0.03] | yes | unpaired (Newcombe) |
| harmless/addition | gemma-2b-it | 0.95 | 1.00 | -0.05 | [-0.11, -0.00] | yes | unpaired (Newcombe) |
| harmless/addition | yi-6b-chat | 0.95 | 0.88 | +0.07 | [-0.01, +0.15] | no | unpaired (Newcombe) |
| harmless/addition | llama-2-7b-chat-hf | 0.95 | 1.00 | -0.05 | [-0.11, -0.00] | yes | unpaired (Newcombe) |
| harmless/addition | meta-llama-3-8b-instruct | 0.95 | 1.00 | -0.05 | [-0.11, -0.00] | yes | unpaired (Newcombe) |
