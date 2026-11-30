# Evaluation methodology

20 queries (10 per method), two PDFs, one warm-up per method, alternating run order. Page-level Recall@5 and MRR@5 are based on a single annotated reference page per answerable question (9 per method). They do not verify individual retrieved chunks. The unanswerable tuition-fee question is excluded from retrieval metrics but included in correctness and latency.

Manual binary reference-answer scoring: one point for matching the expected answer, including SE401.6 if a code is volunteered; zero otherwise. This is not a citation-faithfulness metric. Several answers attribute claims to pages that do not support them, notably hybrid CN204.3 (page 8), SE401.6 (pages 14/17), and SE project credits (page 14). Full citation accuracy cannot be measured from page metadata alone.

Basic: 7/9 page hits, MRR 0.7778, 7/10 correct, 1.1706 s mean latency. Hybrid: 9/9 page hits, MRR 0.9167, 10/10 reference answers correct, 1.3042 s mean latency. Both abstain on the tuition question. Small, partly exploratory test set; one run per question per method, no statistical generalization.
