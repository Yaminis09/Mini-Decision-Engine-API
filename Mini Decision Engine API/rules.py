"""
Rejection rules
"""

HARD_RULES = [
    {
        "id": "HR_KYC_Not_done",
        "field": "kyc_verification",
        "operator": "==",
        "value": False,
        "reason": "KYC not done."
    },
    {
        "id": "HR_outside_age_pool",
        "field": "age",
        "operator": "<",
        "value": 21,
        "reason": "Underage"
    },
    {
        "id": "HR_nationality",
        "field": "nationality",
        "operator": "!=",
        "value": "Indian",
        "reason": "Not Indian"
    }
]

APPROVAL_RULES = [

    # AGE RANGE
    {
        "id": "AGE_25_35",
        "field": "age",
        "operator": "between",
        "value": [25, 35],
        "weight": 0.25,
        "reason": "Within prime earning age range"
    },
    {
        "id": "AGE_36_50",
        "field": "age",
        "operator": "between",
        "value": [36, 50],
        "weight": 0.20,
        "reason": "Within stable income age range"
    },
    {
        "id": "AGE_50",
        "field": "age",
        "operator": ">",
        "value": 50,
        "weight": 0.10,
        "reason": "Within high credit risk range"
    },

    # BANK RELATION
    {
        "id": "days_365_1095",
        "field": "days",
        "operator": "between",
        "value": [365, 1095],
        "weight": 0.20,
        "reason": "Established bank relationship"
    },
    {
        "id": "days_1096_1826",
        "field": "days",
        "operator": "between",
        "value": [1096, 1826],
        "weight": 0.25,
        "reason": "Established strong trust"
    },
    {
        "id": "days_1826",
        "field": "days",
        "operator": ">",
        "value": 1826,
        "weight": 0.30,
        "reason": "Established very strong trust"
    },

    # INCOME RANGE
    {
        "id": "income_80k_1l",
        "field": "income",
        "operator": "between",
        "value": [80000, 100000],
        "weight": 0.15,
        "reason": "met minimum income eligibility"
    },
    {
        "id": "income_1l_3l",
        "field": "income",
        "operator": "between",
        "value": [100000, 300000],
        "weight": 0.25,
        "reason": "strong earning"
    },
    {
        "id": "income_3l",
        "field": "income",
        "operator": ">",
        "value": 300000,
        "weight": 0.30,
        "reason": "Very strong repayment capacity"
    }
]

DECISION_THRESHOLDS = {
    "APPROVE": 0.65,
    "REVIEW": 0.40
}