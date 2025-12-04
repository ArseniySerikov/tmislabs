network = {
    "Young_investor": {
        "has_age": "under_30",
        "risk_tolerance": "high",
        "goal": "growth",
        "recommends": ["Growth_ETF", "Cryptocurrency", "Tech_stocks"]
    },
    "Middle_age_investor": {
        "has_age": "30-55",
        "risk_tolerance": "medium",
        "goal": "income",
        "recommends": ["Balanced_portfolio", "Dividend_stocks", "Corporate_bonds"]
    },
    "Retiree": {
        "has_age": "55+",
        "risk_tolerance": "low",
        "goal": "preservation",
        "recommends": ["Government_bonds", "Deposit", "T_bills"]
    },

    "Growth_ETF": {
        "risk_level": "high",
        "yields": "growth",
        "suitable_for": "Young_investor"
    },
    "Cryptocurrency": {
        "risk_level": "very_high",
        "yields": "growth",
        "suitable_for": "Young_investor"
    },
    "Tech_stocks": {
        "risk_level": "high",
        "yields": "growth",
        "suitable_for": "Young_investor"
    },
    "Balanced_portfolio": {
        "risk_level": "medium",
        "yields": "income",
        "suitable_for": "Middle_age_investor"
    },
    "Dividend_stocks": {
        "risk_level": "medium",
        "yields": "income",
        "suitable_for": "Middle_age_investor"
    },
    "Corporate_bonds": {
        "risk_level": "medium",
        "yields": "income",
        "suitable_for": "Middle_age_investor"
    },
    "Government_bonds": {
        "risk_level": "low",
        "yields": "preservation",
        "suitable_for": "Retiree"
    },
    "Deposit": {
        "risk_level": "low",
        "yields": "preservation",
        "suitable_for": "Retiree"
    },
    "T_bills": {
        "risk_level": "low",
        "yields": "preservation",
        "suitable_for": "Retiree"
    }
}



def recommend(age):
    if age < 30:
        investor_type = "Young_investor"
    elif age < 55:
        investor_type = "Middle_age_investor"
    else:
        investor_type = "Retiree"

    profile = network[investor_type]

    print(f"Ви належите до типу: {investor_type}")
    print(f"Профіль: толерантність до ризику = {profile['risk_tolerance']}, "
          f"інвестиційна мета = {profile['goal']}")
    print("Рекомендовані інструменти:")

    for instrument in profile["recommends"]:
        details = network[instrument]
        print(f"  • {instrument} (ризик: {details['risk_level']}, "
              f"дає: {details['yields']})")
if __name__ == "__main__":
    print("СЕМАНТИЧНА МЕРЕЖА — 12 вузлів, 4 типи зв’язків\n")
    recommend(25)
    print()
    recommend(45)
    print()
    recommend(65)
