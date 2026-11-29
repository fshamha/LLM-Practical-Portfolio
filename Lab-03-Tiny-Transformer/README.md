# Lab 03 — Developing a Tiny Transformer Language Model

**Module:** PUSL3205 — Large Language Models and Generative AI

## Objective

Develop a small autoregressive Transformer using TinyStories, train it to predict the next token, evaluate its performance, explore architecture settings and generate stories.

## Dataset and implementation

The character-level baseline uses 1,000 TinyStories (average length 941.64 characters; range 274–4,123), a 75-character vocabulary, a 90/10 token-stream split and batches of 32 sequences of length 64. The model uses token and positional embeddings, masked multi-head attention, feed-forward layers, residual connections and layer normalization. The baseline has 424,267 parameters, two layers, four attention heads and embedding dimension 128. Cross-entropy and AdamW are used for training. The verification run used a Tesla T4 GPU.

| Task | Implementation |
|---|---|
| 1–3 | Explore TinyStories, encode characters and prepare shifted target sequences |
| 4–6 | Build, initialize and train the causal Transformer |
| 7–9 | Plot loss, calculate perplexity and generate stories |
| 10 | Extend training and vary layers and attention heads |
| 11 | Save model parameters, configuration and vocabulary; inspect checkpoint metadata |
| Extension | BPE tokenizer, larger dataset, longer context, decoding experiments and V2 checkpoint |
| Optional | Gradio interface code; launch not verified in latest run |

## Results and evidence

The five-epoch baseline validation loss decreased from 2.3701 to 1.8397. A separate 100-batch evaluation gave 1.8399 and perplexity 6.2960. The first extension reached 1.5936 at epoch ten. Repeating that cell continued the model to epoch 15; the saved 100-batch evaluation gave 1.4679 and perplexity 4.3403.

The first three-layer five-epoch run reported loss 1.7529; a repeated pass produced loss 1.5172, which is the value in the saved comparison table and checkpoint. The eight-head model reached 1.8892. The repeated pass makes the saved table unsuitable as a strict equal-budget comparison. See [model comparison](results/model_comparison.md).

V2 uses 10,000 stories, 2,000 BPE tokens, 128-token context and three layers/four heads. The tokenizer was fitted on the 9,000 training stories after a story-level split. The model has 1,125,456 parameters. Its five-epoch validation loss decreased from 4.4277 to 3.3911; the independent evaluation gave 3.4133 and perplexity 30.3662. Perplexity across different tokenizers is not directly comparable. V3 is a decoding function using V2, not a separately trained model.

- [Notebook with saved execution outputs](notebooks/Lab_03_Tiny_Transformer.ipynb)
- [Dataset histogram](results/01_story_length_distribution.png)
- [Baseline loss curve](results/02_baseline_training_loss.png)
- [Extended training curve](results/03_extended_training_loss.png)
- [Architecture comparison plot](results/04_architecture_comparison.png)
- [V2 training curve](results/05_improved_model_training.png)
- [Training history](results/training_history.csv)
- [Generated stories](results/generated_stories.md)

The graphs are original saved notebook outputs. Some labels reflect the original intended epoch counts rather than the repeated runs. Checkpoint creation is evidenced by saved output; actual checkpoint binaries are not included, and V2 reload was not tested.

## Discussion — What helped improve the model?

- The attention mask helps the model learn to predict the next token without looking ahead at the answer. Residual connections and normalization help the model learn more smoothly as layers are added.
- Training for more epochs helped reduce the loss. The first five-epoch three-layer run also performed better than the baseline, while increasing the number of attention heads did not improve the result. Repeating training improved the three-layer loss further, but that later result is not an equal-epoch comparison.
- Using more stories and subword tokenization in V2 helped the model produce more recognizable words. A longer context gave it more previous text to work with, and gradient clipping helped keep training updates stable. Since several settings were changed together, it is difficult to say which change helped the most.
- Adjusting temperature, top-k, top-p and the repetition penalty gave more control over the generated text. These settings change how the model chooses tokens, rather than how it learns during training.

The generated stories still had grammar mistakes and sometimes lost track of the storyline. This shows that a lower loss does not always mean the model can generate a complete, meaningful story.

## Learning outcomes and reflection

Through this practical, I gained a better understanding of how a Transformer learns to generate text. Starting with character-level tokenization helped me understand how text is converted into numbers and how the model learns to predict the next character. I also learned how attention helps the model use earlier parts of the text without seeing future tokens.

By looking at the training and validation loss, I could see how the model improved over time. Experimenting with different numbers of layers, attention heads and training epochs showed me that making a model more complex does not always lead to better results.

Moving from characters to subword tokens made the generated stories easier to read, although the model still struggled with grammar and keeping the story consistent. Overall, this practical helped me connect the theory of Transformers with a real text generation task and understand why testing different settings and evaluating the actual outputs are important.

## Sources

- [TinyStories dataset](https://huggingface.co/datasets/roneneldan/TinyStories)
- [PyTorch MultiheadAttention documentation](https://pytorch.org/docs/stable/generated/torch.nn.MultiheadAttention.html)
- [Hugging Face Tokenizers documentation](https://huggingface.co/docs/tokenizers/)
- PUSL3205 Lab Sheet 3 — Developing a Tiny Transformer Language Model.

