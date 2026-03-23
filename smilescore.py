import streamlit as st
import random

st.set_page_config(
    page_title="SmileScore!",
    page_icon="😊",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Session state ──────────────────────────────────────────────────────────────
defaults = {
    "page": "home",
    "badge_tab": "earned",
    "lb_tab": "weekly",
    "log_filter": "good",
    "total_pts": 1250,
    "daily_pts": 70,
    "mission_pct": 75,
    "brush_count": 3,
    "nutrition_logged": False,
    "tip_index": 0,
}
for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

def nav(p):
    st.session_state.page = p
    st.rerun()

# ── Data ───────────────────────────────────────────────────────────────────────
GOOD_FOODS = [
    {"meal": "Breakfast", "meal_icon": "☀️", "meal_num": "Meal 1", "name": "Fresh Milk",   "desc": "Strong bones helper! 💪", "icon": "🥛", "pts": 15},
    {"meal": "Lunch",     "meal_icon": "🥗", "meal_num": "Meal 2", "name": "Green Apple",  "desc": "Natural toothbrush! 🍏",  "icon": "🍏", "pts": 10},
    {"meal": "Dinner",    "meal_icon": "🌙", "meal_num": "Meal 3", "name": "Cheese",        "desc": "Shields your teeth! 🛡️", "icon": "🧀", "pts": 25},
    {"meal": "Snacks",    "meal_icon": "🍭", "meal_num": "",        "name": "Water",         "desc": "Zero sugar hero! 💧",    "icon": "💧", "pts": 20},
    {"meal": "Snacks",    "meal_icon": "🍭", "meal_num": "",        "name": "Sticky Candy",  "desc": "Sugar bug alert! 🦠",    "icon": "🍬", "pts": -20},
]
SWEET_FOODS = [
    {"meal": "Breakfast", "meal_icon": "☀️", "meal_num": "Meal 1", "name": "Glazed Donut",    "desc": "Sticky sugar trap! 🍩",   "icon": "🍩", "pts": -25},
    {"meal": "Lunch",     "meal_icon": "🥗", "meal_num": "Meal 2", "name": "Sparkling Soda",  "desc": "Acid + Sugar combo! 🥤",  "icon": "🥤", "pts": -30},
    {"meal": "Snacks",    "meal_icon": "🍭", "meal_num": "",        "name": "Chocolate Bar",   "desc": "Cavity creator! 🍫",      "icon": "🍫", "pts": -20},
    {"meal": "Snacks",    "meal_icon": "🍭", "meal_num": "",        "name": "Sticky Candy",    "desc": "Sugar bug alert! 🦠",     "icon": "🍬", "pts": -20},
]
LEADERBOARD = {
    "weekly":  [("Alex Rivera","1,250 pts","👤"),("Maya Chen","1,120 pts","👩"),("Jordan Smith","980 pts","👨"),("Sam Lee","870 pts","🧑"),("Riley K.","820 pts","👧")],
    "monthly": [("Maya Chen","4,820 pts","👩"),("Alex Rivera","4,650 pts","👤"),("Jordan Smith","4,110 pts","👨"),("Sam Lee","3,990 pts","🧑"),("Riley K.","3,700 pts","👧")],
    "alltime": [("Jordan Smith","18,400 pts","👨"),("Maya Chen","17,230 pts","👩"),("Alex Rivera","15,800 pts","👤"),("Riley K.","14,200 pts","👧"),("Sam Lee","13,600 pts","🧑")],
}
TIPS = [
    "🦷 Brush for at least 2 minutes, twice a day!",
    "💧 Drink water after eating sweets to rinse your teeth.",
    "🧀 Cheese neutralises acid and protects enamel.",
    "🍏 Crunchy veggies and fruits act as natural toothbrushes.",
    "⏰ Wait 30 minutes after eating before brushing.",
    "🥛 Milk and dairy are great for strong teeth!",
    "🚫 Avoid sticky candy — it clings to teeth the longest.",
    "🌊 Fluoride toothpaste strengthens enamel every time you brush.",
]

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Fredoka+One&display=swap');

*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"], [data-testid="stMain"] {
    background: #f0faf5 !important;
    font-family: 'Nunito', sans-serif !important;
}

#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stSidebarNav"], .stDeployButton { display: none !important; }

[data-testid="stMain"] > div { padding: 0 !important; }
[data-testid="block-container"] { padding: 0 !important; max-width: 420px !important; margin: 0 auto !important; }
section[data-testid="stSidebar"] { display: none !important; }

.phone-wrap {
    max-width: 420px; margin: 0 auto;
    background: #f0faf5; min-height: 100vh;
    position: relative; padding-bottom: 80px;
}
.top-nav {
    display: flex; align-items: center; justify-content: space-between;
    padding: 16px 20px 8px; background: #f0faf5;
}
.logo-area { display: flex; align-items: center; gap: 10px; }
.logo-icon {
    width: 40px; height: 40px; border-radius: 50%;
    background: linear-gradient(135deg,#ff6b6b,#ff8e53);
    display: flex; align-items: center; justify-content: center;
    font-size: 20px; box-shadow: 0 3px 10px rgba(255,107,107,.35);
}
.logo-title { font-family:'Fredoka One',cursive; font-size:22px; color:#222; }
.nav-icons { display: flex; gap: 10px; align-items: center; }
.nav-icon-btn {
    width:36px; height:36px; border-radius:50%;
    background:white; display:flex; align-items:center;
    justify-content:center; font-size:16px;
    box-shadow: 0 2px 8px rgba(0,0,0,.1);
}

.treasure-card {
    margin: 10px 16px; border-radius: 20px;
    background: linear-gradient(135deg,#ff6b6b 0%,#ff8e53 40%,#b87fff 100%);
    padding: 22px 24px 18px; position: relative; overflow: hidden;
    box-shadow: 0 6px 20px rgba(255,107,107,.35); color: white;
}
.treasure-card::before {
    content: '★'; position:absolute; right:20px; top:10px;
    font-size:120px; opacity:.15; line-height:1; color:white;
}
.treasure-label { font-size:11px; font-weight:700; letter-spacing:1.5px; opacity:.85; }
.treasure-pts { font-family:'Fredoka One',cursive; font-size:52px; line-height:1; }
.pts-badge {
    display:inline-block; background:rgba(255,220,80,.9);
    color:#7a5000; font-weight:800; font-size:13px;
    padding:3px 10px; border-radius:20px; margin-left:8px;
    vertical-align:middle; position:relative; top:-4px;
}
.level-pill {
    display:inline-flex; align-items:center; gap:6px;
    background:rgba(255,255,255,.25); border-radius:20px;
    padding:6px 14px; font-weight:700; font-size:13px; margin-top:12px;
}

.mission-card {
    margin: 12px 16px; background: white; border-radius: 18px;
    padding: 16px 18px; box-shadow: 0 3px 12px rgba(0,0,0,.07);
}
.mission-header { display: flex; justify-content: space-between; align-items: center; }
.mission-title-row { display: flex; align-items: center; gap: 10px; }
.mission-icon {
    width:38px; height:38px; border-radius:12px;
    background:#e8f9f5; display:flex; align-items:center;
    justify-content:center; font-size:20px;
}
.mission-title { font-weight:800; font-size:15px; color:#222; }
.mission-sub { font-size:11px; font-weight:700; letter-spacing:1px; color:#aaa; }
.mission-pct { font-weight:800; font-size:18px; color:#4ecdc4; }
.progress-bar-bg { background:#f0f0f0; border-radius:10px; height:9px; margin:10px 0; }
.progress-bar-fill { height:9px; border-radius:10px; background:linear-gradient(90deg,#4ecdc4,#56e0d0); }
.mission-tip { font-size:13px; color:#555; display:flex; align-items:flex-start; gap:8px; margin-top:4px; }
.tip-icon { font-size:16px; flex-shrink:0; }
.streak-text { color:#ff6b6b; font-weight:700; }

.section-header {
    padding: 6px 16px 8px;
    font-family:'Fredoka One',cursive; font-size:20px; color:#222;
    display:flex; align-items:center; gap:8px;
}
.quest-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 0 16px; }
.quest-card {
    background:white; border-radius:18px; padding:20px 16px 16px;
    text-align:center; box-shadow: 0 3px 12px rgba(0,0,0,.06);
    cursor:pointer; transition: transform .15s, box-shadow .15s;
}
.quest-card:hover { transform:translateY(-2px); box-shadow:0 6px 18px rgba(0,0,0,.12); }
.quest-card-icon { font-size:32px; margin-bottom:10px; }
.quest-card-label { font-weight:800; font-size:12px; letter-spacing:1px; color:#444; }

.dyk-card {
    margin: 14px 16px; background:white; border-radius:16px;
    border: 2px dashed #ffb3b3; padding:14px 16px;
    display:flex; align-items:center; gap:12px;
}
.dyk-icon {
    width:40px; height:40px; border-radius:50%;
    background:linear-gradient(135deg,#ff6b6b,#ff8e53);
    display:flex; align-items:center; justify-content:center;
    font-size:18px; flex-shrink:0;
}
.dyk-label { font-weight:800; font-size:11px; color:#ff6b6b; letter-spacing:1px; }
.dyk-text { font-size:13px; color:#555; font-style:italic; line-height:1.5; }

.hof-header {
    padding: 6px 16px 8px; display:flex; justify-content:space-between; align-items:center;
}
.hof-title { font-family:'Fredoka One',cursive; font-size:20px; color:#222; }
.hof-link { font-size:12px; font-weight:700; color:#4ecdc4; }
.hof-row {
    margin: 4px 16px; background:white; border-radius:14px;
    padding:12px 16px; display:flex; align-items:center; gap:12px;
    box-shadow: 0 2px 8px rgba(0,0,0,.06);
}
.hof-row.active { background:linear-gradient(135deg,#4ecdc4,#56e0d0); color:white; }
.hof-rank { font-weight:800; font-size:14px; min-width:24px; }
.hof-avatar {
    width:38px; height:38px; border-radius:50%;
    display:flex; align-items:center; justify-content:center;
    font-size:20px; background:rgba(255,255,255,.25);
}
.hof-info { flex:1; }
.hof-name { font-weight:800; font-size:14px; font-style:italic; }
.hof-badge-name { font-size:11px; opacity:.75; }
.hof-pts { font-weight:800; font-size:15px; }
.hof-star { font-size:14px; }

.page-title-bar {
    display:flex; align-items:center; gap:12px;
    padding:16px 20px 10px; background:#f0faf5;
}
.back-btn {
    width:36px; height:36px; border-radius:50%;
    background:white; display:flex; align-items:center;
    justify-content:center; font-size:18px; cursor:pointer;
    box-shadow:0 2px 8px rgba(0,0,0,.1); flex-shrink:0;
}
.page-title { font-family:'Fredoka One',cursive; font-size:22px; color:#222; flex:1; text-align:center; }
.page-title-right { width:36px; }

/* tooth banner */
.tooth-banner {
    margin: 0 16px 12px; border-radius: 16px;
    padding: 14px 18px; display:flex; align-items:center; gap:12px;
    font-weight:800; font-size:14px; color:white;
    box-shadow: 0 4px 14px rgba(0,0,0,.12);
}
.tooth-banner-icon { font-size:28px; flex-shrink:0; }

.log-search {
    margin:8px 16px 12px; background:white; border-radius:30px;
    padding:12px 18px; font-size:14px; color:#aaa;
    display:flex; align-items:center; gap:8px;
    box-shadow:0 2px 8px rgba(0,0,0,.06);
}
.filter-chips { display:flex; gap:8px; margin:0 16px 14px; }
.chip { padding:8px 18px; border-radius:20px; font-size:13px; font-weight:700; cursor:pointer; white-space:nowrap; }
.chip.active { background:#222; color:white; }
.chip.inactive { background:transparent; border:1px solid #ddd; color:#777; }

.meal-section { margin:0 16px 4px; }
.meal-header { display:flex; align-items:center; justify-content:space-between; margin-bottom:8px; }
.meal-header-left { display:flex; align-items:center; gap:8px; }
.meal-icon { font-size:22px; }
.meal-name { font-weight:800; font-size:16px; color:#222; }
.meal-num { font-size:12px; color:#aaa; font-weight:600; }

.food-card {
    background:white; border-radius:16px; padding:12px 14px;
    display:flex; align-items:center; gap:12px; margin-bottom:10px;
    box-shadow:0 2px 10px rgba(0,0,0,.06);
}
.food-card.bad { border: 2px dashed #ffb3b3; }
.food-img {
    width:54px; height:54px; border-radius:12px;
    object-fit:cover; font-size:28px; display:flex; align-items:center;
    justify-content:center; background:#f5f5f5; flex-shrink:0;
}
.food-info { flex:1; }
.food-name { font-weight:800; font-size:14px; color:#222; }
.food-desc { font-size:12px; color:#888; margin-top:2px; }
.pts-bubble { padding:4px 10px; border-radius:20px; font-weight:800; font-size:12px; color:white; flex-shrink:0; }
.pts-pos { background:#4ecdc4; }
.pts-neg { background:#ff6b6b; }
.arrow-btn { font-size:16px; color:#aaa; flex-shrink:0; }

.scan-fab {
    position:fixed; bottom:68px; left:50%; transform:translateX(-50%);
    width:56px; height:56px; border-radius:50%;
    background:linear-gradient(135deg,#ff6b6b,#ff8e53);
    display:flex; align-items:center; justify-content:center;
    font-size:24px; box-shadow:0 4px 16px rgba(255,107,107,.5);
    z-index:998; cursor:pointer;
}

.lb-tabs {
    display:flex; margin:8px 16px 16px; gap:0;
    background:white; border-radius:30px; padding:4px;
    box-shadow:0 2px 8px rgba(0,0,0,.06);
}
.lb-tab { flex:1; padding:8px; border-radius:26px; text-align:center; font-weight:700; font-size:13px; cursor:pointer; color:#888; }
.lb-tab.active { background:#4ecdc4; color:white; }

.champion-card {
    margin:0 16px 16px;
    background:linear-gradient(135deg,#4ecdc4,#2ecc71);
    border-radius:20px; padding:20px; color:white;
    position:relative; overflow:hidden;
    box-shadow:0 6px 20px rgba(46,204,113,.35);
}
.champion-badge {
    display:inline-flex; align-items:center; gap:6px;
    background:rgba(0,0,0,.2); border-radius:20px;
    padding:5px 14px; font-size:12px; font-weight:700; margin-bottom:12px;
}
.champion-name { font-family:'Fredoka One',cursive; font-size:30px; margin-bottom:4px; }
.champion-pts { display:flex; align-items:center; gap:8px; font-size:16px; font-weight:700; }
.champion-avatar {
    position:absolute; right:16px; top:16px; width:80px; height:80px;
    border-radius:50%; background:rgba(255,255,255,.2); overflow:hidden;
    display:flex; align-items:center; justify-content:center; font-size:48px;
    border:3px solid rgba(255,255,255,.5);
}
.trophy-badge {
    position:absolute; bottom:16px; right:16px; width:28px; height:28px;
    border-radius:50%; background:#f1c40f; display:flex; align-items:center;
    justify-content:center; font-size:14px;
}
.view-profile-btn {
    margin-top:14px; background:rgba(0,0,0,.25); border-radius:20px;
    padding:8px 20px; font-weight:700; font-size:13px; display:inline-block; cursor:pointer;
}

.top-performers-label {
    text-align:center; font-size:11px; font-weight:800;
    letter-spacing:2px; color:#aaa; margin:0 16px 10px;
    display:flex; align-items:center; gap:8px;
}
.top-performers-label::before, .top-performers-label::after { content:''; flex:1; height:1px; background:#e8e8e8; }

.performer-row {
    margin:0 16px 10px; background:white; border-radius:16px;
    padding:12px 16px; display:flex; align-items:center; gap:12px;
    box-shadow:0 2px 8px rgba(0,0,0,.06); border-left:5px solid transparent;
}
.performer-row.rank2 { border-left-color:#f1c40f; }
.performer-row.rank3 { border-left-color:#ff6b6b; }
.performer-num { font-weight:800; font-size:18px; min-width:24px; }
.performer-num.gold { color:#f1c40f; }
.performer-num.pink { color:#ff6b6b; }
.performer-avatar { width:44px; height:44px; border-radius:50%; background:#f5f5f5; display:flex; align-items:center; justify-content:center; font-size:24px; }
.performer-info { flex:1; }
.performer-name { font-weight:800; font-size:14px; }
.performer-pts { font-size:12px; color:#4ecdc4; font-weight:700; margin-top:2px; }
.performer-badge { font-size:20px; }

.my-badges-header { display:flex; justify-content:space-between; align-items:center; margin:16px 16px 10px; padding-left:2px; }
.my-badges-title { font-family:'Fredoka One',cursive; font-size:20px; }
.my-badges-link { font-size:12px; font-weight:700; color:#4ecdc4; }
.badge-scroll { display:flex; gap:10px; margin:0 16px; flex-wrap:wrap; }
.badge-mini { background:white; border-radius:16px; padding:14px 12px; text-align:center; width:90px; box-shadow:0 2px 8px rgba(0,0,0,.06); }
.badge-mini-icon { font-size:28px; margin-bottom:6px; }
.badge-mini-name { font-size:10px; font-weight:700; color:#555; }

.tab-toggle { display:flex; margin:8px 16px 16px; background:white; border-radius:30px; padding:4px; box-shadow:0 2px 8px rgba(0,0,0,.06); }
.toggle-btn { flex:1; padding:9px; border-radius:26px; text-align:center; font-weight:700; font-size:13px; cursor:pointer; }
.toggle-btn.active { background:#4ecdc4; color:white; }
.toggle-btn.inactive { color:#888; }

.badge-grid { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:0 16px; }
.badge-card { background:white; border-radius:18px; padding:16px 14px 12px; text-align:center; box-shadow:0 3px 10px rgba(0,0,0,.07); position:relative; }
.badge-card-img { font-size:48px; margin-bottom:8px; }
.badge-card-name { font-weight:800; font-size:13px; color:#333; }
.badge-card-desc { font-size:11px; color:#aaa; margin-top:2px; }
.badge-completed { font-size:11px; font-weight:800; color:#4ecdc4; letter-spacing:.5px; margin-top:4px; }
.badge-check { position:absolute; top:10px; right:10px; width:22px; height:22px; border-radius:50%; background:#4ecdc4; display:flex; align-items:center; justify-content:center; font-size:12px; color:white; font-weight:700; }

.locked-card { background:#f5f5f5; border-radius:18px; padding:16px 14px 12px; text-align:center; border:2px dashed #ddd; position:relative; }
.locked-img { font-size:44px; filter:grayscale(1); opacity:.5; margin-bottom:8px; }
.locked-name { font-weight:800; font-size:13px; color:#999; }
.locked-desc { font-size:11px; color:#bbb; margin-top:2px; }
.lock-overlay { position:absolute; top:14px; right:14px; font-size:16px; opacity:.5; }
.progress-label { font-size:11px; font-weight:700; color:#4ecdc4; margin-top:6px; }
.mini-progress { background:#e8e8e8; border-radius:6px; height:5px; margin:6px 0 4px; }
.mini-progress-fill { height:5px; border-radius:6px; }

.secret-badges { margin:20px 16px 0; }
.secret-badges-title { font-family:'Fredoka One',cursive; font-size:20px; margin-bottom:12px; }
.secret-badge-card { background:#f8f8f8; border-radius:18px; padding:20px 14px; text-align:center; border:2px dashed #ddd; }
.secret-badge-icon { font-size:36px; margin-bottom:8px; }
.secret-badge-label { font-size:12px; font-weight:700; letter-spacing:1px; color:#bbb; }

.profile-bg { background:linear-gradient(180deg,#e8f9f5 0%,#f0faf5 60%); padding:20px 16px 16px; text-align:center; }
.profile-avatar-wrap { position:relative; display:inline-block; margin-bottom:12px; }
.profile-avatar { width:100px; height:100px; border-radius:50%; background:linear-gradient(135deg,#e0f8f0,#b8f0e0); display:flex; align-items:center; justify-content:center; font-size:56px; border:4px solid white; box-shadow:0 4px 16px rgba(0,0,0,.1); }
.profile-star { position:absolute; bottom:4px; right:4px; width:28px; height:28px; border-radius:50%; background:#f1c40f; display:flex; align-items:center; justify-content:center; font-size:14px; }
.profile-name { font-family:'Fredoka One',cursive; font-size:24px; color:#222; }
.profile-smiles-pill { display:inline-block; background:#4ecdc4; color:white; font-weight:700; font-size:14px; padding:7px 22px; border-radius:25px; margin:8px 0; }
.profile-rank-pill { display:inline-block; background:white; border:2px solid #ffb3c6; color:#ff6b6b; font-weight:700; font-size:13px; padding:5px 16px; border-radius:20px; margin-top:4px; }

.stats-row { display:flex; gap:12px; margin:12px 16px; }
.stat-card { flex:1; background:white; border-radius:16px; padding:16px 14px; text-align:center; box-shadow:0 2px 10px rgba(0,0,0,.06); }
.stat-icon { font-size:28px; margin-bottom:6px; }
.stat-value { font-family:'Fredoka One',cursive; font-size:28px; color:#222; }
.stat-label { font-size:11px; font-weight:700; letter-spacing:.5px; color:#aaa; margin-top:2px; }

.badges-strip { display:flex; gap:8px; margin:0 16px; flex-wrap:nowrap; overflow-x:auto; padding-bottom:4px; }
.badge-strip-item { text-align:center; flex-shrink:0; width:70px; }
.badge-strip-icon { width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-size:26px; margin:0 auto 4px; }
.badge-strip-name { font-size:10px; font-weight:700; color:#777; }

.settings-section { margin:16px 16px 0; }
.settings-label { font-size:11px; font-weight:800; letter-spacing:1.5px; color:#aaa; margin-bottom:8px; }
.settings-row { background:white; border-radius:16px; padding:14px 16px; display:flex; align-items:center; gap:12px; margin-bottom:8px; box-shadow:0 2px 8px rgba(0,0,0,.06); }
.settings-row-icon { width:36px; height:36px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:18px; flex-shrink:0; }
.settings-row-text { flex:1; font-weight:700; font-size:14px; }
.settings-row-right { color:#ccc; font-size:16px; }
.dot-badge { width:10px; height:10px; border-radius:50%; background:#ff6b6b; margin-right:4px; }

.signout-btn { margin:16px 16px 0; background:white; border-radius:16px; padding:14px; text-align:center; font-weight:800; color:#ff6b6b; border:2px dashed #ffb3b3; cursor:pointer; font-size:15px; box-shadow:0 2px 8px rgba(0,0,0,.04); }

.yummy-title { font-family:'Fredoka One',cursive; font-size:22px; color:#4ecdc4; }
.scan-wrapper { margin:16px; border-radius:20px; overflow:hidden; position:relative; background:#222; min-height:200px; display:flex; align-items:center; justify-content:center; font-size:80px; }
.scanned-badge { position:absolute; top:12px; right:12px; background:#f1c40f; color:#7a5000; font-weight:800; font-size:12px; padding:5px 14px; border-radius:20px; }

.nutrition-scorecard { margin:12px 16px; background:#f1c40f; border-radius:18px; padding:16px; }
.scorecard-title { font-weight:800; font-size:14px; color:#7a5000; margin-bottom:12px; }
.scorecard-grid { display:flex; gap:10px; }
.scorecard-item { flex:1; background:white; border-radius:12px; padding:10px 8px; text-align:center; }
.scorecard-item-label { font-size:10px; font-weight:700; letter-spacing:.5px; color:#aaa; }
.scorecard-item-value { font-weight:800; font-size:16px; margin-top:4px; }
.score-cal { color:#4ecdc4; }
.score-sugar { color:#ff6b6b; }
.score-crunch { color:#4ecdc4; }

.points-earned-card { margin:12px 16px; border-radius:18px; padding:20px 18px; background:linear-gradient(135deg,#ff6b6b,#f1c40f); color:white; text-align:center; }
.pe-label { font-size:12px; font-weight:700; letter-spacing:1px; opacity:.9; }
.pe-pts { font-family:'Fredoka One',cursive; font-size:48px; }
.pe-name { font-family:'Fredoka One',cursive; font-size:28px; }
.pe-progress { background:rgba(255,255,255,.3); height:8px; border-radius:8px; margin:12px 0 8px; }
.pe-progress-fill { background:white; height:8px; border-radius:8px; }
.pe-sub { font-size:12px; opacity:.85; }

.tip-card { margin:12px 16px; background:#e8f9f5; border-radius:16px; padding:14px 16px; display:flex; align-items:flex-start; gap:10px; }
.tip-card-icon { font-size:24px; flex-shrink:0; }
.tip-card-text { font-size:13px; color:#555; line-height:1.5; }
.tip-card-text strong { color:#4ecdc4; }

.cta-btn-green { margin:8px 16px; background:#4ecdc4; border-radius:30px; padding:16px; text-align:center; font-weight:800; font-size:15px; color:white; cursor:pointer; box-shadow:0 4px 14px rgba(78,205,196,.4); }
.cta-btn-outline { margin:8px 16px 12px; background:white; border-radius:30px; padding:14px; text-align:center; font-weight:800; font-size:15px; color:#4ecdc4; cursor:pointer; border:2px solid #4ecdc4; }

.cam-wrapper { margin:16px; border-radius:22px; overflow:hidden; background:linear-gradient(135deg,#e8f9f5,#c8f0e8); min-height:260px; display:flex; align-items:center; justify-content:center; position:relative; }
.cam-crosshair { position:absolute; top:12px; left:12px; width:28px; height:28px; border-top:3px solid #4ecdc4; border-left:3px solid #4ecdc4; border-radius:4px 0 0 0; }
.cam-crosshair.tr { top:12px; left:auto; right:12px; border-top:3px solid #5b8fff; border-left:none; border-right:3px solid #5b8fff; border-radius:0 4px 0 0; }
.cam-crosshair.bl { top:auto; bottom:12px; left:12px; border-top:none; border-left:none; border-bottom:3px solid #ff6b6b; border-left:3px solid #ff6b6b; border-radius:0 0 0 4px; }
.cam-crosshair.br { top:auto; bottom:12px; left:auto; right:12px; border-top:none; border-left:none; border-bottom:3px solid #f1c40f; border-right:3px solid #f1c40f; border-radius:0 0 4px 0; }
.cam-heart { width:100px; height:100px; border-radius:50%; background:linear-gradient(135deg,#ff6b6b,#ff8e53); display:flex; align-items:center; justify-content:center; font-size:48px; box-shadow:0 8px 24px rgba(255,107,107,.4); }
.cam-shutter { position:absolute; bottom:16px; left:50%; transform:translateX(-50%); width:50px; height:50px; border-radius:50%; background:#4ecdc4; display:flex; align-items:center; justify-content:center; font-size:22px; box-shadow:0 4px 12px rgba(78,205,196,.5); cursor:pointer; }
.ai-pill { display:inline-flex; align-items:center; gap:8px; background:#e8f9f5; border-radius:30px; padding:8px 18px; font-size:13px; font-weight:700; color:#4ecdc4; margin:8px 0; }
.cam-headline { font-family:'Fredoka One',cursive; font-size:22px; color:#222; }
.cam-sub { font-size:14px; color:#888; }

/* hide streamlit button chrome for nav */
.stButton > button {
    background:transparent !important; border:none !important;
    padding:0 !important; box-shadow:none !important;
    height:auto !important; width:100% !important;
}
</style>
""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# HOME PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_home():
    pts = st.session_state.total_pts
    pct = st.session_state.mission_pct
    brush = st.session_state.brush_count
    tip = TIPS[st.session_state.tip_index % len(TIPS)]

    st.markdown(f"""
    <div class="phone-wrap">
      <div class="top-nav">
        <div class="logo-area">
          <div class="logo-icon">😊</div>
          <span class="logo-title">SmileScore!</span>
        </div>
        <div class="nav-icons">
          <div class="nav-icon-btn">🔔</div>
          <div class="nav-icon-btn">👤</div>
        </div>
      </div>

      <div class="treasure-card">
        <div class="treasure-label">MY TREASURE</div>
        <div class="treasure-pts">{pts:,} <span class="pts-badge">PTS</span></div>
        <div class="level-pill">🚀 LEVEL 4 SMILE HERO</div>
      </div>

      <div class="mission-card">
        <div class="mission-header">
          <div class="mission-title-row">
            <div class="mission-icon">✏️</div>
            <div>
              <div class="mission-title">Daily Mission</div>
              <div class="mission-sub">TOOTH BRUSHING ({brush}/4)</div>
            </div>
          </div>
          <div class="mission-pct">{pct}%</div>
        </div>
        <div class="progress-bar-bg">
          <div class="progress-bar-fill" style="width:{pct}%"></div>
        </div>
        <div class="mission-tip">
          <span class="tip-icon">🏆</span>
          <span>{"Almost there! One more brush for your" if pct < 100 else "Mission complete! Amazing work!"} <span class="streak-text">{"Daily Streak Bonus!" if pct < 100 else "🎉 Streak Bonus earned!"}</span></span>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Interactive buttons on home
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🦷 +Brush", use_container_width=True, key="brush_btn"):
            if st.session_state.brush_count < 4:
                st.session_state.brush_count += 1
                st.session_state.mission_pct = min(100, int(st.session_state.brush_count / 4 * 100))
                st.session_state.total_pts += 50
            st.rerun()
    with col2:
        if st.button("🍫 Ate Sugar", use_container_width=True, key="sugar_btn"):
            st.session_state.total_pts = max(0, st.session_state.total_pts - 20)
            st.rerun()

    st.markdown(f"""
    <div class="phone-wrap" style="background:transparent;">
      <div class="section-header">Next Quest ✨</div>
      <div class="quest-grid">
        <div class="quest-card"><div class="quest-card-icon">🍴</div><div class="quest-card-label">YUMMY LOG</div></div>
        <div class="quest-card"><div class="quest-card-icon">✅</div><div class="quest-card-label">GOOD HABIT</div></div>
        <div class="quest-card"><div class="quest-card-icon">📷</div><div class="quest-card-label">SMILE CAM</div></div>
        <div class="quest-card"><div class="quest-card-icon">📅</div><div class="quest-card-label">CALENDAR</div></div>
      </div>

      <div class="dyk-card">
        <div class="dyk-icon">💡</div>
        <div>
          <div class="dyk-label">DID YOU KNOW?</div>
          <div class="dyk-text">{tip}</div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("💡 New Tip", use_container_width=True, key="tip_btn"):
        st.session_state.tip_index += 1
        st.rerun()

    st.markdown(f"""
    <div class="phone-wrap" style="background:transparent;">
      <div class="hof-header">
        <span class="hof-title">Hall of Fame</span>
        <span class="hof-link">ALL HEROES ›</span>
      </div>
      <div class="hof-row active">
        <div class="hof-rank">#4</div>
        <div class="hof-avatar">👤</div>
        <div class="hof-info">
          <div class="hof-name">Alex (You)</div>
          <div class="hof-badge-name">Super Scrubber</div>
        </div>
        <div class="hof-pts">{pts:,}</div>
        <div class="hof-star">⭐</div>
      </div>
      <div class="hof-row" style="margin-top:6px;">
        <div class="hof-rank" style="color:#aaa">#3</div>
        <div class="hof-avatar" style="background:#f5f5f5">👤</div>
        <div class="hof-info">
          <div class="hof-name" style="font-style:normal;color:#333">Jordan M.</div>
          <div class="hof-badge-name">Brush Pro</div>
        </div>
        <div class="hof-pts" style="color:#aaa">1,420</div>
        <div class="hof-star" style="color:#ddd">☆</div>
      </div>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# LOG PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_log():
    filt = st.session_state.log_filter
    foods = GOOD_FOODS if filt == "good" else SWEET_FOODS

    # tooth banner config
    if filt == "good":
        banner_bg = "linear-gradient(135deg,#4ecdc4,#2ecc71)"
        banner_icon = "🦷✨"
        banner_text = "Your Smile is Sparkling!"
    else:
        banner_bg = "linear-gradient(135deg,#ff6b6b,#ff8e53)"
        banner_icon = "🍬⚠️"
        banner_text = "Sugar Overload! Brush soon!"

    good_cls = "active" if filt == "good" else "inactive"
    sweet_cls = "active" if filt == "sweet" else "inactive"

    # build meal sections html
    meals_seen = {}
    for f in foods:
        meals_seen.setdefault(f["meal"], []).append(f)

    meals_html = ""
    for meal_name, items in meals_seen.items():
        mi = items[0]["meal_icon"]
        mn = items[0]["meal_num"]
        cards_html = ""
        for f in items:
            pts_cls = "pts-pos" if f["pts"] > 0 else "pts-neg"
            pts_str = f"+{f['pts']}" if f["pts"] > 0 else str(f["pts"])
            bad_cls = " bad" if f["pts"] < 0 else ""
            cards_html += f"""
            <div class="food-card{bad_cls}">
              <div class="food-img">{f["icon"]}</div>
              <div class="food-info">
                <div class="food-name">{f["name"]}</div>
                <div class="food-desc">{f["desc"]}</div>
              </div>
              <div class="pts-bubble {pts_cls}">{pts_str}</div>
              <div class="arrow-btn">›</div>
            </div>"""
        meals_html += f"""
        <div class="meal-section">
          <div class="meal-header">
            <div class="meal-header-left">
              <span class="meal-icon">{mi}</span>
              <span class="meal-name">{meal_name}</span>
            </div>
            <span class="meal-num">{mn}</span>
          </div>
          {cards_html}
        </div>"""

    st.markdown(f"""
    <div class="phone-wrap">
      <div class="page-title-bar">
        <div class="back-btn">←</div>
        <div class="page-title">Log Food 🍎</div>
        <div class="page-title-right" style="background:white;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:18px;box-shadow:0 2px 8px rgba(0,0,0,.1)">📅</div>
      </div>

      <div class="log-search">🔍 <span>Search for yummy things...</span></div>

      <div class="tooth-banner" style="background:{banner_bg}">
        <div class="tooth-banner-icon">{banner_icon}</div>
        <span>{banner_text}</span>
      </div>

      <div class="filter-chips">
        <div class="chip {good_cls}">🥦 Good for Teeth</div>
        <div class="chip {sweet_cls}">🍬 Sweet Treats</div>
      </div>

      {meals_html}

      <div class="scan-fab">📷</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🥦 Good for Teeth", use_container_width=True, key="good_filter"):
            st.session_state.log_filter = "good"
            st.rerun()
    with col2:
        if st.button("🍬 Sweet Treats", use_container_width=True, key="sweet_filter"):
            st.session_state.log_filter = "sweet"
            st.rerun()


# ═══════════════════════════════════════════════════════════════════════════════
# LEADERBOARD PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_leaderboard():
    tab = st.session_state.lb_tab
    data = LEADERBOARD[tab]
    champ = data[0]
    rest = data[1:3]

    weekly_cls  = "active" if tab == "weekly"  else ""
    monthly_cls = "active" if tab == "monthly" else ""
    alltime_cls = "active" if tab == "alltime" else ""

    period_label = {"weekly": "CHAMPION OF THE WEEK", "monthly": "CHAMPION OF THE MONTH", "alltime": "ALL-TIME CHAMPION"}[tab]

    performer_html = ""
    rank_classes = ["rank2", "rank3"]
    num_classes = ["gold", "pink"]
    badges = ["✅", "⭐"]
    for i, (name, pts, avatar) in enumerate(rest):
        performer_html += f"""
        <div class="performer-row {rank_classes[i]}">
          <div class="performer-num {num_classes[i]}">{i+2}</div>
          <div class="performer-avatar">{avatar}</div>
          <div class="performer-info">
            <div class="performer-name">{name}</div>
            <div class="performer-pts">⭐ {pts}</div>
          </div>
          <div class="performer-badge">{badges[i]}</div>
        </div>"""

    st.markdown(f"""
    <div class="phone-wrap">
      <div class="page-title-bar">
        <div class="back-btn">←</div>
        <div class="page-title">🏆 Leaderboard 🏆</div>
        <div class="page-title-right" style="font-size:20px;text-align:center">⬆</div>
      </div>

      <div class="lb-tabs">
        <div class="lb-tab {weekly_cls}">WEEKLY</div>
        <div class="lb-tab {monthly_cls}">MONTHLY</div>
        <div class="lb-tab {alltime_cls}">ALL-TIME</div>
      </div>

      <div style="margin:0 16px 8px;font-family:'Fredoka One',cursive;font-size:17px;">👑 Tooth Friendly Hero</div>

      <div class="champion-card">
        <div class="champion-badge">🏅 {period_label}</div>
        <div class="champion-avatar">{champ[2]}</div>
        <div class="champion-name">{champ[0]}</div>
        <div class="champion-pts">⭐ {champ[1]}</div>
        <div class="view-profile-btn">View Profile</div>
        <div class="trophy-badge">🏆</div>
      </div>

      <div class="top-performers-label">TOP PERFORMERS</div>

      {performer_html}

      <div class="my-badges-header">
        <span class="my-badges-title">🥉 My Badges</span>
        <span class="my-badges-link">VIEW ALL</span>
      </div>
      <div class="badge-scroll">
        <div class="badge-mini"><div class="badge-mini-icon">🌿</div><div class="badge-mini-name">Sugar Smart</div></div>
        <div class="badge-mini"><div class="badge-mini-icon">🍽️</div><div class="badge-mini-name">Healthy Snack Hero</div></div>
        <div class="badge-mini"><div class="badge-mini-icon">💧</div><div class="badge-mini-name">Hydration Master</div></div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("📅 Weekly", use_container_width=True, key="lb_weekly"):
            st.session_state.lb_tab = "weekly"; st.rerun()
    with c2:
        if st.button("📆 Monthly", use_container_width=True, key="lb_monthly"):
            st.session_state.lb_tab = "monthly"; st.rerun()
    with c3:
        if st.button("🏅 All-Time", use_container_width=True, key="lb_alltime"):
            st.session_state.lb_tab = "alltime"; st.rerun()


# ═══════════════════════════════════════════════════════════════════════════════
# BADGES PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_badges():
    tab = st.session_state.badge_tab
    earned_cls = "active" if tab == "earned" else "inactive"
    locked_cls = "active" if tab == "locked" else "inactive"

    if tab == "earned":
        content = """
        <div class="badge-grid">
          <div class="badge-card">
            <div class="badge-check">✓</div>
            <div class="badge-card-img">🚫🍬</div>
            <div class="badge-card-name">Sugar Smart</div>
            <div class="badge-card-desc">Lower sugar intake</div>
            <div class="badge-completed">COMPLETED</div>
          </div>
          <div class="badge-card">
            <div class="badge-check">✓</div>
            <div class="badge-card-img">🍏</div>
            <div class="badge-card-name">Snack Hero</div>
            <div class="badge-card-desc">Choose healthy snacks</div>
            <div class="badge-completed">COMPLETED</div>
          </div>
        </div>
        <div style="margin:12px 16px 0;">
          <div class="badge-card" style="text-align:center;">
            <div class="badge-check">✓</div>
            <div class="badge-card-img">💧</div>
            <div class="badge-card-name">Water Warrior</div>
            <div class="badge-card-desc">Stay hydrated daily</div>
            <div class="badge-completed">COMPLETED</div>
          </div>
        </div>"""
    else:
        content = """
        <div class="badge-grid">
          <div class="locked-card">
            <div class="lock-overlay">🔒</div>
            <div class="locked-img">🥛</div>
            <div class="locked-name">Calcium King</div>
            <div class="locked-desc">Drink 30 glasses of milk</div>
            <div class="mini-progress"><div class="mini-progress-fill" style="width:27%;background:#4ecdc4"></div></div>
            <div class="progress-label">8/30 GLASSES</div>
          </div>
          <div class="locked-card">
            <div class="lock-overlay">🔒</div>
            <div class="locked-img">📅</div>
            <div class="locked-name">Consistency Pro</div>
            <div class="locked-desc">Log daily for 14 days</div>
            <div class="mini-progress"><div class="mini-progress-fill" style="width:36%;background:#ff6b6b"></div></div>
            <div class="progress-label">5/14 DAYS</div>
          </div>
          <div class="locked-card">
            <div class="lock-overlay">🔒</div>
            <div class="locked-img">🥤</div>
            <div class="locked-name">Soda Free Month</div>
            <div class="locked-desc">No soft drinks for 30 days</div>
            <div class="mini-progress"><div class="mini-progress-fill" style="width:40%;background:#f1c40f"></div></div>
            <div class="progress-label">12/30 DAYS</div>
          </div>
          <div class="locked-card">
            <div class="lock-overlay">🔒</div>
            <div class="locked-img">🦷</div>
            <div class="locked-name">Morning Hero</div>
            <div class="locked-desc">Brush before 8 AM for a week</div>
            <div class="mini-progress"><div class="mini-progress-fill" style="width:14%;background:#4ecdc4"></div></div>
            <div class="progress-label">1/7 DAYS</div>
          </div>
        </div>"""

    st.markdown(f"""
    <div class="phone-wrap">
      <div class="page-title-bar">
        <div class="back-btn">←</div>
        <div class="page-title">Treasure Chest</div>
        <div class="page-title-right"></div>
      </div>
      <div class="tab-toggle">
        <div class="toggle-btn {earned_cls}">Earned (12)</div>
        <div class="toggle-btn {locked_cls}">Locked (8)</div>
      </div>
      {content}
      <div class="secret-badges">
        <div class="secret-badges-title">Secret Badges</div>
        <div class="badge-grid">
          <div class="secret-badge-card"><div class="secret-badge-icon">✨</div><div class="secret-badge-label">REVEAL SOON</div></div>
          <div class="secret-badge-card"><div class="secret-badge-icon">🚀</div><div class="secret-badge-label">KEEP EXPLORING</div></div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        if st.button("🏅 Earned (12)", use_container_width=True,
                     type="primary" if tab == "earned" else "secondary", key="badge_earned"):
            st.session_state.badge_tab = "earned"; st.rerun()
    with col2:
        if st.button("🔒 Locked (8)", use_container_width=True,
                     type="primary" if tab == "locked" else "secondary", key="badge_locked"):
            st.session_state.badge_tab = "locked"; st.rerun()


# ═══════════════════════════════════════════════════════════════════════════════
# PROFILE PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_profile():
    pts = st.session_state.total_pts
    st.markdown(f"""
    <div class="phone-wrap">
      <div class="page-title-bar">
        <div class="back-btn">←</div>
        <div class="page-title" style="color:#4ecdc4">My Profile</div>
        <div class="page-title-right" style="font-size:20px;text-align:center">⚙️</div>
      </div>
      <div class="profile-bg">
        <div class="profile-avatar-wrap">
          <div class="profile-avatar">🧑</div>
          <div class="profile-star">⭐</div>
        </div>
        <div class="profile-name">Super Alex!</div>
        <div class="profile-smiles-pill">{pts:,} Smiles</div><br>
        <div class="profile-rank-pill">🚀 Top 5% this month</div>
      </div>
      <div class="stats-row">
        <div class="stat-card">
          <div class="stat-icon">🎯</div>
          <div class="stat-value">{pts:,}</div>
          <div class="stat-label">TOTAL POINTS</div>
        </div>
        <div class="stat-card">
          <div class="stat-icon">🏆</div>
          <div class="stat-value">#42</div>
          <div class="stat-label">YOUR RANK</div>
        </div>
      </div>
      <div style="padding:0 16px;margin-bottom:8px;display:flex;justify-content:space-between;align-items:center;">
        <span style="font-family:'Fredoka One',cursive;font-size:18px">Cool Badges</span>
        <span style="font-size:12px;font-weight:700;color:#4ecdc4">VIEW ALL</span>
      </div>
      <div class="badges-strip">
        <div class="badge-strip-item"><div class="badge-strip-icon" style="background:#4ecdc4">⚡</div><div class="badge-strip-name">7 Day Streak</div></div>
        <div class="badge-strip-item"><div class="badge-strip-icon" style="background:#f1c40f">✨</div><div class="badge-strip-name">Power Brusher</div></div>
        <div class="badge-strip-item"><div class="badge-strip-icon" style="background:#ff6b6b">⭐</div><div class="badge-strip-name">Health Pro</div></div>
        <div class="badge-strip-item"><div class="badge-strip-icon" style="background:#5b8fff">🏅</div><div class="badge-strip-name">Perfect Week</div></div>
      </div>
      <div class="settings-section">
        <div class="settings-label">ADVENTURE SETTINGS</div>
        <div class="settings-row"><div class="settings-row-icon" style="background:#e8f9f5">😊</div><div class="settings-row-text">About Me</div><div class="settings-row-right">›</div></div>
        <div class="settings-row"><div class="settings-row-icon" style="background:#fff8e8">🔔</div><div class="settings-row-text">Reminder Bells</div><div style="display:flex;align-items:center;gap:4px"><div class="dot-badge"></div><div class="settings-row-right">›</div></div></div>
        <div class="settings-row"><div class="settings-row-icon" style="background:#fce8f0">🦷</div><div class="settings-row-text">My Dentist Hero</div><div class="settings-row-right">›</div></div>
      </div>
      <div class="signout-btn">🚪 Sign Out</div>
    </div>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# NUTRITION PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_nutrition():
    daily = st.session_state.daily_pts
    pct = min(100, int(daily / 100 * 100))
    logged = st.session_state.nutrition_logged

    st.markdown(f"""
    <div class="phone-wrap">
      <div class="page-title-bar">
        <div class="back-btn" style="background:#e8f9f5;color:#4ecdc4;border:2px solid #4ecdc4">←</div>
        <div class="page-title yummy-title">Yummy Choice!</div>
        <div class="page-title-right"></div>
      </div>
      <div class="scan-wrapper">
        <span style="font-size:100px">🍏</span>
        <div class="scanned-badge">SCANNED!</div>
      </div>
      <div class="nutrition-scorecard">
        <div class="scorecard-title">📊 Nutrition Scorecard</div>
        <div class="scorecard-grid">
          <div class="scorecard-item"><div class="scorecard-item-label">CALORIES</div><div class="scorecard-item-value score-cal">95</div></div>
          <div class="scorecard-item"><div class="scorecard-item-label">SUGAR</div><div class="scorecard-item-value score-sugar">Low</div></div>
          <div class="scorecard-item"><div class="scorecard-item-label">CRUNCH</div><div class="scorecard-item-value score-crunch">High</div></div>
        </div>
      </div>
      <div class="points-earned-card">
        <div class="pe-label">POINTS EARNED!</div>
        <div style="display:flex;align-items:center;justify-content:center;gap:12px;margin:8px 0">
          <span style="font-size:32px">😊</span>
          <div><div class="pe-pts">+10</div><div class="pe-name">Smiles!</div></div>
        </div>
        <div class="pe-progress"><div class="pe-progress-fill" style="width:{pct}%"></div></div>
        <div class="pe-sub">Daily goal: {pct}% reached. {"Almost there! ⭐" if pct < 100 else "Goal smashed! 🎉"}</div>
      </div>
      <div class="tip-card">
        <div class="tip-card-icon">💡</div>
        <div class="tip-card-text"><strong>Great job!</strong> Apples help clean your teeth while you eat. 🍎✨</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        label = "✅ Logged!" if logged else "✅ Log to Breakfast"
        if st.button(label, use_container_width=True, key="log_nutrition",
                     disabled=logged):
            st.session_state.daily_pts += 10
            st.session_state.total_pts += 10
            st.session_state.nutrition_logged = True
            st.rerun()
    with col2:
        if st.button("📷 Scan Another", use_container_width=True, key="scan_another"):
            st.session_state.nutrition_logged = False
            nav("smilecam")


# ═══════════════════════════════════════════════════════════════════════════════
# SMILE CAM PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_smilecam():
    st.markdown("""
    <div class="phone-wrap">
      <div class="page-title-bar">
        <div class="back-btn">✕</div>
        <div class="page-title">Smile Cam</div>
        <div class="page-title-right" style="background:#eee;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:16px">❓</div>
      </div>
      <div class="cam-wrapper">
        <div class="cam-crosshair"></div>
        <div class="cam-crosshair tr"></div>
        <div class="cam-crosshair bl"></div>
        <div class="cam-crosshair br"></div>
        <div class="cam-heart">🤍</div>
        <div class="cam-shutter">📷</div>
      </div>
      <div style="text-align:center;padding:12px 16px;">
        <div class="ai-pill">✨ MAGICAL AI ACTIVE</div>
        <div class="cam-headline">Scanning your yummy treat...</div>
        <div class="cam-sub">Hold steady for the best score! ✨</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    if st.button("📸 Snap & Analyse!", use_container_width=True, key="snap_btn"):
        nav("nutrition")


# ═══════════════════════════════════════════════════════════════════════════════
# BOTTOM NAV
# ═══════════════════════════════════════════════════════════════════════════════
def bottom_nav():
    page = st.session_state.page
    tabs_def = [
        ("home",     "🏠", "HOME"),
        ("log",      "📋", "LOGS"),
        ("smilecam", "📷", "SMILE CAM"),
        ("badges",   "🏅", "BADGES"),
        ("profile",  "👤", "HERO"),
    ]
    cols = st.columns(len(tabs_def))
    for i, (p, icon, label) in enumerate(tabs_def):
        with cols[i]:
            is_active = page == p
            color = "#ff6b6b" if is_active and p not in ("smilecam", "badges") else \
                    "#4ecdc4" if is_active else "#bbb"
            st.markdown(f"""
            <div style="text-align:center;padding:8px 0 4px;">
              <div style="font-size:20px">{icon}</div>
              <div style="font-size:10px;font-weight:700;color:{color};letter-spacing:.4px">{label}</div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"{icon}", key=f"nav_{p}", use_container_width=True):
                nav(p)

    st.markdown("""
    <style>
    div[data-testid="column"] > div > div > div[data-testid="stButton"] > button {
        position:absolute; opacity:0; width:100%; height:56px; top:-40px; cursor:pointer;
    }
    </style>
    """, unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# ROUTER
# ═══════════════════════════════════════════════════════════════════════════════
page = st.session_state.page

if   page == "home":        page_home()
elif page == "log":         page_log()
elif page == "leaderboard": page_leaderboard()
elif page == "badges":      page_badges()
elif page == "profile":     page_profile()
elif page == "nutrition":   page_nutrition()
elif page == "smilecam":    page_smilecam()
else:                       page_home()

# ── Bottom nav ─────────────────────────────────────────────────────────────────
st.markdown("<div style='height:20px'></div>", unsafe_allow_html=True)
st.markdown("""
<div style='position:fixed;bottom:0;left:0;right:0;background:white;
     border-top:1px solid #f0f0f0;box-shadow:0 -4px 20px rgba(0,0,0,.08);z-index:997;'></div>
""", unsafe_allow_html=True)
bottom_nav()

# ── Extra pages button row ─────────────────────────────────────────────────────
st.markdown("<hr style='border-color:#eee;margin:12px 16px 8px'>", unsafe_allow_html=True)
st.markdown("<div style='text-align:center;font-size:12px;color:#aaa;font-weight:700;letter-spacing:.5px;margin-bottom:8px'>MORE SCREENS</div>", unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    if st.button("🏆 Leaderboard", use_container_width=True): nav("leaderboard")
    if st.button("🍎 Nutrition Info", use_container_width=True): nav("nutrition")
with c2:
    if st.button("📷 Smile Cam", use_container_width=True): nav("smilecam")
    if st.button("🔄 Reset Points", use_container_width=True):
        for k, v in defaults.items():
            st.session_state[k] = v
        st.rerun()