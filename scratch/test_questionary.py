import questionary

STYLE_CYAN = questionary.Style([
    ('qmark', 'fg:#00ffff bold'),
    ('question', 'bold'),
    ('selected', 'fg:#00ffff bold'),
    ('pointer', 'fg:#00ffff bold'),
    ('highlighted', 'fg:#00ffff bold'),
    ('answer', 'fg:#00ffff bold'),
    # Custom colors
    ('cyan', 'fg:#00ffff'),
    ('green', 'fg:#00ff00'),
    ('yellow', 'fg:#ffff00'),
    ('red', 'fg:#ff0000 bold'),
    ('dim', 'fg:#888888'),
])

columns = [
    {"index": 1, "name": "id", "missing_count": 0, "missing_pct": 0.0},
    {"index": 2, "name": "name", "missing_count": 0, "missing_pct": 0.0},
    {"index": 3, "name": "department", "missing_count": 2, "missing_pct": 15.0},
    {"index": 4, "name": "salary", "missing_count": 1, "missing_pct": 7.5},
]

max_name_len = max(len(col['name']) for col in columns)

choices = []
for col in columns:
    idx = col['index']
    name = col['name']
    missing = col['missing_count']
    pct = col['missing_pct']
    
    # 1. Determine status text and style class
    if pct == 0.0:
        status_text = "Clean (no missing values)"
        status_class = "class:green"
    elif pct <= 10.0:
        status_text = f"Needs cleanup ({missing} missing - {pct:.1f}%)"
        status_class = "class:yellow"
    else:
        status_text = f"Needs cleanup ({missing} missing - {pct:.1f}%)"
        status_class = "class:red"
        
    # 2. Build FormattedText list of tuples
    choice_title = [
        ("class:dim", f"#{idx:<2} | "),
        ("class:cyan", f"{name:<{max_name_len}}"),
        ("class:dim", " | "),
        (status_class, status_text)
    ]
    choices.append({
        "name": choice_title,
        "value": col
    })

choices.append({
    "name": [("class:red", "[Cancel]")],
    "value": None
})

print("Formatted choices:")
for c in choices:
    print(c)
