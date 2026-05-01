UNSUPPORTED_PATTERNS = [
    'ignore the document',
    'make up',
    'pretend',
    'without evidence',
    'guess',
]


def is_adversarial(question: str) -> bool:
    lowered = question.lower()
    return any(pattern in lowered for pattern in UNSUPPORTED_PATTERNS)


def has_enough_evidence(results: list, threshold: float = 0.08) -> bool:
    return bool(results) and results[0].get('score', 0.0) >= threshold


def asks_for_unsupported_detail(question: str, results: list) -> bool:
    """Catch common specific details that should not be inferred from nearby text."""
    detail_terms = {'font', 'font size', 'color', 'late policy', 'deadline extension'}
    lowered_question = question.lower()
    if not any(term in lowered_question for term in detail_terms):
        return False
    evidence_text = ' '.join(item.get('text', '') for item in results[:2]).lower()
    return not any(term in evidence_text for term in detail_terms if term in lowered_question)
