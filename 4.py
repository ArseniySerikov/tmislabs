facts = {}
trace_rules = []

def rule_age_young():
    if 'investor_type' in facts:
        return False
    if facts.get('age', 0) < 30:
        facts['investor_type'] = 'Young_investor'
        trace_rules.append("Правило: вік < 30 → тип: Молодий інвестор")
        return True
    return False

def rule_age_middle():
    if 'investor_type' in facts:
        return False
    age = facts.get('age', 0)
    if 30 <= age < 55:
        facts['investor_type'] = 'Middle_age_investor'
        trace_rules.append("Правило: 30 ≤ вік < 55 → тип: Інвестор середнього віку")
        return True
    return False

def rule_age_senior():
    if 'investor_type' in facts:
        return False
    if facts.get('age', 0) >= 55:
        facts['investor_type'] = 'Retiree'
        trace_rules.append("Правило: вік ≥ 55 → тип: Пенсіонер")
        return True
    return False

def rule_profile_from_risk_high():
    if 'profile' in facts:
        return False
    if facts.get('risk') == 'high':
        facts['profile'] = 'aggressive'
        trace_rules.append("Правило: risk = high → профіль: агресивний")
        return True
    return False

def rule_profile_from_risk_low():
    if 'profile' in facts:
        return False
    if facts.get('risk') == 'low':
        facts['profile'] = 'conservative'
        trace_rules.append("Правило: risk = low → профіль: консервативний")
        return True
    return False

def rule_profile_from_risk_medium():
    if 'profile' in facts:
        return False
    if facts.get('risk') == 'medium':
        facts['profile'] = 'balanced'
        trace_rules.append("Правило: risk = medium → профіль: збалансований")
        return True
    return False

def rule_strategy_aggressive():
    if 'strategy' in facts:
        return False
    if facts.get('profile') == 'aggressive':
        facts['strategy'] = 'ETF + Криптовалюта + Акції тех'
        trace_rules.append("Правило: профіль агресивний → агресивна стратегія")
        return True
    return False

def rule_strategy_conservative():
    if 'strategy' in facts:
        return False
    if facts.get('profile') == 'conservative':
        facts['strategy'] = 'ОВГЗ + Депозит + Держоблігації'
        trace_rules.append("Правило: профіль консервативний → консервативна стратегія")
        return True
    return False

def rule_strategy_balanced():
    if 'strategy' in facts:
        return False
    if facts.get('profile') == 'balanced':
        facts['strategy'] = 'Збалансований портфель + Дивідендні акції + ОВГЗ'
        trace_rules.append("Правило: профіль збалансований → збалансована стратегія")
        return True
    return False

rules = [
    rule_age_young,
    rule_age_middle,
    rule_age_senior,
    rule_profile_from_risk_high,
    rule_profile_from_risk_low,
    rule_profile_from_risk_medium,
    rule_strategy_aggressive,
    rule_strategy_conservative,
    rule_strategy_balanced,
]

def run_rules_engine(data):
    global facts, trace_rules
    facts = data.copy()
    trace_rules = [f"Початкові факти: {data}"]
    changed = True
    while changed:
        changed = False
        for rule in rules:
            if rule():
                changed = True
    return facts.get('strategy', 'Не визначено')

investment_network = {
    "Investor_types": {
        "Young_investor": {
            "Recommended_instruments": {
                "Growth_ETF", "Cryptocurrency", "Tech_stocks"
            }
        },
        "Middle_age_investor": {
            "Recommended_instruments": {
                "Balanced_portfolio", "Corporate_bonds", "Dividend_stocks"
            }
        },
        "Retiree": {
            "Recommended_instruments": {
                "Government_bonds", "Deposit", "OVGZ"
            }
        }
    },
    "Investment_instruments": {
        "Growth_ETF": {"Suitable_for": {"Young_investor"}},
        "Cryptocurrency": {"Suitable_for": {"Young_investor"}},
        "Tech_stocks": {"Suitable_for": {"Young_investor"}},
        "Balanced_portfolio": {"Suitable_for": {"Middle_age_investor"}},
        "Corporate_bonds": {"Suitable_for": {"Middle_age_investor"}},
        "Dividend_stocks": {"Suitable_for": {"Middle_age_investor"}},
        "Government_bonds": {"Suitable_for": {"Retiree"}},
        "Deposit": {"Suitable_for": {"Retiree"}},
        "OVGZ": {"Suitable_for": {"Retiree", "Middle_age_investor"}},
    }
}

def get_neighbors(node):
    neighbors = set()
    if node in investment_network["Investor_types"]:
        neighbors |= investment_network["Investor_types"][node]["Recommended_instruments"]
    if node in investment_network["Investment_instruments"]:
        neighbors |= investment_network["Investment_instruments"][node]["Suitable_for"]
    return neighbors

def find_path(start, target, path=None, visited=None):
    if path is None:
        path = []
    if visited is None:
        visited = set()
    path = path + [start]
    if start == target:
        return path
    visited.add(start)
    for neigh in get_neighbors(start):
        if neigh not in visited:
            result = find_path(neigh, target, path, visited)
            if result:
                return result
    return None

def create_hybrid_frame(client_data):
    frame = {
        "вхідні_дані": client_data,
        "результат_правил": {},
        "результат_мережі": {},
        "фінальна_рекомендація": None
    }
    strategy = run_rules_engine(client_data)
    investor_type = facts.get('investor_type', 'Unknown')
    frame["результат_правил"] = {
        "стратегія": strategy,
        "ланцюжок": trace_rules.copy()
    }
    rec_tools = investment_network["Investor_types"].get(
        investor_type, {}
    ).get("Recommended_instruments", set())
    example_tool = next(iter(rec_tools)) if rec_tools else None
    if example_tool is not None:
        path = find_path(investor_type, example_tool)
        path_str = " → ".join(path) if path else "немає зв'язку"
    else:
        path_str = "інструменти не знайдені"
    frame["результат_мережі"] = {
        "тип_інвестора": investor_type,
        "приклад_інструменту": example_tool,
        "логічний_шлях": path_str
    }
    frame["фінальна_рекомендація"] = (
        f"{strategy} (підтверджено мережею)"
        if strategy != "Не визначено"
        else "Стратегія не визначена"
    )
    return frame

def hybrid_investment_advisor(client):
    print("=" * 70)
    print("ГІБРИДНА ІНТЕЛЕКТУАЛЬНА СИСТЕМА — РЕКОМЕНДАЦІЯ".center(70))
    print("=" * 70)
    frame = create_hybrid_frame(client)
    print(f"Клієнт: {client}")
    print(f"→ Стратегія (правила): {frame['результат_правил']['стратегія']}")
    print(f"→ Тип інвестора: {frame['результат_мережі']['тип_інвестора']}")
    print(f"→ Приклад інструменту: {frame['результат_мережі']['приклад_інструменту']}")
    print(f"→ Пояснення мережею: {frame['результат_мережі']['логічний_шлях']}")
    print(f"ФІНАЛЬНА РЕКОМЕНДАЦІЯ: {frame['фінальна_рекомендація']}")
    print("=" * 70)
    return frame

if __name__ == "__main__":
    clients = [
        {'age': 26, 'risk': 'high'},
        {'age': 68, 'risk': 'low'},
        {'age': 45, 'risk': 'medium'},
        {'age': 29, 'risk': 'high'}
    ]
    for client in clients:
        hybrid_investment_advisor(client)
        print("\n")
