from rouge_score import rouge_scorer
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction

def calculate_rouge_l(candidate: str, reference: str) -> float:
    """Calculates the ROUGE-L F1 score."""
    scorer = rouge_scorer.RougeScorer(["rougeL"], use_stemmer=True)
    scores = scorer.score(reference, candidate)
    return scores["rougeL"].fmeasure

def calculate_bleu(candidate: str, reference: str) -> float:
    """Calculates the BLEU score."""
    reference_tokens = [list(reference)]
    candidate_tokens = list(candidate)
    chencherry = SmoothingFunction()
    return sentence_bleu(reference_tokens, candidate_tokens, smoothing_function=chencherry.method1)
