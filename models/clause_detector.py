def detect_clauses(text):

    clauses = []

    clause_keywords = {
        "Payment Clause": ["payment", "pay", "repay"],
        "Termination Clause": ["terminate", "termination"],
        "Confidentiality Clause": ["confidential", "non-disclosure"],
        "Liability Clause": ["liable", "liability"]
    }

    text = text.lower()

    for clause, keywords in clause_keywords.items():
        for word in keywords:
            if word in text:
                clauses.append(clause)
                break

    return list(set(clauses))
