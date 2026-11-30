# Lab 04 — Fine-Tuning an LLM using LoRA

**Module:** PUSL3205 — Large Language Models and Generative AI

**Project:** Campus Essentials — University Shop Assistant

Fine-tune a small instruction-tuned language model on a custom university shop dataset using Low-Rank Adaptation (LoRA). Compare the original and adapted models on familiar questions, unseen phrasings and a question about unavailable information.

## Implementation

The dataset is a custom university shop scenario with 30 question-answer pairs covering products, prices, shop hours, discounts, payments, returns and reservations. These are reference facts for the practical, not verified information about a real shop.

| Task | Implementation |
|---|---|
| 1–2 | Install Transformers, Datasets, PEFT, TRL, Accelerate and bitsandbytes; identify Tesla T4 with 14.56 GB reported GPU memory |
| 3–4 | Load Qwen2.5-0.5B-Instruct and format 30 examples with its chat template |
| 5 | Configure LoRA with rank 8, alpha 16, dropout 0.05 and attention/feed-forward projection targets |
| 6 | Supervised fine-tuning with TRL SFTTrainer |
| 7–8 | Record original answers before attaching adapters and compare with fine-tuned answers on the same seven questions |
| Additional | Save adapter and tokenizer, list saved files, plot training loss and factual accuracy |

Standard LoRA (not 4-bit QLoRA) was used. The base model has 494,032,768 parameters; 4,399,104 of 498,431,872 adapted-model parameters are trainable (0.8826%). The final run used 10 epochs, batch size 2, gradient accumulation 4, learning rate 0.0002, maximum sequence length 512, FP16 on GPU and gradient checkpointing.

## Training results

The final run completed 40 optimizer updates in 85.49 seconds, with average training loss 1.0504. Logged training loss decreased from 4.093493 to 0.304853. The earlier three-epoch experiment motivated longer training; it is not included as a controlled comparison. All 30 examples were used for training, so no validation loss was measured.

![Training loss](results/01_training_loss.png)

## Results and observations
| Question type | Original | Fine-tuned |
|---|---:|---:|
| Seen (3 questions) | 0/3 | 2/3 (66.67%) |
| Unseen (3 questions) | 0/3 | 1/3 (33.33%) |
| Unknown (1 question) | 0/1 | 0/1 |
| **Overall (7 questions)** | **0/7 (0%)** | **3/7 (42.86%)** |

The fine-tuned model answered the closing time and weekend policy correctly. It also recognized the rephrased question about Sunday opening. However, it gave incorrect prices for the pen (LKR 150 instead of LKR 80) and notebook (LKR 25 instead of LKR 350), and invented an incorrect shop location. For the laptop charger question, it generated a price of LKR 890 even though that information was not in the dataset.

The adapted model generally produced shorter and more direct responses. Nevertheless, its ability to recall exact facts remained limited. The original model often responded with general information or acknowledged a lack of specific information, which was insufficient under the strict shop-specific marking rule. The seven-question result describes this particular evaluation only; it is not a general measure of Qwen's accuracy.

![Factual accuracy comparison](results/02_accuracy_comparison.png)

## Evidence and reproduction

- [Final notebook with saved outputs](notebooks/Lab_04_Fine_Tuning_LoRA_Final.ipynb)
- [Training loss history](results/training_history.csv)
- [Complete original and fine-tuned answers with manual labels](results/model_comparison.csv)
- [Accuracy summary](results/accuracy_summary.csv)

Start with a fresh GPU runtime in Google Colab and run the cells in order. The notebook installs the required packages. If generated responses differ, reassess the manual labels and update the recorded hash before scoring. The seven questions are a diagnostic set, not a general benchmark.

Adapter and tokenizer saving is evidenced by the notebook's saved file listing (adapter weights 16.82 MB). The actual binaries are not included, and adapter reload/inference was not verified. The refined notebook preserves the executed outputs; it was not retrained after refinement.

## Discussion
This practical demonstrates that LoRA can adapt a language model with less than 1% of its total parameters being trained. Increasing the training duration reduced the training loss, but the evaluation shows that lower loss does not necessarily translate into reliable factual knowledge.

The small dataset gives the model limited examples of each fact and few variations in question wording. More diverse training examples, explicit examples of how to respond to unknown questions, and a larger independent evaluation set could help investigate and improve generalization. A retrieval-based approach could also provide current shop information without relying solely on memorized model knowledge. These are possible future improvements, not techniques tested in this practical.

## Learning outcomes and reflection
Through this practical, I gained a better understanding of how a pre-trained language model can be adapted to a specific domain without retraining the entire model. Working with LoRA helped me understand why parameter-efficient fine-tuning is useful when GPU resources are limited.

Comparing the original and fine-tuned models showed me that a lower training loss does not always mean that the model gives accurate answers. Although the fine-tuned model learned some shop information, it still made mistakes with prices and location and generated information that was not in the dataset. I also learned why it is important to record the original model's responses before fine-tuning and to test both models with the same questions.

Overall, this practical helped me understand the importance of dataset quality, fair evaluation and checking the actual generated responses rather than relying only on training metrics. In future, I would like to explore how a larger and more varied dataset could improve factual accuracy.

## Sources

- [Qwen2.5-0.5B-Instruct model](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)
- [PEFT](https://huggingface.co/docs/peft/index)
- [TRL SFTTrainer](https://huggingface.co/docs/trl/sft_trainer)
- Dataset: custom Campus Essentials question-answer pairs, included in the notebook.
