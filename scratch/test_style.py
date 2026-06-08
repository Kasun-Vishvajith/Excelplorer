from prompt_toolkit.styles import Style

style_dict = {
    'highlighted': 'fg:#000000 bg:#00ffff bold',
    'highlighted.green': 'fg:#000000 bg:#00ffff bold',
    'highlighted.cyan': 'fg:#000000 bg:#00ffff bold',
}

style = Style.from_dict(style_dict)
print("Style object created successfully!")
# Inspect style properties
print(style.style_rules)
