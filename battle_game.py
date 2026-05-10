import streamlit as st
import random

# ---------- Page setup ----------
st.set_page_config(page_title="BATTLE!", page_icon="⚔️", layout="centered")

# ---------- Retro arcade styling ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap');

.stApp {
    background: #0a0a1a;
    background-image:
        radial-gradient(circle at 20% 10%, rgba(255, 0, 128, 0.15), transparent 40%),
        radial-gradient(circle at 80% 80%, rgba(0, 200, 255, 0.15), transparent 40%);
}

h1, h2, h3 {
    font-family: 'Press Start 2P', monospace !important;
    color: #ffe14d !important;
    text-shadow: 3px 3px 0 #ff0080, 6px 6px 0 #000;
    letter-spacing: 2px;
}

.stApp, .stApp p, .stApp label, .stApp div {
    font-family: 'VT323', monospace;
    color: #e0e0ff;
    font-size: 1.2rem;
}

.stButton > button {
    font-family: 'Press Start 2P', monospace !important;
    font-size: 0.7rem !important;
    background: #ff0080 !important;
    color: #fff !important;
    border: 3px solid #ffe14d !important;
    border-radius: 0 !important;
    padding: 0.8rem 1rem !important;
    box-shadow: 4px 4px 0 #000 !important;
    transition: all 0.1s !important;
    width: 100% !important;
}
.stButton > button:hover {
    background: #ffe14d !important;
    color: #ff0080 !important;
    transform: translate(2px, 2px);
    box-shadow: 2px 2px 0 #000 !important;
}

.stTextInput > div > div > input {
    font-family: 'VT323', monospace !important;
    background: #1a1a2e !important;
    color: #ffe14d !important;
    border: 2px solid #ff0080 !important;
    border-radius: 0 !important;
    font-size: 1.3rem !important;
}

.battle-card {
    background: #1a1a2e;
    border: 3px solid #ffe14d;
    padding: 1rem;
    margin: 0.5rem 0;
    box-shadow: 6px 6px 0 #ff0080;
}

.fighter-name {
    font-family: 'Press Start 2P', monospace;
    font-size: 0.9rem;
    color: #ffe14d;
    margin-bottom: 0.5rem;
}

.hp-text {
    font-family: 'Press Start 2P', monospace;
    font-size: 0.7rem;
    color: #00ff88;
}

.hp-bar {
    font-family: 'VT323', monospace;
    font-size: 1.6rem;
    letter-spacing: 2px;
    line-height: 1;
}

.log-box {
    background: #000;
    border: 2px solid #00ff88;
    padding: 1rem;
    font-family: 'VT323', monospace;
    font-size: 1.2rem;
    color: #00ff88;
    min-height: 200px;
    max-height: 300px;
    overflow-y: auto;
}
.log-box p { margin: 0.2rem 0; color: #00ff88; }

.crit { color: #ff0080 !important; font-weight: bold; }
.heal { color: #00ff88 !important; }
</style>
""", unsafe_allow_html=True)


# ---------- Helpers ----------
def hp_bar(hp, max_hp=100):
    pct = max(0, hp) / max_hp
    filled = int(pct * 10)
    if hp > 60:
        color = "#00ff88"
    elif hp > 30:
        color = "#ffe14d"
    else:
        color = "#ff0080"
    bar = "█" * filled + "░" * (10 - filled)
    return f'<span class="hp-bar" style="color:{color}">[{bar}]</span>'


def add_log(msg, kind="normal"):
    st.session_state.log.append((msg, kind))


def reset_game():
    for key in list(st.session_state.keys()):
        del st.session_state[key]


# ---------- Initialize state ----------
if "phase" not in st.session_state:
    st.session_state.phase = "setup"
    st.session_state.log = []


# ---------- SETUP PHASE ----------
if st.session_state.phase == "setup":
    st.title("⚔️ BATTLE! ⚔️")
    st.markdown("### Create your fighter")

    with st.container():
        player_name = st.text_input("Name your creature", value="Sparkfang")
        attack1 = st.text_input("Weak attack name", value="Scratch")
        attack2 = st.text_input("Medium attack name", value="Slash")
        attack3 = st.text_input("Strong attack name", value="Inferno")
        enemy_name = st.text_input("Name the enemy", value="Shadow Beast")

    if st.button("⚡ START BATTLE ⚡"):
        if not all([player_name.strip(), attack1.strip(), attack2.strip(),
                    attack3.strip(), enemy_name.strip()]):
            st.error("Fill in every field!")
        else:
            st.session_state.player_name = player_name
            st.session_state.attack1 = attack1
            st.session_state.attack2 = attack2
            st.session_state.attack3 = attack3
            st.session_state.enemy_name = enemy_name
            st.session_state.player_hp = 100
            st.session_state.enemy_hp = 100
            st.session_state.potions = 2
            st.session_state.phase = "battle"
            st.session_state.log = [
                (f"⚔️ ROUND START! {player_name} vs {enemy_name}", "normal")
            ]
            st.rerun()


# ---------- BATTLE PHASE ----------
elif st.session_state.phase == "battle":
    st.title("⚔️ BATTLE! ⚔️")

    # Fighter status cards
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"""
        <div class="battle-card">
            <div class="fighter-name">🦖 {st.session_state.player_name}</div>
            {hp_bar(st.session_state.player_hp)}
            <div class="hp-text">{max(0, st.session_state.player_hp)} / 100 HP</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown(f"""
        <div class="battle-card">
            <div class="fighter-name">👹 {st.session_state.enemy_name}</div>
            {hp_bar(st.session_state.enemy_hp)}
            <div class="hp-text">{max(0, st.session_state.enemy_hp)} / 100 HP</div>
        </div>
        """, unsafe_allow_html=True)

    # Battle log
    st.markdown("### 📜 Battle Log")
    log_html = '<div class="log-box">'
    for msg, kind in st.session_state.log[-12:]:
        cls = kind if kind in ("crit", "heal") else ""
        log_html += f'<p class="{cls}">▸ {msg}</p>'
    log_html += '</div>'
    st.markdown(log_html, unsafe_allow_html=True)

    # Action buttons
    st.markdown("### 🎮 Choose your move")
    c1, c2, c3, c4 = st.columns(4)
    move = None
    with c1:
        if st.button(f"1. {st.session_state.attack1}\n(weak)"):
            move = "1"
    with c2:
        if st.button(f"2. {st.session_state.attack2}\n(medium)"):
            move = "2"
    with c3:
        if st.button(f"3. {st.session_state.attack3}\n(strong)"):
            move = "3"
    with c4:
        if st.button(f"4. Potion\n({st.session_state.potions} left)"):
            move = "4"

    # ---------- Resolve a turn ----------
    if move:
        damage = 0
        player_attacked = True

        if move == "4":
            # Potion handling — bug fix: check potions before doing anything
            if st.session_state.potions > 0:
                heal = 10
                st.session_state.player_hp = min(100, st.session_state.player_hp + heal)
                st.session_state.potions -= 1
                add_log(f"🧪 {st.session_state.player_name} drinks a potion! +{heal} HP", "heal")
                player_attacked = False
            else:
                add_log("❌ No potions left! Turn wasted.", "normal")
                player_attacked = False
        elif move == "1":
            damage = random.randint(3, 8)
            attack_name = st.session_state.attack1
        elif move == "2":
            damage = random.randint(8, 15)
            attack_name = st.session_state.attack2
        elif move == "3":
            damage = random.randint(15, 25)
            attack_name = st.session_state.attack3

        # Crit roll (only if attacking)
        if player_attacked and damage > 0:
            crit = random.randint(1, 500)
            if crit == 1:
                damage *= 10
                add_log("💥💥💥 ONE-SHOT KILL! 💥💥💥", "crit")
            elif crit <= 5:
                damage *= 4
                add_log("⚡⚡ CRITICAL HIT! ⚡⚡", "crit")
            elif crit <= 10:
                damage *= 3
                add_log("✨ TRIPLE DAMAGE! ✨", "crit")
            elif crit <= 25:
                damage *= 2
                add_log("🔥 DOUBLE DAMAGE! 🔥", "crit")

            st.session_state.enemy_hp -= damage
            add_log(f"{st.session_state.player_name} uses {attack_name} for {damage} damage!")

        # Bug fix: enemy only attacks if it's still alive
        if st.session_state.enemy_hp > 0:
            enemy_damage = random.randint(5, 15)
            st.session_state.player_hp -= enemy_damage
            add_log(f"{st.session_state.enemy_name} attacks for {enemy_damage} damage!")

        # Check end conditions
        if st.session_state.enemy_hp <= 0 and st.session_state.player_hp <= 0:
            # Player went first, so they win ties
            st.session_state.phase = "win"
        elif st.session_state.enemy_hp <= 0:
            st.session_state.phase = "win"
        elif st.session_state.player_hp <= 0:
            st.session_state.phase = "lose"

        st.rerun()


# ---------- END PHASES ----------
elif st.session_state.phase == "win":
    st.title("🏆 VICTORY! 🏆")
    st.markdown(f"### {st.session_state.player_name} WINS!")
    st.balloons()
    if st.button("🔄 Play Again"):
        reset_game()
        st.rerun()

elif st.session_state.phase == "lose":
    st.title("💀 DEFEAT 💀")
    st.markdown(f"### {st.session_state.enemy_name} WINS...")
    if st.button("🔄 Try Again"):
        reset_game()
        st.rerun()
