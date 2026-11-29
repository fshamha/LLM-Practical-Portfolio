# Model comparison

## First five-epoch runs

| Architecture | Validation loss | Approximate perplexity |
|---|---:|---:|
| 2 layers, 4 heads | 1.8397 | 6.29 |
| 3 layers, 4 heads | 1.7529 | 5.77 |
| 2 layers, 8 heads | 1.8892 | 6.61 |

The first three-layer log was reported during Colab verification. The saved notebook overwrote that log when the training cell ran again. The models used independently sampled validation batches and not all initialization seeds were identical.

## Latest saved checkpoint and extended runs

| Run | Loss | Perplexity |
|---|---:|---:|
| Baseline at epoch 10 (verification log) | 1.5936 | ~4.92 |
| Baseline at epoch 15 (saved 100-batch evaluation) | 1.4679 | 4.3403 |
| Three-layer model after repeated training (saved table) | 1.517231 | 4.559580 |
| V2 subword model (saved 100-batch evaluation) | 3.4133 | 30.3662 |

The three-layer checkpoint stored loss 1.5172305643558501. Do not treat that later result as an equal-budget five-epoch comparison. The baseline plot title still says 10 epochs but the original plotted series contains 15; the comparison plot also uses the repeated three-layer run. Images are extracted unchanged from notebook outputs. Character-level and subword perplexities are not directly comparable.
