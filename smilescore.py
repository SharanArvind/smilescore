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
    "page": "log",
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
    {"meal": "Lunch",     "meal_icon": "🍔", "meal_num": "Meal 2", "name": "Green Apple",  "desc": "Natural toothbrush! 🍏",  "icon": "🍏", "pts": 10},
    {"meal": "Dinner",    "meal_icon": "🌙", "meal_num": "Meal 3", "name": "Cheese",        "desc": "Shields your teeth! 🛡️", "icon": "🧀", "pts": 25},
    {"meal": "Snacks",    "meal_icon": "🍪", "meal_num": "",        "name": "Water",         "desc": "Zero sugar hero! 💧",    "icon": "💧", "pts": 20},
]
SWEET_FOODS = [
    {"meal": "Breakfast", "meal_icon": "☀️", "meal_num": "Meal 1", "name": "Glazed Donut",    "desc": "Sticky sugar trap! 🍩",   "icon": "🍩", "pts": -25},
    {"meal": "Lunch",     "meal_icon": "🍔", "meal_num": "Meal 2", "name": "Sparkling Soda",  "desc": "Acid + Sugar combo! 🥤",  "icon": "🥤", "pts": -30},
    {"meal": "Snacks",    "meal_icon": "🍪", "meal_num": "",        "name": "Chocolate Bar",   "desc": "Cavity creator! 🍫",      "icon": "🍫", "pts": -20},
    {"meal": "Snacks",    "meal_icon": "🍪", "meal_num": "",        "name": "Sticky Candy",    "desc": "Sugar bug alert! 👾",     "icon": "🍬", "pts": -20},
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

html, body, [data-testid="stAppViewContainer"] {
    background: #e9eff5 !important;
    font-family: 'Nunito', sans-serif !important;
}

#MainMenu, footer, header, [data-testid="stToolbar"],
[data-testid="stSidebarNav"], .stDeployButton { display: none !important; }

[data-testid="stMain"] > div { padding: 0 !important; }

/* The Mobile Phone Container */
[data-testid="block-container"] { 
    padding: 0 !important; 
    max-width: 420px !important; 
    margin: 30px auto !important; 
    background: #f8f9fa !important;
    border-radius: 40px !important;
    box-shadow: 0 20px 50px rgba(0,0,0,0.15), inset 0 0 0 8px #222 !important;
    overflow-x: hidden !important;
    overflow-y: auto !important;
    min-height: 850px !important;
    position: relative !important;
}
section[data-testid="stSidebar"] { display: none !important; }

.phone-wrap { width: 100%; margin: 0 auto; background: transparent; position: relative; padding-bottom: 90px; padding-top: 20px; }
.top-nav { display: flex; align-items: center; justify-content: space-between; padding: 16px 20px 8px; }
.logo-area { display: flex; align-items: center; gap: 10px; }
.logo-icon { width: 40px; height: 40px; border-radius: 50%; background: linear-gradient(135deg,#ff6b6b,#ff8e53); display: flex; align-items: center; justify-content: center; font-size: 20px; box-shadow: 0 3px 10px rgba(255,107,107,.35); }
.logo-title { font-family:'Fredoka One',cursive; font-size:22px; color:#222; }
.nav-icons { display: flex; gap: 10px; align-items: center; }
.nav-icon-btn { width:36px; height:36px; border-radius:50%; background:white; display:flex; align-items:center; justify-content:center; font-size:16px; box-shadow: 0 2px 8px rgba(0,0,0,.1); }

/* Home Page Visuals */
.treasure-card { margin: 10px 16px; border-radius: 20px; background: linear-gradient(135deg,#ff6b6b 0%,#ff8e53 40%,#b87fff 100%); padding: 22px 24px 18px; position: relative; overflow: hidden; box-shadow: 0 6px 20px rgba(255,107,107,.35); color: white; }
.treasure-card::before { content: '★'; position:absolute; right:20px; top:10px; font-size:120px; opacity:.15; line-height:1; color:white; }
.treasure-label { font-size:11px; font-weight:700; letter-spacing:1.5px; opacity:.85; }
.treasure-pts { font-family:'Fredoka One',cursive; font-size:52px; line-height:1; }
.pts-badge { display:inline-block; background:rgba(255,220,80,.9); color:#7a5000; font-weight:800; font-size:13px; padding:3px 10px; border-radius:20px; margin-left:8px; vertical-align:middle; position:relative; top:-4px; }
.level-pill { display:inline-flex; align-items:center; gap:6px; background:rgba(255,255,255,.25); border-radius:20px; padding:6px 14px; font-weight:700; font-size:13px; margin-top:12px; }
.mission-card { margin: 12px 16px; background: white; border-radius: 18px; padding: 16px 18px; box-shadow: 0 3px 12px rgba(0,0,0,.07); }
.mission-header { display: flex; justify-content: space-between; align-items: center; }
.mission-title-row { display: flex; align-items: center; gap: 10px; }
.mission-icon { width:38px; height:38px; border-radius:12px; background:#e8f9f5; display:flex; align-items:center; justify-content:center; font-size:20px; }
.mission-title { font-weight:800; font-size:15px; color:#222; }
.mission-sub { font-size:11px; font-weight:700; letter-spacing:1px; color:#aaa; }
.mission-pct { font-weight:800; font-size:18px; color:#4ecdc4; }
.progress-bar-bg { background:#f0f0f0; border-radius:10px; height:9px; margin:10px 0; }
.progress-bar-fill { height:9px; border-radius:10px; background:linear-gradient(90deg,#4ecdc4,#56e0d0); transition: width 0.3s; }
.mission-tip { font-size:13px; color:#555; display:flex; align-items:flex-start; gap:8px; margin-top:4px; }
.tip-icon { font-size:16px; flex-shrink:0; }
.streak-text { color:#ff6b6b; font-weight:700; }
.section-header { padding: 6px 16px 8px; font-family:'Fredoka One',cursive; font-size:20px; color:#222; display:flex; align-items:center; gap:8px; }
.dyk-card { margin: 14px 16px; background:white; border-radius:16px; border: 2px dashed #ffb3b3; padding:14px 16px; display:flex; align-items:center; gap:12px; }
.dyk-icon { width:40px; height:40px; border-radius:50%; background:linear-gradient(135deg,#ff6b6b,#ff8e53); display:flex; align-items:center; justify-content:center; font-size:18px; flex-shrink:0; }
.dyk-label { font-weight:800; font-size:11px; color:#ff6b6b; letter-spacing:1px; }
.dyk-text { font-size:13px; color:#555; font-style:italic; line-height:1.5; }

/* Global Title Bar */
.page-title-bar { display:flex; align-items:center; gap:12px; padding:16px 20px 10px; }
.back-btn { width:36px; height:36px; border-radius:50%; background:white; display:flex; align-items:center; justify-content:center; font-size:18px; box-shadow:0 2px 8px rgba(0,0,0,.1); flex-shrink:0; }
.page-title { font-family:'Fredoka One',cursive; font-size:22px; color:#222; flex:1; text-align:center; }
.page-title-right { width:36px; }

/* Log Page Specifics */
.log-search { margin:0 16px 16px; background:white; border-radius:30px; padding:14px 18px; font-size:14px; color:#aaa; display:flex; align-items:center; gap:8px; box-shadow:0 2px 10px rgba(0,0,0,.04); border: 1px solid #eee; }
.meal-section { margin:16px 16px 4px; }
.meal-header { display:flex; align-items:center; justify-content:space-between; margin-bottom:12px; }
.meal-header-left { display:flex; align-items:center; gap:8px; }
.meal-icon { font-size:20px; }
.meal-name { font-weight:800; font-size:16px; color:#222; }
.meal-num { font-size:12px; color:#aaa; font-weight:700; }
.food-card { background:white; border-radius:24px; padding:12px 14px; display:flex; align-items:center; gap:12px; margin-bottom:12px; box-shadow:0 2px 8px rgba(0,0,0,.04); border: 2px solid transparent; }
.food-card.bad { border: 2px dashed #ffb3b3; background: #fffdfd; }
.food-img { width:54px; height:54px; border-radius:18px; object-fit:cover; font-size:28px; display:flex; align-items:center; justify-content:center; background:#f5f5f5; flex-shrink:0; }
.food-info { flex:1; }
.food-name { font-weight:800; font-size:14px; color:#222; }
.food-desc { font-size:11px; color:#888; margin-top:2px; font-weight:600; }
.food-card.bad .food-desc { color: #ff6b6b; }
.pts-bubble { padding:6px 12px; border-radius:20px; font-weight:800; font-size:12px; color:white; flex-shrink:0; }
.pts-pos { background:#ffca28; color: #fff; }
.pts-neg { background:#ff6b6b; color: white; }
.arrow-btn { font-size:18px; color:#ccc; flex-shrink:0; font-weight:800; }

/* Profile, Leaderboard, Badges elements */
.champion-card { margin:0 16px 16px; background:linear-gradient(135deg,#4ecdc4,#2ecc71); border-radius:20px; padding:20px; color:white; position:relative; overflow:hidden; box-shadow:0 6px 20px rgba(46,204,113,.35); }
.performer-row { margin:0 16px 10px; background:white; border-radius:16px; padding:12px 16px; display:flex; align-items:center; gap:12px; box-shadow:0 2px 8px rgba(0,0,0,.06); border-left:5px solid transparent; }
.badge-grid { display:grid; grid-template-columns:1fr 1fr; gap:12px; margin:0 16px; }
.badge-card { background:white; border-radius:18px; padding:16px 14px 12px; text-align:center; box-shadow:0 3px 10px rgba(0,0,0,.07); position:relative; }
.profile-bg { background:linear-gradient(180deg,#e8f9f5 0%,#f0faf5 60%); padding:20px 16px 16px; text-align:center; }
.stats-row { display:flex; gap:12px; margin:12px 16px; }
.hof-header { padding: 6px 16px 8px; display:flex; justify-content:space-between; align-items:center; }
.hof-title { font-family:'Fredoka One',cursive; font-size:20px; color:#222; }
.hof-link { font-size:12px; font-weight:700; color:#4ecdc4; }
.hof-row { margin: 4px 16px; background:white; border-radius:14px; padding:12px 16px; display:flex; align-items:center; gap:12px; box-shadow: 0 2px 8px rgba(0,0,0,.06); }
.hof-row.active { background:linear-gradient(135deg,#4ecdc4,#56e0d0); color:white; }
.hof-rank { font-weight:800; font-size:14px; min-width:24px; }
.hof-avatar { width:38px; height:38px; border-radius:50%; display:flex; align-items:center; justify-content:center; font-size:20px; background:rgba(255,255,255,.25); }
.hof-info { flex:1; }
.hof-name { font-weight:800; font-size:14px; font-style:italic; }
.hof-pts { font-weight:800; font-size:15px; }

/* 100% NATIVE STREAMLIT BUTTON STYLING (NO OVERLAYS) */
div[data-testid="stButton"] > button {
    border-radius: 20px !important; font-weight: 800 !important; font-family: 'Nunito', sans-serif !important;
    transition: all 0.2s ease !important; padding: 12px !important; min-height: 48px !important; width: 100% !important; border: none !important;
}
div[data-testid="stButton"] > button:active { transform: scale(0.95) !important; }

/* 1. Quest Grid Cards (Home Page) */
div[class*="st-key-q_"] button {
    background: white !important; border-radius: 18px !important; height: 110px !important; box-shadow: 0 3px 12px rgba(0,0,0,.06) !important;
    color: #444 !important; font-weight: 800 !important; font-size: 13px !important; letter-spacing: 1px !important;
    white-space: pre-wrap !important; line-height: 1.6 !important;
}

/* 2. Floating Action Button (Log Page Camera) */
div[class*="st-key-fab_"] {
    position: fixed !important; bottom: 95px !important; left: 50% !important; transform: translateX(-50%) !important; z-index: 999 !important;
}
div[class*="st-key-fab_"] button {
    width: 64px !important; height: 64px !important; border-radius: 50% !important;
    background: linear-gradient(135deg, #38ef7d, #11998e) !important; color: white !important; font-size: 28px !important;
    box-shadow: 0 6px 20px rgba(56,239,125,.4) !important; border: 4px solid white !important; padding: 0 !important;
}

/* 3. Bottom Navigation Icons */
.bottom-nav-container {
    position: absolute; bottom: 0; left: 0; width: 100%; background: white; border-top: 1px solid #f0f0f0; z-index: 999;
    padding-top: 10px; padding-bottom: 16px; border-radius: 0 0 40px 40px;
}
div[class*="st-key-nav_"] button {
    background: transparent !important; border: none !important; box-shadow: none !important; font-weight: 800 !important;
    font-size: 10px !important; letter-spacing: 0.5px !important; white-space: pre-wrap !important; line-height: 1.6 !important;
    height: 55px !important; padding: 0 !important;
}

/* Standard Action Buttons */
div[class*="st-key-action_"], div[class*="st-key-log_nutri"], div[class*="st-key-cam_snap"] > button { background: #4ecdc4 !important; color: white !important; box-shadow: 0 4px 12px rgba(78,205,196,0.3) !important; }
div[class*="st-key-action_sugar"] > button { background: white !important; color: #ff6b6b !important; border: 2px dashed #ffb3b3 !important; }
div[class*="st-key-action_tip"], div[class*="st-key-scan_anoth"] > button { background: white !important; color: #4ecdc4 !important; border: 2px solid #4ecdc4 !important; }

/* Filter Tabs Styling */
div[class*="st-key-filter_"] > button[kind="secondary"], div[class*="st-key-lb_"] > button[kind="secondary"], div[class*="st-key-badge_"] > button[kind="secondary"] {
    background: transparent !important; color: #888 !important; border: 1px solid transparent !important; box-shadow: none !important;
}
div[class*="st-key-filter_"] > button[kind="primary"], div[class*="st-key-lb_"] > button[kind="primary"], div[class*="st-key-badge_"] > button[kind="primary"] {
    background: white !important; color: #222 !important; border: none !important; box-shadow: 0 4px 12px rgba(0,0,0,0.08) !important; border-radius: 24px !important;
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

    # DEDENTED HTML TO PREVENT CODE BLOCKS
    st.markdown(f"""<div class="phone-wrap" style="padding-top:0;">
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
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 0 16px;'>", unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🦷 +Brush", use_container_width=True, key="action_brush"):
            if st.session_state.brush_count < 4:
                st.session_state.brush_count += 1
                st.session_state.mission_pct = min(100, int(st.session_state.brush_count / 4 * 100))
                st.session_state.total_pts += 50
            st.session_state.daily_pts += 15
            st.rerun()
    with col2:
        if st.button("🍫 Ate Sugar", use_container_width=True, key="action_sugar"):
            st.session_state.total_pts = max(0, st.session_state.total_pts - 20)
            st.session_state.daily_pts = max(0, st.session_state.daily_pts - 20)
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<div class='section-header' style='padding-top:10px;'>Next Quest ✨</div>", unsafe_allow_html=True)
    st.markdown("<div style='padding: 0 16px;'>", unsafe_allow_html=True)
    
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🍴\n\nYUMMY LOG", key="q_log", use_container_width=True): nav("log")
    with c2:
        if st.button("✅\n\nGOOD HABIT", key="q_badg", use_container_width=True): nav("badges")
        
    c3, c4 = st.columns(2)
    with c3:
        if st.button("📷\n\nSMILE CAM", key="q_cam", use_container_width=True): nav("smilecam")
    with c4:
        if st.button("📅\n\nCALENDAR", key="q_lead", use_container_width=True): nav("leaderboard")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"""<div class="phone-wrap" style="background:transparent; padding-top:10px; padding-bottom:10px;">
<div class="dyk-card">
<div class="dyk-icon">💡</div>
<div>
<div class="dyk-label">DID YOU KNOW?</div>
<div class="dyk-text">{tip}</div>
</div>
</div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 0 16px;'>", unsafe_allow_html=True)
    if st.button("💡 New Tip", use_container_width=True, key="action_tip"):
        st.session_state.tip_index += 1
        st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown(f"""<div class="phone-wrap" style="background:transparent; padding-top:20px;">
<div class="hof-header">
<span class="hof-title">Hall of Fame</span>
<span class="hof-link">ALL HEROES ›</span>
</div>
<div class="hof-row active">
<div class="hof-rank">#4</div>
<div class="hof-avatar">👤</div>
<div class="hof-info">
<div class="hof-name">Alex (You)</div>
<div style="font-size:11px; opacity:.75;">Super Scrubber</div>
</div>
<div class="hof-pts">{pts:,}</div>
<div class="hof-star">⭐</div>
</div>
</div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# LOG PAGE (Fully Customised Banners matching Screenshots exactly)
# ═══════════════════════════════════════════════════════════════════════════════
def page_log():
    filt = st.session_state.log_filter
    foods = GOOD_FOODS if filt == "good" else SWEET_FOODS
    daily_pts = st.session_state.daily_pts

    # EXACT BANNER MATCHING
    icon_badge = ""
    if filt == "sweet":
        # RED / SUGAR OVERLOAD
        bg_style = "background: linear-gradient(135deg, #ff7e5f, #ff6b6b);"
        icon = "😟"
        text_html = """<div style="color: white; font-family: 'Fredoka One', cursive; font-size: 19px; line-height: 1.1;">Sugar Overload!</div>
<div style="background: rgba(255,255,255,0.25); color: white; padding: 6px 12px; border-radius: 12px; font-size: 12px; font-weight:700; margin-top: 6px; display: inline-block;">Ouch, too much junk!</div>"""
    else:
        if daily_pts >= 70:
            # GREEN / SPARKLING
            bg_style = "background: linear-gradient(135deg, #38ef7d, #11998e);"
            icon = "😁"
            text_html = """<div style="color: white; font-family: 'Fredoka One', cursive; font-size: 19px; line-height: 1.1;">Your Smile is<br>Sparkling!</div>
<div style="background: rgba(255,255,255,0.25); color: white; padding: 6px 12px; border-radius: 12px; font-size: 12px; font-weight:700; margin-top: 6px; display: inline-block;">Healthy & Strong</div>"""
        elif daily_pts >= 40:
            # BEIGE / FUZZY WARNING
            bg_style = "background: #fff8eb; border: 1px solid #ffe8cc;"
            icon = "😬"
            icon_badge = """<div style="position: absolute; top: -6px; right: -6px; background: #ff6b6b; color: white; font-size: 10px; width: 22px; height: 22px; display:flex; align-items:center; justify-content:center; border-radius: 50%; border: 3px solid #fff8eb; font-weight:bold;">!</div>"""
            text_html = """<div style="color: #333; font-family: 'Fredoka One', cursive; font-size: 19px; line-height: 1.1;">Oh no! Time for a<br>brush?</div>
<div style="color: #666; font-size: 13px; font-weight:700; margin-top: 4px;">Feeling a bit fuzzy...</div>
<div style="background: #38ef7d; color: white; padding: 6px 14px; border-radius: 20px; font-size: 11px; font-weight: 900; margin-top: 8px; display: inline-block; letter-spacing: 0.5px;">START BRUSHING ✨</div>"""
        else:
            # PEACH / DANGER ZONE
            bg_style = "background: #fff0e6; border: 1px solid #ffd8b3;"
            icon = "🤕"
            text_html = """<div style="color: #d35400; font-family: 'Fredoka One', cursive; font-size: 19px; line-height: 1.1;">Ouch! Too much<br>sugar?</div>
<div style="color: #444; font-size: 12px; margin-top: 4px; font-weight: 800;">Sugar Bug Alert! 👾</div>
<div style="background: #f57c00; color: white; padding: 5px 12px; border-radius: 12px; font-size: 11px; font-weight: 900; margin-top: 6px; display: inline-block; text-transform: uppercase; letter-spacing: 1px;">DANGER ZONE</div>"""

    st.markdown(f"""<div class="phone-wrap" style="padding-top:0;">
<div class="page-title-bar">
<div class="back-btn">←</div>
<div class="page-title">Log Food 🍎</div>
<div class="page-title-right" style="background:#e8f9f5;color:#4ecdc4;width:36px;height:36px;border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:18px;">📅</div>
</div>
<div style="margin: 6px 16px 16px; border-radius: 24px; padding: 20px; display: flex; align-items: center; gap: 16px; box-shadow: 0 8px 20px rgba(0,0,0,0.06); {bg_style}">
<div style="width: 85px; height: 85px; background: white; border-radius: 20px; display: flex; align-items: center; justify-content: center; font-size: 50px; box-shadow: 0 4px 14px rgba(0,0,0,0.08); position: relative; flex-shrink: 0;">
{icon}
{icon_badge}
</div>
<div style="flex: 1;">
{text_html}
</div>
</div>
<div class="log-search">🔍 <span style="margin-left:8px;">Search for yummy things...</span></div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 0 16px 16px; display:flex; gap:8px; background:#f4f6f8; border-radius:30px; margin: 0 16px 20px; padding: 4px;'>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("Good for Teeth", key="filter_good", type="primary" if filt == "good" else "secondary", use_container_width=True):
            st.session_state.log_filter = "good"
            st.rerun()
    with c2:
        if st.button("Sweet Treats", key="filter_sweet", type="primary" if filt == "sweet" else "secondary", use_container_width=True):
            st.session_state.log_filter = "sweet"
            st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    # HTML Loop - NO INDENTATION ALLOWED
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
            cards_html += f"""<div class="food-card{bad_cls}">
<div class="food-img">{f["icon"]}</div>
<div class="food-info">
<div class="food-name">{f["name"]}</div>
<div class="food-desc">{f["desc"]}</div>
</div>
<div class="pts-bubble {pts_cls}">{pts_str}</div>
<div class="arrow-btn">›</div>
</div>"""
        
        meals_html += f"""<div class="meal-section">
<div class="meal-header">
<div class="meal-header-left">
<span class="meal-icon">{mi}</span>
<span class="meal-name">{meal_name}</span>
</div>
<span class="meal-num">{mn}</span>
</div>
{cards_html}
</div>"""

    st.markdown(f"<div class='phone-wrap' style='padding-top:0; padding-bottom:120px; background:transparent;'>{meals_html}</div>", unsafe_allow_html=True)
    
    if st.button("📷", key="fab_scan"):
        nav("smilecam")


# ═══════════════════════════════════════════════════════════════════════════════
# LEADERBOARD PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_leaderboard():
    tab = st.session_state.lb_tab
    data = LEADERBOARD[tab]
    champ = data[0]
    rest = data[1:3]
    period_label = {"weekly": "CHAMPION OF THE WEEK", "monthly": "CHAMPION OF THE MONTH", "alltime": "ALL-TIME CHAMPION"}[tab]

    st.markdown("""<div class="phone-wrap" style="padding-top:0;">
<div class="page-title-bar">
<div class="back-btn">←</div>
<div class="page-title">🏆 Leaderboard</div>
<div class="page-title-right"></div>
</div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 4px; display:flex; background: white; border-radius: 30px; margin: 0 16px 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        if st.button("Weekly", key="lb_weekly", type="primary" if tab=="weekly" else "secondary", use_container_width=True):
            st.session_state.lb_tab = "weekly"; st.rerun()
    with c2:
        if st.button("Monthly", key="lb_monthly", type="primary" if tab=="monthly" else "secondary", use_container_width=True):
            st.session_state.lb_tab = "monthly"; st.rerun()
    with c3:
        if st.button("All-Time", key="lb_alltime", type="primary" if tab=="alltime" else "secondary", use_container_width=True):
            st.session_state.lb_tab = "alltime"; st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    performer_html = ""
    rank_classes = ["rank2", "rank3"]
    num_classes = ["gold", "pink"]
    badges = ["✅", "⭐"]
    for i, (name, pts, avatar) in enumerate(rest):
        performer_html += f"""<div class="performer-row {rank_classes[i]}">
<div class="performer-num {num_classes[i]}">{i+2}</div>
<div class="performer-avatar">{avatar}</div>
<div class="performer-info">
<div class="performer-name">{name}</div>
<div class="performer-pts">⭐ {pts}</div>
</div>
<div class="performer-badge">{badges[i]}</div>
</div>"""

    st.markdown(f"""<div class="phone-wrap" style="padding-top:0;">
<div style="margin:0 16px 8px;font-family:'Fredoka One',cursive;font-size:17px;">👑 Tooth Friendly Hero</div>
<div class="champion-card">
<div style="display:inline-flex; align-items:center; gap:6px; background:rgba(0,0,0,.2); border-radius:20px; padding:5px 14px; font-size:12px; font-weight:700; margin-bottom:12px;">🏅 {period_label}</div>
<div style="position:absolute; right:16px; top:16px; width:80px; height:80px; border-radius:50%; background:rgba(255,255,255,.2); overflow:hidden; display:flex; align-items:center; justify-content:center; font-size:48px; border:3px solid rgba(255,255,255,.5);">{champ[2]}</div>
<div style="font-family:'Fredoka One',cursive; font-size:30px; margin-bottom:4px;">{champ[0]}</div>
<div style="display:flex; align-items:center; gap:8px; font-size:16px; font-weight:700;">⭐ {champ[1]}</div>
<div style="margin-top:14px; background:rgba(0,0,0,.25); border-radius:20px; padding:8px 20px; font-weight:700; font-size:13px; display:inline-block;">View Profile</div>
<div style="position:absolute; bottom:16px; right:16px; width:28px; height:28px; border-radius:50%; background:#f1c40f; display:flex; align-items:center; justify-content:center; font-size:14px;">🏆</div>
</div>
<div class="top-performers-label">TOP PERFORMERS</div>
{performer_html}
<div style="display:flex; justify-content:space-between; align-items:center; margin:16px 16px 10px; padding-left:2px;">
<span style="font-family:'Fredoka One',cursive; font-size:20px;">🥉 My Badges</span>
<span style="font-size:12px; font-weight:700; color:#4ecdc4;">VIEW ALL</span>
</div>
<div style="display:flex; gap:10px; margin:0 16px; flex-wrap:wrap;">
<div style="background:white; border-radius:16px; padding:14px 12px; text-align:center; width:90px; box-shadow:0 2px 8px rgba(0,0,0,.06);"><div style="font-size:28px; margin-bottom:6px;">🌿</div><div style="font-size:10px; font-weight:700; color:#555;">Sugar Smart</div></div>
<div style="background:white; border-radius:16px; padding:14px 12px; text-align:center; width:90px; box-shadow:0 2px 8px rgba(0,0,0,.06);"><div style="font-size:28px; margin-bottom:6px;">🍽️</div><div style="font-size:10px; font-weight:700; color:#555;">Snack Hero</div></div>
<div style="background:white; border-radius:16px; padding:14px 12px; text-align:center; width:90px; box-shadow:0 2px 8px rgba(0,0,0,.06);"><div style="font-size:28px; margin-bottom:6px;">💧</div><div style="font-size:10px; font-weight:700; color:#555;">Hydration Master</div></div>
</div>
</div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# BADGES PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_badges():
    tab = st.session_state.badge_tab
    
    st.markdown("""<div class="phone-wrap" style="padding-top:0;">
<div class="page-title-bar">
<div class="back-btn">←</div>
<div class="page-title">Treasure Chest</div>
<div class="page-title-right"></div>
</div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 4px; display:flex; background: white; border-radius: 30px; margin: 0 16px 16px; box-shadow: 0 2px 8px rgba(0,0,0,0.05);'>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("🏅 Earned (12)", key="badge_earned", type="primary" if tab=="earned" else "secondary", use_container_width=True):
            st.session_state.badge_tab = "earned"; st.rerun()
    with c2:
        if st.button("🔒 Locked (8)", key="badge_locked", type="primary" if tab=="locked" else "secondary", use_container_width=True):
            st.session_state.badge_tab = "locked"; st.rerun()
    st.markdown("</div>", unsafe_allow_html=True)

    if tab == "earned":
        st.markdown("""<div class="phone-wrap" style="padding-top:0;">
<div class="badge-grid">
<div class="badge-card">
<div class="badge-check">✓</div>
<div class="badge-card-img">🚫🍬</div>
<div class="badge-card-name">Sugar Smart</div>
<div style="font-size:11px; color:#aaa; margin-top:2px;">Lower sugar intake</div>
<div class="badge-completed">COMPLETED</div>
</div>
<div class="badge-card">
<div class="badge-check">✓</div>
<div class="badge-card-img">🍏</div>
<div class="badge-card-name">Snack Hero</div>
<div style="font-size:11px; color:#aaa; margin-top:2px;">Choose healthy snacks</div>
<div class="badge-completed">COMPLETED</div>
</div>
</div>
<div style="margin:12px 16px 0;">
<div class="badge-card" style="text-align:center;">
<div class="badge-check">✓</div>
<div class="badge-card-img">💧</div>
<div class="badge-card-name">Water Warrior</div>
<div style="font-size:11px; color:#aaa; margin-top:2px;">Stay hydrated daily</div>
<div class="badge-completed">COMPLETED</div>
</div>
</div>
</div>""", unsafe_allow_html=True)
    else:
        st.markdown("""<div class="phone-wrap" style="padding-top:0;">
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
</div>
</div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PROFILE PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_profile():
    pts = st.session_state.total_pts
    st.markdown(f"""<div class="phone-wrap" style="padding-top:0;">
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
<div class="badges-strip" style="display:flex; gap:8px; margin:0 16px; flex-wrap:nowrap; overflow-x:auto;">
<div style="text-align:center; flex-shrink:0; width:70px;"><div style="width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-size:26px; margin:0 auto 4px; background:#4ecdc4;">⚡</div><div style="font-size:10px; font-weight:700; color:#777;">7 Day Streak</div></div>
<div style="text-align:center; flex-shrink:0; width:70px;"><div style="width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-size:26px; margin:0 auto 4px; background:#f1c40f;">✨</div><div style="font-size:10px; font-weight:700; color:#777;">Power Brusher</div></div>
<div style="text-align:center; flex-shrink:0; width:70px;"><div style="width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; font-size:26px; margin:0 auto 4px; background:#ff6b6b;">⭐</div><div style="font-size:10px; font-weight:700; color:#777;">Health Pro</div></div>
</div>
<div class="settings-section" style="margin:16px 16px 0;">
<div style="font-size:11px; font-weight:800; letter-spacing:1.5px; color:#aaa; margin-bottom:8px;">ADVENTURE SETTINGS</div>
<div style="background:white; border-radius:16px; padding:14px 16px; display:flex; align-items:center; gap:12px; margin-bottom:8px; box-shadow:0 2px 8px rgba(0,0,0,.06);"><div style="width:36px; height:36px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:18px; flex-shrink:0; background:#e8f9f5;">😊</div><div style="flex:1; font-weight:700; font-size:14px;">About Me</div><div style="color:#ccc; font-size:16px;">›</div></div>
<div style="background:white; border-radius:16px; padding:14px 16px; display:flex; align-items:center; gap:12px; margin-bottom:8px; box-shadow:0 2px 8px rgba(0,0,0,.06);"><div style="width:36px; height:36px; border-radius:12px; display:flex; align-items:center; justify-content:center; font-size:18px; flex-shrink:0; background:#fff8e8;">🔔</div><div style="flex:1; font-weight:700; font-size:14px;">Reminder Bells</div><div style="display:flex;align-items:center;gap:4px"><div style="width:10px; height:10px; border-radius:50%; background:#ff6b6b; margin-right:4px;"></div><div style="color:#ccc; font-size:16px;">›</div></div></div>
</div>
<div style="margin:16px 16px 0; background:white; border-radius:16px; padding:14px; text-align:center; font-weight:800; color:#ff6b6b; border:2px dashed #ffb3b3; font-size:15px; box-shadow:0 2px 8px rgba(0,0,0,.04);">🚪 Sign Out</div>
</div>""", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# NUTRITION PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_nutrition():
    daily = st.session_state.daily_pts
    pct = min(100, int(daily / 100 * 100))
    logged = st.session_state.nutrition_logged

    st.markdown(f"""<div class="phone-wrap" style="padding-top:0;">
<div class="page-title-bar">
<div class="back-btn" style="background:#e8f9f5;color:#4ecdc4;border:2px solid #4ecdc4">←</div>
<div class="page-title" style="color:#4ecdc4; font-family:'Fredoka One',cursive;">Yummy Choice!</div>
<div class="page-title-right"></div>
</div>
<div style="margin:16px; border-radius:20px; overflow:hidden; position:relative; background:#222; min-height:200px; display:flex; align-items:center; justify-content:center; font-size:80px;">
🍏
<div style="position:absolute; top:12px; right:12px; background:#f1c40f; color:#7a5000; font-weight:800; font-size:12px; padding:5px 14px; border-radius:20px;">SCANNED!</div>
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
<div style="display:flex;align-items:center;justify-content:center;gap:12px;margin:8px 0;">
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
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 0 16px;'>", unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1:
        if st.button("✅ Logged!" if logged else "✅ Log to Breakfast", key="log_nutri", type="primary", disabled=logged, use_container_width=True):
            st.session_state.daily_pts += 10
            st.session_state.total_pts += 10
            st.session_state.nutrition_logged = True
            st.rerun()
    with c2:
        if st.button("📷 Scan Another", key="scan_anoth", type="secondary", use_container_width=True):
            st.session_state.nutrition_logged = False
            nav("smilecam")
    st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# SMILE CAM PAGE
# ═══════════════════════════════════════════════════════════════════════════════
def page_smilecam():
    st.markdown("""<div class="phone-wrap" style="padding-top:0;">
<div class="page-title-bar">
<div class="back-btn">✕</div>
<div class="page-title">Smile Cam</div>
<div class="page-title-right" style="background:#eee;width:36px;height:36px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:16px">❓</div>
</div>
<div style="margin:16px; border-radius:22px; overflow:hidden; background:linear-gradient(135deg,#e8f9f5,#c8f0e8); min-height:260px; display:flex; align-items:center; justify-content:center; position:relative;">
<div style="position:absolute; top:12px; left:12px; width:28px; height:28px; border-top:3px solid #4ecdc4; border-left:3px solid #4ecdc4; border-radius:4px 0 0 0;"></div>
<div style="position:absolute; top:12px; right:12px; width:28px; height:28px; border-top:3px solid #5b8fff; border-right:3px solid #5b8fff; border-radius:0 4px 0 0;"></div>
<div style="position:absolute; bottom:12px; left:12px; width:28px; height:28px; border-bottom:3px solid #ff6b6b; border-left:3px solid #ff6b6b; border-radius:0 0 0 4px;"></div>
<div style="position:absolute; bottom:12px; right:12px; width:28px; height:28px; border-bottom:3px solid #f1c40f; border-right:3px solid #f1c40f; border-radius:0 0 4px 0;"></div>
<div style="width:100px; height:100px; border-radius:50%; background:linear-gradient(135deg,#ff6b6b,#ff8e53); display:flex; align-items:center; justify-content:center; font-size:48px; box-shadow:0 8px 24px rgba(255,107,107,.4);">🤍</div>
</div>
<div style="text-align:center;padding:12px 16px;">
<div style="display:inline-flex; align-items:center; gap:8px; background:#e8f9f5; border-radius:30px; padding:8px 18px; font-size:13px; font-weight:700; color:#4ecdc4; margin:8px 0;">✨ MAGICAL AI ACTIVE</div>
<div style="font-family:'Fredoka One',cursive; font-size:22px; color:#222;">Scanning your yummy treat...</div>
<div style="font-size:14px; color:#888;">Hold steady for the best score! ✨</div>
</div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='padding: 0 16px;'>", unsafe_allow_html=True)
    if st.button("📸 Snap & Analyse!", key="cam_snap", type="primary", use_container_width=True):
        nav("nutrition")
    st.markdown("</div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# BOTTOM NAV (Using 100% Native Streamlit Buttons)
# ═══════════════════════════════════════════════════════════════════════════════
def bottom_nav():
    tabs_def = [
        ("home",     "🏠", "HOME"),
        ("log",      "📋", "LOGS"),
        ("smilecam", "📷", "CAM"),
        ("badges",   "🏅", "BADGES"),
        ("profile",  "👤", "HERO"),
    ]
    
    st.markdown("<div class='bottom-nav-container'>", unsafe_allow_html=True)
    cols = st.columns(len(tabs_def))
    for i, (p, icon, label) in enumerate(tabs_def):
        with cols[i]:
            is_active = (st.session_state.page == p)
            color = "#ff6b6b" if is_active else "#bbb"
            
            st.markdown(f"""
            <style>
            div[class*="st-key-nav_{p}"] button {{
                color: {color} !important;
            }}
            div[class*="st-key-nav_{p}"] button p::first-line {{
                font-size: 22px !important;
            }}
            </style>
            """, unsafe_allow_html=True)
            
            if st.button(f"{icon}\n{label}", key=f"nav_{p}", use_container_width=True):
                nav(p)
                
    st.markdown("</div>", unsafe_allow_html=True)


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

bottom_nav()
