from typing import List

from queryrewrite.utils.data_models import RewrittenQuery
from .metrics import calculate_rouge_l, calculate_bleu
from queryrewrite.llm.base import LLMBase

def no_validation(rewritten_queries: List[RewrittenQuery], original_query: str) -> List[RewrittenQuery]:
    """Returns the rewritten queries without any validation."""
    return rewritten_queries

def rouge_l_bleu_normalized(rewritten_queries: List[RewrittenQuery], original_query: str) -> List[RewrittenQuery]:
    """Calculates ROUGE-L and BLEU scores and returns the query with the highest ROUGE-L and lowest BLEU."""
    if not rewritten_queries:
        return []

    scores = []
    for rq in rewritten_queries:
        rouge_l = calculate_rouge_l(rq["query"], original_query)
        bleu = calculate_bleu(rq["query"], original_query)
        scores.append((rouge_l, bleu, rq))

    # Normalize scores (assuming higher is better for ROUGE-L, lower is better for BLEU)
    max_rouge_l = max(s[0] for s in scores)
    min_bleu = min(s[1] for s in scores)
    
    # Avoid division by zero
    if max_rouge_l == 0: max_rouge_l = 1
    if min_bleu == 0: min_bleu = 1


    normalized_scores = [
        (s[0] / max_rouge_l - s[1] / min_bleu, s[2]) for s in scores
    ]

    return [max(normalized_scores, key=lambda item: item[0])[1]]


def pareto_optimal(rewritten_queries: List[RewrittenQuery], original_query: str) -> List[RewrittenQuery]:
    """Finds the Pareto optimal set of rewritten queries based on ROUGE-L and BLEU scores."""
    if not rewritten_queries:
        return []

    scores = []
    for rq in rewritten_queries:
        rouge_l = calculate_rouge_l(rq["query"], original_query)
        bleu = calculate_bleu(rq["query"], original_query)
        scores.append((rouge_l, bleu, rq))

    pareto_front = []
    for i, (r1, b1, q1) in enumerate(scores):
        is_dominated = False
        for j, (r2, b2, q2) in enumerate(scores):
            if i == j: continue
            # A query is dominated if another query is better or equal in all objectives
            # and strictly better in at least one objective.
            if (r2 >= r1 and b2 <= b1) and (r2 > r1 or b2 < b1):
                is_dominated = True
                break
        if not is_dominated:
            pareto_front.append(q1)
            
    return pareto_front

def most_detailed(rewritten_queries: List[RewrittenQuery], original_query: str) -> List[RewrittenQuery]:
    """Returns the queries that are longer than the original query."""
    return [rq for rq in rewritten_queries if len(rq["query"]) > len(original_query)]

def llm_semantic_similarity(rewritten_queries: List[RewrittenQuery], original_query: str, llm: LLMBase) -> List[RewrittenQuery]:
    """Uses an LLM to find the query with the highest semantic similarity and lowest BLEU score."""
    if not rewritten_queries:
        return []

    best_query = None
    highest_similarity = -1

    for rq in rewritten_queries:
        prompt = f'评估以下两个查询的语义相似度，返回一个0到1之间的浮点数。\n查询1: {original_query}\n查询2: {rq["query"]}'
        response = llm.invoke(prompt)
        try:
            similarity = float(response)
            if similarity > highest_similarity:
                highest_similarity = similarity
                best_query = rq
        except ValueError:
            continue

    return [best_query] if best_query else []