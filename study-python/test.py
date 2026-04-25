characters = [
    {"name": "marisa", "power": 90},
    {"name": "alice", "power": 80},
    {"name": "alice", "power": 85}
]

for c in characters:
    print(c)


if characters["power"] >= 80:
    print(f"{characters["name"]}のパワーは80以上です。")