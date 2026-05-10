# ⚔️ BATTLE!

A retro arcade-style turn-based battle game built with Streamlit.

## Run locally
```bash
pip install -r requirements.txt
streamlit run battle_game.py
```

## Deploy to Streamlit Community Cloud (free)

1. Push these files to a public GitHub repo (`battle_game.py`, `requirements.txt`).
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Click **New app**, pick your repo, and set the main file to `battle_game.py`.
4. Click **Deploy** — you'll get a public URL like `https://yourname-battle.streamlit.app`.

## Bugs fixed from the original
- `import random` moved to the top of the file.
- Pressing potion with 0 potions no longer falls through into a strong attack.
- Enemy no longer attacks after its HP reaches 0 — the fight ends cleanly.
- Tied final hits go to the player (since they attack first).
- HP can no longer go below 0 visually, and potions can't push HP above 100.
