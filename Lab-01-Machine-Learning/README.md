# Lab 1 — Sentiment Analysis Using Traditional Machine Learning

PUSL3205 — Large Language Models and Generative AI

## Objective

Build a sentiment classifier that receives an English review sentence and predicts negative sentiment (`0`) or positive sentiment (`1`). The practical covers text preprocessing, exploration, Bag of Words, Logistic Regression, evaluation, and predictions for additional sentences.

## Notebook and setup

The implementation, saved outputs, confusion-matrix chart, and detailed observations are in [Lab_01_Sentiment_Analysis.ipynb](notebooks/Lab_01_Sentiment_Analysis.ipynb).

1. Open the notebook in Google Colab.
2. Download and extract the Sentiment Labelled Sentences dataset from UCI. [Dataset source](https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences)
3. Upload `amazon_cells_labelled.txt`, `imdb_labelled.txt`, and `yelp_labelled.txt` to the Colab runtime working directory.
4. Run the notebook cells from top to bottom. The code loads the three text files using their filenames.

The notebook uses Python, pandas, scikit-learn, and Matplotlib, together with the standard-library modules `csv`, `re`, and `collections`. For a local Jupyter run, install those three external libraries and place the text files in the notebook's working directory.

## Tasks and implementation

| Task | Implementation and evidence |
|---|---|
| 1. Download and load | Loaded the three tab-separated files, assigned column names, added a source column, and checked row counts, labels, and missing values. |
| 2. Preprocess text | Converted text to lowercase, normalised apostrophes, replaced characters outside English letters, whitespace, and apostrophes, and removed extra whitespace. Displayed original and cleaned text together. |
| 3. Explore reviews | Displayed positive and negative examples and counted frequent words. Filtered common stop words for the frequency comparison while retaining negation words. |
| 4. Split the dataset | Checked empty text, duplicates, and conflicting labels. Removed empty text and duplicates, then used an approximately 80% training and 20% test split with `stratify=y` and `random_state=42`. |
| 5. Create Bag of Words | Used `CountVectorizer` with whitespace tokenisation. Learned the vocabulary using `fit_transform(X_train)` and applied it using `transform(X_test)`. Inspected one review's word counts. |
| 6. Train a model | Trained `LogisticRegression(max_iter=1000)` using the training word counts and sentiment labels. |
| 7. Evaluate | Computed test accuracy, a classification report, and a confusion matrix. |
| 8. Test additional sentences | Applied the same cleaning function and fitted vectorizer to four example sentences and inspected the predictions. |

## Results and evidence

The original dataset contained 3,000 reviews, equally divided between the two labels, with no missing values. Removing two empty cleaned reviews and then 27 duplicate entries left 2,971 reviews. The initial count of 28 repeated entries included one repeated empty string.

| Set | Reviews | Negative | Positive |
|---|---:|---:|---:|
| Training | 2,376 | 1,188 | 1,188 |
| Test | 595 | 298 | 297 |

The training vocabulary contains 4,581 words. The training and test feature matrices have shapes `(2376, 4581)` and `(595, 4581)`.

Test accuracy was **81.18%**, with **483 correct predictions** and **112 incorrect predictions**.

| Sentiment | Precision | Recall | F1 | Test support |
|---|---:|---:|---:|---:|
| Negative | 80.39% | 82.55% | 81.46% | 298 |
| Positive | 82.01% | 79.80% | 80.89% | 297 |

The confusion matrix uses actual labels for rows and predicted labels for columns.

| Actual sentiment | Predicted negative | Predicted positive |
|---|---:|---:|
| Negative | 246 | 52 |
| Positive | 60 | 237 |

The four additional sentences produced the following results. Their intended sentiment is a manual interpretation for this small demonstration.

| Sentence | Intended sentiment | Model prediction |
|---|---|---|
| This phone works perfectly and I love it. | Positive | Positive |
| The food was cold and the service was terrible. | Negative | Negative |
| The sound quality is good. | Positive | Positive |
| The sound quality is not good. | Negative | Positive |

### Supporting evidence images

The following images reproduce saved notebook outputs; the confusion matrix is the original embedded plot. See [evidence provenance](screenshots/README.md) for details.

| Evidence | File |
|---|---|
| Dataset overview | [Output](screenshots/01_dataset_overview.svg) |
| Text preprocessing | [Output](screenshots/02_text_preprocessing.svg) |
| Bag of Words | [Output](screenshots/03_bag_of_words.svg) |
| Classification report | [Output](screenshots/04_classification_report.svg) |
| Confusion matrix | [Original plot](screenshots/05_confusion_matrix.png) |
| New sentence predictions | [Output](screenshots/06_sentiment_predictions.svg) |

## Observations

- Words such as “great” and “good” were frequent in positive reviews. Negative reviews frequently included “not” and “bad”. Topic words appeared in both categories.
- Stop-word filtering was applied to the frequency comparison. The model used the full cleaned reviews, including common words and negation words.
- Cleaning can discard information. The character filter removed digits, so two reviews consisting of “10/10” became empty and were excluded before modelling. This discarded useful rating information.
- The two sentiment classes had similar F1 scores on this test split, with slightly higher recall for negative reviews.
- The model classified both sound-quality examples as positive. Unigram Bag of Words counts individual words without explicitly representing the phrase “not good”, and this example exposed a limitation in handling negation.

## Learning outcomes and reflection

Through this lab, I learned how to build a basic sentiment analysis model using traditional machine learning. I practised loading and combining datasets, cleaning text, exploring word frequencies, and checking for empty and duplicate reviews.

I learned how Bag of Words converts text into numerical features and how Logistic Regression uses these features to predict sentiment. I also understood why the vocabulary should be learned from the training data only. Evaluating the model helped me understand accuracy, precision, recall, F1, and the different errors shown in a confusion matrix.

The model achieved 81.18% test accuracy. Testing additional sentences revealed a limitation when it classified “The sound quality is not good” as positive. This helped me understand how counting individual words can miss relationships between them. I learned the value of inspecting individual predictions alongside overall evaluation scores.

## Sources

- Kotzias, D. (2015). *Sentiment Labelled Sentences*. UCI Machine Learning Repository. [Dataset DOI](https://doi.org/10.24432/C57604)
- Kotzias, D., Denil, M., de Freitas, N. and Smyth, P. (2015). *From Group to Individual Labels Using Deep Features*. KDD. The dataset page identifies this as the associated paper. [Dataset and paper details](https://archive.ics.uci.edu/dataset/331/sentiment%2Blabelled%2Bsentences)
- Scikit-learn. *CountVectorizer*. [Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.CountVectorizer.html)
- Scikit-learn. *LogisticRegression*. [Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.linear_model.LogisticRegression.html)
- Scikit-learn. *classification_report*. [Documentation](https://scikit-learn.org/stable/modules/generated/sklearn.metrics.classification_report.html)
