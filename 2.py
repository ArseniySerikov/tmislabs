facts = {}
rules = [
    lambda: facts.get('age', 0) < 30 and facts.setdefault('investor_type', 'young'),
    lambda: 30 <= facts.get('age', 0) < 55 and facts.setdefault('investor_type', 'middle'),
    lambda: facts.get('age', 0) >= 55 and facts.setdefault('investor_type', 'senior'),

    lambda: facts.get('safety_fund') is False and facts.setdefault('has_safety_net', False),
    lambda: facts.get('safety_fund') is True and facts.setdefault('has_safety_net', True),

    lambda: facts.get('experience') == 'none' and facts.setdefault('experienced', False),
    lambda: facts.get('experience') in ('some', 'high') and facts.setdefault('experienced', True),

    lambda: facts.get('income', 0) > 50000 and facts.setdefault('high_income', True),

    lambda: facts.get('risk') == 'high' and facts.get('investor_type') == 'young' 
            and facts.setdefault('risk_profile', 'aggressive_young'),
    
    lambda: facts.get('risk') == 'high' and facts.get('investor_type') == 'senior'
            and facts.setdefault('risk_profile', 'too_risky_for_age'),

    lambda: facts.get('risk') == 'low' and facts.get('has_safety_net') is False
            and facts.setdefault('risk_profile', 'no_safety_net'),

    lambda: facts.get('risk_profile') == 'aggressive_young' 
            and facts.get('goal') == 'growth' 
            and facts.setdefault('strategy', 'ETF + акції технологічних компаній (агресивний ріст)'),

    lambda: facts.get('risk') == 'high' and facts.get('horizon') == 'short'
            and facts.setdefault('strategy', 'Державні облігації (захист капіталу)'),

    lambda: facts.get('risk_profile') == 'too_risky_for_age'
            and facts.setdefault('strategy', 'ОВГЗ + депозити (консервативно для пенсіонерів)'),

    lambda: facts.get('risk_profile') == 'no_safety_net'
            and facts.setdefault('strategy', 'Спочатку сформуйте подушку безпеки! Потім — депозити'),

    lambda: facts.get('risk') == 'low' and facts.get('horizon') == 'long'
            and facts.setdefault('strategy', 'Індексні фонди та акції (довгостроковий ріст)'),

    lambda: facts.get('risk') == 'medium' and facts.get('goal') == 'income'
            and facts.setdefault('strategy', 'Корпоративні облігації + дивідендні акції'),

    lambda: facts.get('high_income') and facts.get('experienced') is False
            and facts.setdefault('strategy', 'Почніть з ETF, не лізьте в окремі акції'),
]

def forward_chaining(initial_facts):
    global facts
    facts = initial_facts.copy()
    applied_rules = []
    changed = True
    while changed:
        changed = False
        for i, rule in enumerate(rules):
            if i not in applied_rules:
                result = rule()
                if result is not None:
                    changed = True
                    applied_rules.append(i)
    
    return facts, applied_rules

users = [
    {'age': 25, 'risk': 'high', 'horizon': 'long', 'goal': 'growth', 'experience': 'none'},
    {'age': 62, 'risk': 'high', 'horizon': 'short', 'safety_fund': True},
    {'age': 35, 'risk': 'low', 'horizon': 'short', 'safety_fund': False, 'goal': 'preservation'},
    {'age': 45, 'risk': 'medium', 'goal': 'income', 'income': 60000, 'experience': 'some'},
]

for i, user in enumerate(users, 1):
    result, chain = forward_chaining(user)
    print(f"\n=== Користувач {i} ===")
    print("Вхідні дані:", user)
    print("Виведені факти:", {k: v for k, v in result.items() if k not in user})
    print("Рекомендація:", result.get('strategy', 'Не вдалося визначити'))
    print("Застосовано правил:", len(chain))
