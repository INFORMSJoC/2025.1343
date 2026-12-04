# Experimental results

This page reports the experimental results presented in the paper. The
recommendation experiments use one ground-truth item and 100 randomly sampled
negative items per user. Performance is measured with NDCG@10 and HR@10.

`LANE(LLaMA)` uses LLaMA3.1-8B, and `LANE(GPT)` uses GPT-3.5-Turbo. Underlined
values identify the stronger LANE variant for each backbone, dataset, and
metric. Each improvement row compares that value with the corresponding
backbone result.

## Recommendation performance

| Model | Beauty NDCG@10 | Beauty HR@10 | Steam NDCG@10 | Steam HR@10 | ML-1M NDCG@10 | ML-1M HR@10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GRU4Rec | 0.2853 | 0.4422 | 0.5025 | 0.7492 | 0.5277 | 0.7614 |
| LANE(LLaMA)-GRU4Rec | <u>0.3399</u> | <u>0.5002</u> | <u>0.5358</u> | <u>0.7813</u> | <u>0.5676</u> | <u>0.7944</u> |
| LANE(GPT)-GRU4Rec | 0.3238 | 0.4825 | 0.5109 | 0.7598 | 0.5667 | 0.7844 |
| **Improvement** | **19.14%** | **13.12%** | **6.63%** | **4.28%** | **7.56%** | **4.33%** |
| BERT4Rec | 0.2240 | 0.3808 | 0.4770 | 0.7261 | 0.4611 | 0.7151 |
| LANE(LLaMA)-BERT4Rec | <u>0.2921</u> | <u>0.4657</u> | <u>0.5166</u> | <u>0.7678</u> | 0.4871 | 0.7422 |
| LANE(GPT)-BERT4Rec | 0.2734 | 0.4526 | 0.4982 | 0.7495 | <u>0.5111</u> | <u>0.7646</u> |
| **Improvement** | **30.40%** | **22.30%** | **8.30%** | **5.74%** | **10.84%** | **6.92%** |
| SASRec | 0.2831 | 0.4230 | 0.4789 | 0.7280 | 0.5701 | 0.7983 |
| LANE(LLaMA)-SASRec | <u>0.3607</u> | <u>0.5275</u> | 0.5503 | 0.7889 | 0.5764 | 0.8040 |
| LANE(GPT)-SASRec | 0.3511 | 0.5172 | <u>0.5649</u> | <u>0.8030</u> | <u>0.5888</u> | <u>0.8106</u> |
| **Improvement** | **27.41%** | **24.70%** | **17.96%** | **10.30%** | **3.28%** | **1.54%** |
| DiffuRec | 0.2720 | 0.4360 | 0.4285 | 0.6762 | 0.5194 | 0.7619 |
| LANE(LLaMA)-DiffuRec | 0.3153 | 0.4982 | 0.4529 | 0.6876 | 0.5141 | 0.7598 |
| LANE(GPT)-DiffuRec | <u>0.3299</u> | <u>0.4990</u> | <u>0.4536</u> | <u>0.6926</u> | <u>0.5300</u> | <u>0.7710</u> |
| **Improvement** | **21.29%** | **14.45%** | **5.86%** | **2.43%** | **2.04%** | **1.19%** |

LANE improves both metrics for every backbone on all three datasets when the
stronger of the two reported LLM variants is compared with the corresponding
backbone. The largest reported gain is 30.40% in NDCG@10 for BERT4Rec on
Beauty.

## Generation efficiency

The following values are average generation times in seconds. `T1` is the time
for preference generation, and `T2` is the time for explanation generation.

| Model and concurrency | Beauty T1 | Beauty T2 | Steam T1 | Steam T2 | ML-1M T1 | ML-1M T2 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| LLaMA3.1-8B | 8.93 | 32.2 | 6.59 | 37.9 | 5.36 | 27.5 |
| GPT-3.5-Turbo (1 thread) | 4.74 | 15.3 | 6.47 | 14.4 | 6.61 | 19.0 |
| GPT-3.5-Turbo (10 threads) | 0.50 | 1.87 | 0.65 | 1.68 | 0.56 | 1.64 |

LLaMA3.1-8B was evaluated locally on a server with an AMD EPYC 7K62 processor
and one NVIDIA L20 GPU. GPT-3.5-Turbo was accessed through the OpenAI API.

## Generated run artifacts

Training and evaluation commands write local artifacts using the following
layout:

```text
results/<dataset>_<train_dir>/<model>/
```

Depending on the command, each run contains `args.txt`, `log.txt`, a model
checkpoint, and optional `explanation_examples.json`. Generated artifacts are
ignored by Git because checkpoints may be large and generated explanations may
contain third-party model output.
