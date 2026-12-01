from typing import List, Dict

INTERACTION_RULES = [
    {
        "salts": {"ibuprofen", "acetylsalicylic acid"},
        "severity": "HIGH",
        "title": "AI Drug Interaction Warning",
        "message": (
            "Brufen 400mg (NSAID) + Disprin 300mg (Aspirin) increases GI bleeding/irritation risk. "
            "Advise taking after food or spacing doses."
        ),
    }
]


def evaluate_cart_clinical_safety(cart_items: List[Dict]) -> Dict:
    salts_in_cart = set()
    requires_rx = False

    for item in cart_items:
        if item.get("requires_rx"):
            requires_rx = True
        salt_str = (item.get("salt") or "").lower()
        for keyword in ["ibuprofen", "acetylsalicylic acid", "amoxicillin", "omeprazole"]:
            if keyword in salt_str:
                salts_in_cart.add(keyword)

    warnings = [
        rule for rule in INTERACTION_RULES if rule["salts"].issubset(salts_in_cart)
    ]

    return {
        "requires_rx_verification": requires_rx,
        "interaction_warnings": warnings,
    }