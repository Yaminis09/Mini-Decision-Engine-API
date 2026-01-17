from rules import HARD_RULES, APPROVAL_RULES

def evaluate_condition(field,operator,value):

    # for rule in HARD_RULES:
    #     print(rule)
    if operator == "==":
       return field == value
    elif operator == "<":
        return field < value
    elif operator == ">":
        return field > value
    elif operator == "!=":
        return field != value
    elif operator == "between":
        return value[0] <= field<= value[1]
    else:
        raise ValueError(f"Unsupported operator: {operator}")

def evaluate_input(attributes: dict):
    score = 0.0
    reasons = []
    rules_triggered = []

    # HARD RULES
    for rules in HARD_RULES:
        value = attributes.get(rules["field"])

        if evaluate_condition(value, rules["operator"], rules["value"]):
            return {
                "decision": "REJECT",
                "score": 0.0,
                "reasons": [rules["reason"]],
                "rules_triggered": [rules["id"]]
            }

    # APPROVAL RULES
    for rules in APPROVAL_RULES:
        value = attributes.get(rules["field"])

        if evaluate_condition(value, rules["operator"], rules["value"]):
            score += rules["weight"]
            reasons.append(rules["reason"])
            rules_triggered.append(rules["id"])

    # FINAL DECISION
    if score >= 0.65:
        decision = "APPROVE"
    elif score >= 0.40:
        decision = "REVIEW"
    else:
        decision = "REJECT"

    return {
        "decision": decision,
        "score": round(score, 2),
        "reasons": reasons,
        "rules_triggered": rules_triggered
    }



# if __name__ == "__main__":
#     test_input = {
#         "age": 29,
#         "nationality": "Indian",
#         "days": 1200,
#         "income": 150000,
#         "kyc_verification": True
#     }

#     print(evaluate_input(test_input))

