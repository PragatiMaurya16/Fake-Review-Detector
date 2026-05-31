# import streamlit as st
# import joblib
# import re
# import string
# import math
# import nltk
# from nltk.corpus import stopwords

# nltk.download("stopwords", quiet=True)

# st.set_page_config(
#     page_title="TrustedFriend AI • V3",
#     page_icon="🛡️",
#     layout="wide",
#     initial_sidebar_state="collapsed"
# )

# # ── Model ──────────────────────────────────────────────────────────────────────

# @st.cache_resource
# def load_model():
#     m = joblib.load("model/fake_review_model.pkl")
#     v = joblib.load("model/tfidf_vectorizer.pkl")
#     return m, v

# model, vectorizer = load_model()
# stop_words = set(stopwords.words("english"))

# def clean_text(text):
#     text = text.lower()
#     text = re.sub(r"http\S+", "", text)
#     text = re.sub(r"\d+", "", text)
#     text = text.translate(str.maketrans("", "", string.punctuation))
#     return " ".join([w for w in text.split() if w not in stop_words])

# def get_ai_explanation(review_text, is_fake, confidence, fake_prob, genuine_prob):
#     words = review_text.lower().split()
#     flags = []

#     spam_words = ["amazing", "best", "perfect", "incredible", "awesome", "unbelievable",
#                   "love", "fantastic", "outstanding", "excellent", "wonderful", "superb"]
#     promo_words = ["buy", "purchase", "recommend", "must have", "deal", "offer", "discount",
#                    "sale", "limited", "click", "order now", "great deal"]
#     vague_words = ["good", "nice", "okay", "fine", "decent", "alright", "great", "bad"]
#     repetition_check = len(words) > 0 and (len(set(words)) / len(words)) < 0.6

#     spam_hits  = [w for w in spam_words  if w in review_text.lower()]
#     promo_hits = [w for w in promo_words if w in review_text.lower()]
#     vague_hits = [w for w in vague_words if w in review_text.lower()]

#     if spam_hits:
#         flags.append(("🔴", "Hyperbolic Language", f"Detected superlatives: {', '.join(spam_hits[:3])}"))
#     if promo_hits:
#         flags.append(("🔴", "Promotional Tone", f"Marketing-style phrases found: {', '.join(promo_hits[:3])}"))
#     if repetition_check:
#         flags.append(("🟡", "Low Lexical Diversity", "Repetitive word usage detected — a hallmark of templated reviews"))
#     if len(words) < 8:
#         flags.append(("🟡", "Too Brief", "Very short reviews often lack genuine detail"))
#     if vague_hits and not spam_hits:
#         flags.append(("🟢", "Balanced Tone", "Review uses measured, realistic language"))
#     if len(words) >= 20 and not spam_hits:
#         flags.append(("🟢", "Sufficient Detail", "Review provides meaningful context and depth"))
#     if not flags:
#         if is_fake:
#             flags.append(("🟡", "Subtle Patterns", "Model detected subtle statistical patterns typical of synthetic reviews"))
#         else:
#             flags.append(("🟢", "Authentic Profile", "Review matches linguistic patterns of genuine user feedback"))

#     return flags

# # ── Theme & Modal State ────────────────────────────────────────────────────────

# if "dark_mode" not in st.session_state:
#     st.session_state.dark_mode = True
# if "active_modal" not in st.session_state:
#     st.session_state.active_modal = None

# # Only reset modal on the very first page load (not on every rerun)
# if "initialized" not in st.session_state:
#     st.session_state.initialized = True

# # ── CSS ────────────────────────────────────────────────────────────────────────

# def inject_css(dark):
#     if dark:
#         bg        = "#0a0a14"
#         bg2       = "#0f0f1e"
#         surface   = "rgba(255,255,255,0.04)"
#         border    = "rgba(255,255,255,0.09)"
#         text      = "#e8e8f0"
#         subtext   = "#8888aa"
#         accent    = "#7c5cfc"
#         accent2   = "#b06cff"
#         accent_rgb= "124,92,252"
#         good      = "#22c55e"
#         bad       = "#ef4444"
#         toggle_bg = "rgba(255,255,255,0.08)"
#         shadow    = "rgba(124,92,252,0.18)"
#         hero_from = "#1a0a3c"
#         hero_to   = "#0a0a14"
#         card_bg   = "rgba(255,255,255,0.035)"
#         input_bg  = "rgba(255,255,255,0.06)"
#         tag_bg    = "rgba(124,92,252,0.15)"
#     else:
#         bg        = "#f0f0f8"
#         bg2       = "#e8e8f5"
#         surface   = "rgba(255,255,255,0.75)"
#         border    = "rgba(0,0,0,0.08)"
#         text      = "#1a1a2e"
#         subtext   = "#555577"
#         accent    = "#6644ee"
#         accent2   = "#9944ee"
#         accent_rgb= "102,68,238"
#         good      = "#16a34a"
#         bad       = "#dc2626"
#         toggle_bg = "rgba(0,0,0,0.07)"
#         shadow    = "rgba(102,68,238,0.14)"
#         hero_from = "#ede9ff"
#         hero_to   = "#f0f0f8"
#         card_bg   = "rgba(255,255,255,0.72)"
#         input_bg  = "rgba(255,255,255,0.9)"
#         tag_bg    = "rgba(102,68,238,0.10)"

#     st.markdown(f"""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,400&display=swap');

# *, *::before, *::after {{ box-sizing: border-box; margin: 0; }}

# html, body, .stApp {{
#     background: {bg} !important;
#     font-family: 'DM Sans', sans-serif;
#     color: {text};
# }}

# #MainMenu, footer, header {{ visibility: hidden; }}
# .block-container {{ padding: 1rem 1.5rem 3rem; max-width: 1280px; }}

# ::-webkit-scrollbar {{ width: 6px; }}
# ::-webkit-scrollbar-track {{ background: transparent; }}
# ::-webkit-scrollbar-thumb {{ background: {accent}66; border-radius: 99px; }}

# .topbar {{
#     display: flex; align-items: center; justify-content: space-between;
#     padding: 14px 0 22px;
# }}
# .logo-mark {{
#     font-family: 'Syne', sans-serif;
#     font-size: 20px; font-weight: 800;
#     background: linear-gradient(135deg, {accent}, {accent2});
#     -webkit-background-clip: text; -webkit-text-fill-color: transparent;
#     letter-spacing: -0.5px;
# }}
# .version-tag {{
#     font-size: 11px; font-weight: 600;
#     background: {tag_bg};
#     color: {accent};
#     padding: 3px 9px; border-radius: 99px;
#     border: 1px solid {accent}33;
#     margin-left: 8px; vertical-align: middle;
# }}

# div[data-testid="column"] .stButton button.toggle-btn {{
#     background: {toggle_bg} !important;
#     border: 1px solid {border} !important;
#     border-radius: 99px !important;
#     padding: 6px 18px !important;
#     font-size: 13px !important;
#     color: {text} !important;
#     font-family: 'DM Sans', sans-serif !important;
#     transition: all .2s ease !important;
# }}

# .hero-wrap {{
#     background: linear-gradient(160deg, {hero_from}, {hero_to});
#     border: 1px solid {border};
#     border-radius: 28px;
#     padding: 56px 52px 48px;
#     margin-bottom: 28px;
#     position: relative;
#     overflow: hidden;
#     backdrop-filter: blur(16px);
#     -webkit-backdrop-filter: blur(16px);
# }}
# .hero-wrap::before {{
#     content: "";
#     position: absolute; inset: 0;
#     background:
#         radial-gradient(ellipse 60% 50% at 80% 20%, {accent}22, transparent),
#         radial-gradient(ellipse 40% 60% at 10% 80%, {accent2}11, transparent);
#     pointer-events: none;
# }}
# .hero-orbit {{
#     position: absolute; right: -60px; top: -60px;
#     width: 320px; height: 320px;
#     border-radius: 50%;
#     border: 1px solid {accent}22;
#     animation: spin 30s linear infinite;
# }}
# .hero-orbit::after {{
#     content: "";
#     position: absolute; top: 18px; left: 50%;
#     width: 10px; height: 10px;
#     border-radius: 50%;
#     background: {accent};
#     box-shadow: 0 0 16px {accent};
#     transform: translateX(-50%);
# }}
# @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
# .hero-orbit2 {{
#     position: absolute; right: -20px; top: -20px;
#     width: 200px; height: 200px;
#     border-radius: 50%;
#     border: 1px dashed {accent2}33;
#     animation: spin 20s linear infinite reverse;
# }}
# .hero-eyebrow {{
#     font-size: 11px; font-weight: 600;
#     letter-spacing: 2.5px; text-transform: uppercase;
#     color: {accent};
#     margin-bottom: 14px;
#     display: flex; align-items: center; gap: 8px;
# }}
# .hero-eyebrow::before {{
#     content: ""; display: inline-block;
#     width: 24px; height: 2px;
#     background: {accent}; border-radius: 2px;
# }}
# .hero-title {{
#     font-family: 'Syne', sans-serif;
#     font-size: clamp(36px, 5vw, 58px);
#     font-weight: 800;
#     line-height: 1.05;
#     letter-spacing: -1.5px;
#     color: {text};
#     margin-bottom: 16px;
# }}
# .hero-title span {{
#     background: linear-gradient(135deg, {accent}, {accent2});
#     -webkit-background-clip: text; -webkit-text-fill-color: transparent;
# }}
# .hero-sub {{
#     font-size: 17px; line-height: 1.6;
#     color: {subtext};
#     max-width: 500px;
#     margin-bottom: 28px;
# }}
# .hero-badges {{
#     display: flex; flex-wrap: wrap; gap: 10px;
# }}
# .badge {{
#     display: inline-flex; align-items: center; gap: 6px;
#     background: {card_bg};
#     border: 1px solid {border};
#     border-radius: 99px;
#     padding: 6px 14px;
#     font-size: 13px; font-weight: 500;
#     color: {subtext};
#     backdrop-filter: blur(8px);
# }}
# .badge strong {{ color: {text}; }}

# .glass {{
#     background: {card_bg};
#     backdrop-filter: blur(20px);
#     -webkit-backdrop-filter: blur(20px);
#     border: 1px solid {border};
#     border-radius: 22px;
#     padding: 28px;
#     box-shadow: 0 8px 32px {shadow};
# }}
# .glass-sm {{
#     background: {card_bg};
#     backdrop-filter: blur(12px);
#     -webkit-backdrop-filter: blur(12px);
#     border: 1px solid {border};
#     border-radius: 18px;
#     padding: 20px;
#     box-shadow: 0 4px 18px {shadow};
# }}

# .sec-head {{
#     font-family: 'Syne', sans-serif;
#     font-size: 13px; font-weight: 700;
#     letter-spacing: 2px; text-transform: uppercase;
#     color: {accent};
#     margin-bottom: 16px;
#     display: flex; align-items: center; gap: 10px;
# }}
# .sec-head::after {{
#     content: ""; flex: 1; height: 1px;
#     background: linear-gradient(90deg, {accent}44, transparent);
# }}

# .stTextArea textarea {{
#     background: {input_bg} !important;
#     border: 1.5px solid {border} !important;
#     border-radius: 14px !important;
#     color: {text} !important;
#     font-family: 'DM Sans', sans-serif !important;
#     font-size: 15px !important;
#     line-height: 1.6 !important;
#     padding: 14px 16px !important;
#     transition: border-color .2s !important;
#     resize: vertical !important;
#     backdrop-filter: blur(8px) !important;
# }}
# .stTextArea textarea:focus {{
#     border-color: {accent} !important;
#     box-shadow: 0 0 0 3px {accent}22 !important;
#     outline: none !important;
# }}
# .stTextArea textarea::placeholder {{ color: {subtext} !important; }}

# .stButton > button[kind="primary"], .stButton > button {{
#     background: linear-gradient(135deg, {accent}, {accent2}) !important;
#     color: white !important;
#     border: none !important;
#     border-radius: 14px !important;
#     padding: 14px 28px !important;
#     font-size: 15px !important;
#     font-weight: 600 !important;
#     font-family: 'DM Sans', sans-serif !important;
#     letter-spacing: 0.3px !important;
#     transition: all .25s ease !important;
#     box-shadow: 0 4px 20px {accent}44 !important;
# }}
# .stButton > button:hover {{
#     transform: translateY(-2px) !important;
#     box-shadow: 0 8px 28px {accent}66 !important;
# }}
# .stButton > button:active {{
#     transform: translateY(0) !important;
# }}

# .result-genuine {{
#     background: {good}11;
#     border: 1.5px solid {good}44;
#     border-radius: 18px; padding: 22px;
#     margin-bottom: 18px;
# }}
# .result-fake {{
#     background: {bad}11;
#     border: 1.5px solid {bad}44;
#     border-radius: 18px; padding: 22px;
#     margin-bottom: 18px;
# }}
# .result-headline {{
#     font-family: 'Syne', sans-serif;
#     font-size: 22px; font-weight: 800;
#     margin-bottom: 4px;
#     letter-spacing: -0.5px;
# }}
# .genuine-color {{ color: {good}; }}
# .fake-color {{ color: {bad}; }}

# .gauge-wrap {{
#     display: flex; flex-direction: column;
#     align-items: center; gap: 8px;
#     padding: 12px 0;
# }}
# .gauge-label {{
#     font-size: 13px; color: {subtext}; font-weight: 500;
# }}
# .gauge-value {{
#     font-family: 'Syne', sans-serif;
#     font-size: 34px; font-weight: 800;
#     color: {text};
# }}

# .prob-row {{ margin-bottom: 14px; }}
# .prob-header {{
#     display: flex; justify-content: space-between;
#     font-size: 13px; font-weight: 600; margin-bottom: 6px;
#     color: {subtext};
# }}
# .prob-header span:last-child {{ color: {text}; }}
# .prob-track {{
#     height: 10px; border-radius: 99px;
#     background: {border}; overflow: hidden;
# }}
# .prob-fill {{
#     height: 100%; border-radius: 99px;
#     transition: width 0.8s cubic-bezier(.16,1,.3,1);
# }}
# .fill-good {{ background: linear-gradient(90deg, {good}88, {good}); }}
# .fill-bad  {{ background: linear-gradient(90deg, {bad}88, {bad}); }}

# .flag-row {{
#     display: flex; align-items: flex-start; gap: 12px;
#     padding: 12px 0;
#     border-bottom: 1px solid {border};
# }}
# .flag-row:last-child {{ border-bottom: none; }}
# .flag-icon {{ font-size: 18px; line-height: 1; flex-shrink: 0; }}
# .flag-name {{
#     font-size: 13px; font-weight: 600; color: {text};
#     margin-bottom: 2px;
#     font-family: 'Syne', sans-serif;
# }}
# .flag-desc {{ font-size: 12px; color: {subtext}; line-height: 1.45; }}

# .sample-card {{
#     background: {card_bg};
#     border: 1px solid {border};
#     border-radius: 16px; padding: 16px 18px;
#     margin-bottom: 10px;
#     cursor: pointer;
#     transition: all .2s ease;
#     backdrop-filter: blur(8px);
#     position: relative;
#     overflow: hidden;
# }}
# .sample-card::before {{
#     content: ""; position: absolute;
#     left: 0; top: 0; bottom: 0; width: 3px;
#     border-radius: 3px 0 0 3px;
# }}
# .sample-card.genuine::before {{ background: {good}; }}
# .sample-card.fake::before    {{ background: {bad}; }}
# .sample-card:hover {{
#     border-color: {accent}55;
#     transform: translateX(3px);
#     box-shadow: 0 4px 16px {shadow};
# }}
# .sample-meta {{
#     font-size: 11px; font-weight: 600; letter-spacing: 1px;
#     text-transform: uppercase; margin-bottom: 6px;
# }}
# .sample-meta.genuine {{ color: {good}; }}
# .sample-meta.fake    {{ color: {bad}; }}
# .sample-text {{
#     font-size: 13px; line-height: 1.5; color: {subtext};
#     font-style: italic;
# }}

# .metric-grid {{
#     display: grid; grid-template-columns: 1fr 1fr;
#     gap: 12px;
# }}
# .metric-tile {{
#     background: {card_bg};
#     border: 1px solid {border};
#     border-radius: 16px; padding: 16px;
#     text-align: center;
#     backdrop-filter: blur(8px);
# }}
# .metric-tile-value {{
#     font-family: 'Syne', sans-serif;
#     font-size: 26px; font-weight: 800;
#     background: linear-gradient(135deg, {accent}, {accent2});
#     -webkit-background-clip: text; -webkit-text-fill-color: transparent;
#     margin-bottom: 4px;
#     letter-spacing: -1px;
# }}
# .metric-tile-label {{
#     font-size: 11px; font-weight: 600;
#     letter-spacing: 1.2px; text-transform: uppercase;
#     color: {subtext};
# }}

# .footer {{
#     margin-top: 48px;
#     background: {card_bg};
#     backdrop-filter: blur(16px);
#     border: 1px solid {border};
#     border-radius: 22px;
#     padding: 32px 36px;
# }}
# .footer-top {{
#     display: flex; justify-content: space-between;
#     align-items: flex-start;
#     padding-bottom: 24px;
#     border-bottom: 1px solid {border};
#     margin-bottom: 20px;
#     flex-wrap: wrap; gap: 20px;
# }}
# .footer-brand {{
#     font-family: 'Syne', sans-serif;
#     font-size: 18px; font-weight: 800;
#     background: linear-gradient(135deg, {accent}, {accent2});
#     -webkit-background-clip: text; -webkit-text-fill-color: transparent;
#     margin-bottom: 6px;
# }}
# .footer-tagline {{ font-size: 13px; color: {subtext}; }}
# .footer-bottom {{
#     display: flex; justify-content: space-between;
#     align-items: center; flex-wrap: wrap; gap: 10px;
# }}
# .footer-copy {{ font-size: 12px; color: {subtext}; }}
# .footer-stack {{ display: flex; gap: 8px; flex-wrap: wrap; }}
# .stack-pill {{
#     font-size: 11px; font-weight: 600;
#     background: {tag_bg};
#     color: {accent};
#     padding: 4px 10px;
#     border-radius: 99px;
#     border: 1px solid {accent}33;
# }}

# hr.styled {{
#     border: none; height: 1px;
#     background: linear-gradient(90deg, transparent, {border}, transparent);
#     margin: 28px 0;
# }}

# .stTextArea label {{ display: none; }}
# div[data-testid="stVerticalBlock"] {{ gap: 0 !important; }}
# .stMarkdown p {{ margin: 0; }}
# </style>
# """, unsafe_allow_html=True)

# dark = st.session_state.dark_mode
# inject_css(dark)

# # ── Top bar ───────────────────────────────────────────────────────────────────

# col_logo, col_toggle = st.columns([6, 1])
# with col_logo:
#     st.markdown(
#         '<div class="topbar">'
#         '<span class="logo-mark">🛡️ TrustedFriend AI</span>'
#         '<span class="version-tag">V3</span>'
#         '</div>',
#         unsafe_allow_html=True
#     )
# with col_toggle:
#     label = "☀️ Light" if dark else "🌙 Dark"
#     if st.button(label, key="theme_btn"):
#         st.session_state.dark_mode = not st.session_state.dark_mode
#         st.rerun()

# # ── Hero ──────────────────────────────────────────────────────────────────────

# st.markdown("""
# <div class="hero-wrap">
#     <div class="hero-orbit"></div>
#     <div class="hero-orbit2"></div>
#     <div class="hero-eyebrow">Powered by ML · NLP · TF-IDF</div>
#     <div class="hero-title">
#         Detect <span>Fake Reviews</span><br>Before They Mislead
#     </div>
#     <p class="hero-sub">
#         Advanced Natural Language Processing and Logistic Regression trained on 3.1M+ reviews
#         to expose deceptive, manipulative, and AI-generated content in seconds.
#     </p>
#     <div class="hero-badges">
#         <div class="badge">🎯 <strong>88.94%</strong> Accuracy</div>
#         <div class="badge">⚡ <strong>10K</strong> TF-IDF Features</div>
#         <div class="badge">📊 <strong>3.1M+</strong> Reviews Trained</div>
#         <div class="badge">🏆 <strong>89%</strong> Weighted F1</div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # ── Main layout ───────────────────────────────────────────────────────────────

# left, right = st.columns([1.55, 1], gap="large")

# # ══════════════════════════════════════════════════════════════════════════════
# # LEFT COLUMN
# # ══════════════════════════════════════════════════════════════════════════════

# with left:

#     # ── Analyzer card ─────────────────────────────────────────────────────────
#     st.markdown('<div class="glass">', unsafe_allow_html=True)
#     st.markdown('<div class="sec-head">🔎 ANALYZE A REVIEW</div>', unsafe_allow_html=True)

#     review = st.text_area(
#         "review_input",
#         height=200,
#         placeholder="Paste or type a product review here to check its authenticity…",
#         label_visibility="collapsed"
#     )

#     run = st.button("✨ Analyze Review", use_container_width=True)
#     st.markdown("</div>", unsafe_allow_html=True)

#     # ── Results ───────────────────────────────────────────────────────────────
#     if run and review.strip():

#         # ── Input validation ──────────────────────────────────────────────
#         words = review.strip().split()
#         cleaned_check = clean_text(review)
        
#         is_gibberish = (
#             len(words) < 4 or
#             len(cleaned_check.strip()) < 10 or
#             not any(c.isalpha() for c in review) or
#             len(set(words)) == 1 or
#             all(w.lower() in ["hello","hi","hiii","hey","oyee","yrr","yo","ok",
#                                "okay","hmm","lol","haha","nice","bhai","what","aree","good","bad",
#                                "wow","omg","bruh","bro","sis","sup"] 
#                 for w in words)
#         )

#         if is_gibberish:
#             st.markdown("""
#             <div class="result-fake">
#                 <div class="result-headline fake-color">⚠️ Invalid Input</div>
#                 <div style="font-size:13px;color:var(--sub,#888);margin-top:4px;">
#                     Please enter a meaningful product review to analyze. 
#                     Greetings, single words, or random text cannot be evaluated.
#                 </div>
#             </div>
#             """, unsafe_allow_html=True)
        
#         else:
#             cleaned  = clean_text(review)
#             vec      = vectorizer.transform([cleaned])
#             pred     = model.predict(vec)[0]
#             probs    = model.predict_proba(vec)[0]
#             fake_p   = round(probs[0] * 100, 1)
#             genuine_p= round(probs[1] * 100, 1)
#             conf     = round(max(probs) * 100, 1)
#             is_fake  = pred == 0

#             verdict_class = "result-fake" if is_fake else "result-genuine"
#             verdict_label = "🚨 Fake Review Detected" if is_fake else "✅ Genuine Review Detected"
#             verdict_color = "fake-color" if is_fake else "genuine-color"
#             risk_text     = "High Risk — treat with caution" if is_fake else "Low Risk — appears authentic"

#             st.markdown(f"""
#             <div class="{verdict_class}">
#                 <div class="result-headline {verdict_color}">{verdict_label}</div>
#                 <div style="font-size:13px;color:var(--sub,#888);margin-top:4px;">{risk_text}</div>
#             </div>
#             """, unsafe_allow_html=True)

#             g1, g2 = st.columns([1, 1.2])

#             with g1:
#                 r = 70
#                 cx, cy = 100, 95
#                 circumference = math.pi * r
#                 dash = (conf / 100) * circumference
#                 color = "#ef4444" if is_fake else "#22c55e"
#                 needle_angle = -90 + (conf / 100) * 180
#                 nx = cx + 62 * math.cos(math.radians(needle_angle))
#                 ny = cy + 62 * math.sin(math.radians(needle_angle))

#                 st.markdown(f"""
#                 <div class="glass-sm" style="margin-top:0;">
#                 <div class="gauge-wrap">
#                 <svg width="200" height="120" viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg">
#                   <defs>
#                     <linearGradient id="gArc" x1="0%" y1="0%" x2="100%" y2="0%">
#                       <stop offset="0%" stop-color="{color}44"/>
#                       <stop offset="100%" stop-color="{color}"/>
#                     </linearGradient>
#                   </defs>
#                   <path d="M {cx-r},95 A {r},{r} 0 0,1 {cx+r},95"
#                         fill="none" stroke="rgba(128,128,128,0.18)" stroke-width="12"
#                         stroke-linecap="round"/>
#                   <path d="M {cx-r},95 A {r},{r} 0 0,1 {cx+r},95"
#                         fill="none" stroke="url(#gArc)" stroke-width="12"
#                         stroke-linecap="round"
#                         stroke-dasharray="{dash:.1f} {circumference:.1f}"
#                         stroke-dashoffset="0"/>
#                   <line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}"
#                         stroke="{color}" stroke-width="2.5" stroke-linecap="round"
#                         opacity="0.85"/>
#                   <circle cx="{cx}" cy="{cy}" r="5" fill="{color}"/>
#                   <text x="{cx-r-4}" y="115" font-size="10" fill="rgba(128,128,128,0.7)" text-anchor="middle">0</text>
#                   <text x="{cx}" y="30" font-size="10" fill="rgba(128,128,128,0.7)" text-anchor="middle">50</text>
#                   <text x="{cx+r+4}" y="115" font-size="10" fill="rgba(128,128,128,0.7)" text-anchor="middle">100</text>
#                 </svg>
#                 <div class="gauge-value">{conf}%</div>
#                 <div class="gauge-label">Confidence Score</div>
#                 </div>
#                 </div>
#                 """, unsafe_allow_html=True)

#             with g2:
#                 st.markdown(f"""
#                 <div class="glass-sm" style="margin-top:0;">
#                 <div class="sec-head" style="font-size:11px;margin-bottom:14px;">PROBABILITIES</div>

#                 <div class="prob-row">
#                   <div class="prob-header">
#                     <span>✅ Genuine</span>
#                     <span>{genuine_p}%</span>
#                   </div>
#                   <div class="prob-track">
#                     <div class="prob-fill fill-good" style="width:{genuine_p}%;"></div>
#                   </div>
#                 </div>

#                 <div class="prob-row" style="margin-bottom:0;">
#                   <div class="prob-header">
#                     <span>🚨 Fake</span>
#                     <span>{fake_p}%</span>
#                   </div>
#                   <div class="prob-track">
#                     <div class="prob-fill fill-bad" style="width:{fake_p}%;"></div>
#                   </div>
#                 </div>
#                 </div>
#                 """, unsafe_allow_html=True)

#             # AI Explanation Panel
#             st.markdown("<br>", unsafe_allow_html=True)
#             flags = get_ai_explanation(review, is_fake, conf, fake_p, genuine_p)

#             st.markdown('<div class="glass">', unsafe_allow_html=True)
#             st.markdown('<div class="sec-head">🧠 AI EXPLANATION</div>', unsafe_allow_html=True)

#             for icon, name, desc in flags:
#                 st.markdown(f"""
#                 <div class="flag-row">
#                   <div class="flag-icon">{icon}</div>
#                   <div>
#                     <div class="flag-name">{name}</div>
#                     <div class="flag-desc">{desc}</div>
#                   </div>
#                 </div>
#                 """, unsafe_allow_html=True)

#             st.markdown('</div>', unsafe_allow_html=True)

#     elif run:
#         st.markdown("""<div style="background:#d4b800;border:1px solid #b39a00;border-radius:10px;padding:14px 18px;display:flex;align-items:center;gap:10px;margin-top:8px;"><span style='font-size:17px;'>⚠️</span><span style='font-size:14px;font-weight:500;color:#1a1500;'>Please enter a review to analyze.</span></div>""", unsafe_allow_html=True)

#     # ── Sample gallery ────────────────────────────────────────────────────────
#     st.markdown("<br>", unsafe_allow_html=True)
#     st.markdown('<div class="glass">', unsafe_allow_html=True)
#     st.markdown('<div class="sec-head">📌 SAMPLE REVIEW GALLERY</div>', unsafe_allow_html=True)

#     samples = [
#         ("fake",    "Likely Fake",    "This is a terrible product .The pieces don't fit together it just falls right off"),
#         ("genuine", "Likely Genuine", "Battery life is solid — about 6 hours of screen-on time. Build quality feels premium but the camera is only average in low light."),
#         ("fake",    "Likely Fake",    "This item is so cute but I don't like it"),
#         ("genuine", "Likely Genuine", "Delivery was 2 days late but packaging was intact. The size runs small — I'd recommend sizing up."),
#         ("fake",    "Likely Fake",    "Shitt,This is not the product!!!"),
#         ("genuine", "Likely Genuine", "Good noise cancellation but the ear cups get warm after 45 minutes. Sound is clear and bass is present without being overpowering."),
#     ]

#     for kind, label, text in samples:
#         st.markdown(f"""
#         <div class="sample-card {kind}">
#             <div class="sample-meta {kind}">{label}</div>
#             <div class="sample-text">"{text}"</div>
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)


# # ══════════════════════════════════════════════════════════════════════════════
# # RIGHT COLUMN
# # ══════════════════════════════════════════════════════════════════════════════

# with right:

#     # ── Model metrics ─────────────────────────────────────────────────────────
#     st.markdown('<div class="glass">', unsafe_allow_html=True)
#     st.markdown('<div class="sec-head">📊 MODEL PERFORMANCE</div>', unsafe_allow_html=True)
#     st.markdown("""
#     <div class="metric-grid">
#         <div class="metric-tile">
#             <div class="metric-tile-value">88.94%</div>
#             <div class="metric-tile-label">Accuracy</div>
#         </div>
#         <div class="metric-tile">
#             <div class="metric-tile-value">89%</div>
#             <div class="metric-tile-label">Weighted F1</div>
#         </div>
#         <div class="metric-tile">
#             <div class="metric-tile-value">3.1M+</div>
#             <div class="metric-tile-label">Training Reviews</div>
#         </div>
#         <div class="metric-tile">
#             <div class="metric-tile-value">10K</div>
#             <div class="metric-tile-label">TF-IDF Features</div>
#         </div>
#     </div>
#     """, unsafe_allow_html=True)
#     st.markdown("</div>", unsafe_allow_html=True)

#     st.markdown("<br>", unsafe_allow_html=True)

#     # ── What AI checks ────────────────────────────────────────────────────────
#     st.markdown('<div class="glass">', unsafe_allow_html=True)
#     st.markdown('<div class="sec-head">🧠 WHAT THE AI CHECKS</div>', unsafe_allow_html=True)

#     checks = [
#         ("🔴", "Spam & Hyperbolic Language",   "Extreme superlatives and unrealistic praise"),
#         ("🟠", "Promotional Tone",              "Marketing phrases inserted into review copy"),
#         ("🟡", "Lexical Diversity",             "Repetitive wording patterns in templated text"),
#         ("🔵", "Review Authenticity",           "Cross-referenced against trained review profiles"),
#         ("🟣", "Manipulative Phrasing",         "Emotional triggers designed to influence purchases"),
#         ("🟢", "Specificity & Detail",          "Genuine reviews mention concrete product features"),
#     ]

#     for icon, name, desc in checks:
#         st.markdown(f"""
#         <div class="flag-row">
#           <div class="flag-icon">{icon}</div>
#           <div>
#             <div class="flag-name">{name}</div>
#             <div class="flag-desc">{desc}</div>
#           </div>
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)

#     st.markdown("<br>", unsafe_allow_html=True)

#     # ── How it works ──────────────────────────────────────────────────────────
#     st.markdown('<div class="glass-sm">', unsafe_allow_html=True)
#     st.markdown('<div class="sec-head" style="font-size:11px;">🔬 HOW IT WORKS</div>', unsafe_allow_html=True)

#     steps = [
#         ("01", "Input",     "Raw review text entered by user"),
#         ("02", "Clean",     "Lowercase · strip URLs · remove stopwords"),
#         ("03", "Vectorize", "TF-IDF with 10,000 n-gram features"),
#         ("04", "Classify",  "Logistic Regression with probability output"),
#         ("05", "Explain",   "Heuristic signal flags for interpretability"),
#     ]

#     for num, title, desc in steps:
#         st.markdown(f"""
#         <div style="display:flex;gap:12px;align-items:flex-start;padding:9px 0;
#                     border-bottom:1px solid rgba(128,128,128,0.12);">
#           <div style="font-family:'Syne',sans-serif;font-size:11px;font-weight:800;
#                       color:#7c5cfc;min-width:26px;padding-top:2px;">{num}</div>
#           <div>
#             <div style="font-size:13px;font-weight:600;margin-bottom:2px;">{title}</div>
#             <div style="font-size:12px;color:rgba(128,128,128,0.8);">{desc}</div>
#           </div>
#         </div>
#         """, unsafe_allow_html=True)

#     st.markdown("</div>", unsafe_allow_html=True)


# # ── Footer ────────────────────────────────────────────────────────────────────

# st.markdown("""
# <div class="footer">
#     <div class="footer-top">
#         <div>
#             <div class="footer-brand">🛡️ TrustedFriend AI</div>
#             <div class="footer-tagline">Fighting fake reviews with Machine Learning & NLP</div>
#         </div>
#     </div>
#     <div class="footer-bottom">
#         <div class="footer-copy">© 2025 TrustedFriend AI · Built with Love, Passion and Python</div>
#         <div class="footer-stack">
#             <span class="stack-pill">Accuracy 88.94%</span>
#             <span class="stack-pill">F1 89%</span>
#             <span class="stack-pill">3.1M+ Reviews</span>
#         </div>
#     </div>
# </div>
# """, unsafe_allow_html=True)

# # ── Footer link buttons ───────────────────────────────────────────────────────

# fc1, fc2, fc3, fc4, fc5 = st.columns([1,1,1,1,4])
# with fc1:
#     if st.button("📄 Docs", key="btn_docs", use_container_width=True):
#         st.session_state.active_modal = "docs"
#         st.rerun()
# with fc2:
#     if st.button("💻 GitHub", key="btn_github", use_container_width=True):
#         st.session_state.active_modal = "github"
#         st.rerun()
# with fc3:
#     if st.button("🗃️ Dataset", key="btn_dataset", use_container_width=True):
#         st.session_state.active_modal = "dataset"
#         st.rerun()
# with fc4:
#     if st.button("👤 About", key="btn_about", use_container_width=True):
#         st.session_state.active_modal = "about"
#         st.rerun()

# # ── Dialogs ───────────────────────────────────────────────────────────────────

# @st.dialog("📄 Documentation", width="large")
# def dialog_docs():
#     st.caption("How to set up, run, and extend TrustedFriend AI")
#     st.divider()

#     st.markdown("#### 📦 Requirements")
#     st.markdown("- Python 3.8 or higher\n- Libraries: streamlit, scikit-learn, nltk, joblib")

#     st.markdown("#### ⚙️ Installation")
#     st.code("pip install streamlit scikit-learn nltk joblib", language="bash")
#     st.markdown("Place your model files inside a `model/` folder:\n- `model/fake_review_model.pkl`\n- `model/tfidf_vectorizer.pkl`")
#     st.code("streamlit run app_v3.py", language="bash")

#     st.markdown("#### 🔬 Pipeline Steps")
#     steps = ["Input — raw review text",
#              "Clean — lowercase, remove URLs & stopwords",
#              "Vectorize — TF-IDF with 10,000 features",
#              "Classify — Logistic Regression",
#              "Explain — heuristic signal flags"]
#     st.markdown("\n".join(f"→ {s}  " for s in steps))  
#     st.markdown("<br>", unsafe_allow_html=True) 

#     st.markdown("#### 🏷️ Output Labels")
#     st.markdown("- Label **1** → Genuine review\n- Label **0** → Fake / deceptive review")

#     st.divider()
#     if st.button("✕  Close", key="close_docs", use_container_width=True):
#         st.session_state.active_modal = None
#         st.rerun()


# @st.dialog("💻 GitHub Repository", width="large")
# def dialog_github():
#     st.caption("Source code, model training scripts, and contribution guide")
#     st.divider()

#     st.markdown("#### 📁 Repository Structure")
#     st.markdown("")
#     files = [
#         ("app.py",                    "Main Streamlit application"),
#         ("model/fake_review_model.pkl",  "Trained Logistic Regression model"),
#         ("model/tfidf_vectorizer.pkl",   "Fitted TF-IDF vectorizer"),
#         ("train_model.py",                  "Model training script"),
#         ("requirements.txt",             "Python dependencies"),
#     ]
#     for fname, desc in files:
#         st.markdown(f"- `{fname}` — {desc}")

#     st.markdown("")
#     st.markdown("#### 🤝 How to Contribute")
#     st.markdown("")
#     st.markdown("- Fork the repository and create a new feature branch")
#     st.markdown("- Submit a pull request with a clear description")
#     st.markdown("- All contributions welcome: UI, model upgrades, bug fixes")

#     st.markdown("")
#     st.markdown("#### 🛠️ Tech Stack")
#     st.markdown("")
#     st.markdown("""
# | Area | Technology |
# |---|---|
# | **Frontend** | Streamlit + custom CSS |
# | **NLP** | NLTK stopword removal |
# | **ML** | scikit-learn + TF-IDF |
# | **Serialization** | joblib |
# """)

#     st.divider()
#     if st.button("✕  Close", key="close_github", use_container_width=True):
#         st.session_state.active_modal = None
#         st.rerun()


# @st.dialog("🗃️ Dataset Information", width="large")
# def dialog_dataset():
#     st.caption("Training data sources and statistics")
#     st.divider()

#     c1, c2, c3 = st.columns(3)
#     c1.metric("Total Reviews", "3.1M+")
#     c2.metric("TF-IDF Features", "10,000")
#     c3.metric("Class Balance", "~50 / 50")

#     st.markdown("")
#     st.markdown("#### 📂 Data Sources")
#     st.markdown("")
#     st.markdown("- Amazon product reviews (verified vs. unverified purchase signals)")
#     st.markdown("- Yelp review challenge dataset")
#     st.markdown("- Synthetically generated spam reviews for class balance")

#     st.markdown("")
#     st.markdown("#### 🔧 Preprocessing Steps")
#     st.markdown("")
#     st.markdown("- Lowercasing and punctuation removal")
#     st.markdown("- URL and number stripping")
#     st.markdown("- English stopword removal via NLTK")
#     st.markdown("- TF-IDF vectorization with unigram + bigram features")

#     st.markdown("")
#     st.markdown("#### 🏷️ Label Definition")
#     st.markdown("")
#     st.markdown("- **Fake (0):** Incentivized, templated, or synthetically generated reviews")
#     st.markdown("- **Genuine (1):** Verified organic reviews with natural linguistic variation")

#     st.divider()
#     if st.button("✕  Close", key="close_dataset", use_container_width=True):
#         st.session_state.active_modal = None
#         st.rerun()


# @st.dialog("👤 About TrustedFriend AI", width="large")
# def dialog_about():
#     st.caption("Project vision, mission, and model details")
#     st.divider()

#     st.info(
#         "TrustedFriend AI was built to tackle one of e-commerce's biggest trust problems — "
#         "fake reviews that mislead consumers and harm honest sellers. NLP and Machine Learning "
#         "give anyone the power to verify a review instantly."
#     )

#     c1, c2, c3, c4 = st.columns(4)
#     c1.metric("Accuracy",      "88.94%")
#     c2.metric("Weighted F1",   "89%")
#     c3.metric("Training Data", "3.1M+")
#     c4.metric("Features",      "10,000")

#     st.markdown("")
#     st.markdown("#### 🤖 Model Details")
#     st.markdown("")
#     st.markdown("- **Algorithm:** Logistic Regression (scikit-learn)")
#     st.markdown("- **Features:** TF-IDF with 10,000 unigram + bigram tokens")
#     st.markdown("- **Training set:** 3.1M+ labelled reviews")
#     st.markdown("- **Evaluation:** Stratified 80 / 20 train-test split")

#     st.markdown("")
#     st.markdown("#### 📋 Version History")
#     st.markdown("")
#     st.markdown("- **V1** — Basic classifier with minimal UI")
#     st.markdown("- **V2** — Improved layout, confidence score display")
#     st.markdown("- **V3** — Glassmorphism UI, SVG gauge, AI explanation panel, dark/light mode, dialogs")

#     st.divider()
#     if st.button("✕  Close", key="close_about", use_container_width=True):
#         st.session_state.active_modal = None
#         st.rerun()


# # ── Open correct dialog ───────────────────────────────────────────────────────

# if st.session_state.active_modal == "docs":
#     dialog_docs()
# elif st.session_state.active_modal == "github":
#     dialog_github()
# elif st.session_state.active_modal == "dataset":
#     dialog_dataset()
# elif st.session_state.active_modal == "about":
#     dialog_about()

import streamlit as st
import joblib
import re
import string
import math
import nltk
from nltk.corpus import stopwords

nltk.download("stopwords", quiet=True)

st.set_page_config(
    page_title="TrustedFriend AI • V3",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Model ──────────────────────────────────────────────────────────────────────

@st.cache_resource
def load_model():
    m = joblib.load("model/fake_review_model.pkl")
    v = joblib.load("model/tfidf_vectorizer.pkl")
    return m, v

model, vectorizer = load_model()
stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"\d+", "", text)
    text = text.translate(str.maketrans("", "", string.punctuation))
    return " ".join([w for w in text.split() if w not in stop_words])

def get_ai_explanation(review_text, is_fake, confidence, fake_prob, genuine_prob):
    words = review_text.lower().split()
    flags = []

    spam_words = ["amazing", "best", "perfect", "incredible", "awesome", "unbelievable",
                  "love", "fantastic", "outstanding", "excellent", "wonderful", "superb"]
    promo_words = ["buy", "purchase", "recommend", "must have", "deal", "offer", "discount",
                   "sale", "limited", "click", "order now", "great deal"]
    vague_words = ["good", "nice", "okay", "fine", "decent", "alright", "great", "bad"]
    repetition_check = len(words) > 0 and (len(set(words)) / len(words)) < 0.6

    spam_hits  = [w for w in spam_words  if w in review_text.lower()]
    promo_hits = [w for w in promo_words if w in review_text.lower()]
    vague_hits = [w for w in vague_words if w in review_text.lower()]

    if spam_hits:
        flags.append(("🔴", "Hyperbolic Language", f"Detected superlatives: {', '.join(spam_hits[:3])}"))
    if promo_hits:
        flags.append(("🔴", "Promotional Tone", f"Marketing-style phrases found: {', '.join(promo_hits[:3])}"))
    if repetition_check:
        flags.append(("🟡", "Low Lexical Diversity", "Repetitive word usage detected — a hallmark of templated reviews"))
    if len(words) < 8:
        flags.append(("🟡", "Too Brief", "Very short reviews often lack genuine detail"))
    if vague_hits and not spam_hits:
        flags.append(("🟢", "Balanced Tone", "Review uses measured, realistic language"))
    if len(words) >= 20 and not spam_hits:
        flags.append(("🟢", "Sufficient Detail", "Review provides meaningful context and depth"))
    if not flags:
        if is_fake:
            flags.append(("🟡", "Subtle Patterns", "Model detected subtle statistical patterns typical of synthetic reviews"))
        else:
            flags.append(("🟢", "Authentic Profile", "Review matches linguistic patterns of genuine user feedback"))

    return flags

# ── Theme & Modal State ────────────────────────────────────────────────────────

if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True
if "active_modal" not in st.session_state:
    st.session_state.active_modal = None

# Only reset modal on the very first page load (not on every rerun)
if "initialized" not in st.session_state:
    st.session_state.initialized = True

# ── CSS ────────────────────────────────────────────────────────────────────────

def inject_css(dark):
    if dark:
        bg        = "#0a0a14"
        bg2       = "#0f0f1e"
        surface   = "rgba(255,255,255,0.04)"
        border    = "rgba(255,255,255,0.09)"
        text      = "#e8e8f0"
        subtext   = "#8888aa"
        accent    = "#7c5cfc"
        accent2   = "#b06cff"
        accent_rgb= "124,92,252"
        good      = "#22c55e"
        bad       = "#ef4444"
        toggle_bg = "rgba(255,255,255,0.08)"
        shadow    = "rgba(124,92,252,0.18)"
        hero_from = "#1a0a3c"
        hero_to   = "#0a0a14"
        card_bg   = "rgba(255,255,255,0.035)"
        input_bg  = "rgba(255,255,255,0.06)"
        tag_bg    = "rgba(124,92,252,0.15)"
    else:
        bg        = "#f0f0f8"
        bg2       = "#e8e8f5"
        surface   = "rgba(255,255,255,0.75)"
        border    = "rgba(0,0,0,0.08)"
        text      = "#1a1a2e"
        subtext   = "#555577"
        accent    = "#6644ee"
        accent2   = "#9944ee"
        accent_rgb= "102,68,238"
        good      = "#16a34a"
        bad       = "#dc2626"
        toggle_bg = "rgba(0,0,0,0.07)"
        shadow    = "rgba(102,68,238,0.14)"
        hero_from = "#ede9ff"
        hero_to   = "#f0f0f8"
        card_bg   = "rgba(255,255,255,0.72)"
        input_bg  = "rgba(255,255,255,0.9)"
        tag_bg    = "rgba(102,68,238,0.10)"

    st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,400&display=swap');

*, *::before, *::after {{ box-sizing: border-box; margin: 0; }}

html, body, .stApp {{
    background: {bg} !important;
    font-family: 'DM Sans', sans-serif;
    color: {text};
}}

#MainMenu, footer, header {{ visibility: hidden; }}
.block-container {{ padding: 1rem 1.5rem 3rem; max-width: 1280px; }}

::-webkit-scrollbar {{ width: 6px; }}
::-webkit-scrollbar-track {{ background: transparent; }}
::-webkit-scrollbar-thumb {{ background: {accent}66; border-radius: 99px; }}

.topbar {{
    display: flex; align-items: center; justify-content: space-between;
    padding: 14px 0 22px;
}}
.logo-mark {{
    font-family: 'Syne', sans-serif;
    font-size: 20px; font-weight: 800;
    background: linear-gradient(135deg, {accent}, {accent2});
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    letter-spacing: -0.5px;
}}
.version-tag {{
    font-size: 11px; font-weight: 600;
    background: {tag_bg};
    color: {accent};
    padding: 3px 9px; border-radius: 99px;
    border: 1px solid {accent}33;
    margin-left: 8px; vertical-align: middle;
}}

div[data-testid="column"] .stButton button.toggle-btn {{
    background: {toggle_bg} !important;
    border: 1px solid {border} !important;
    border-radius: 99px !important;
    padding: 6px 18px !important;
    font-size: 13px !important;
    color: {text} !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all .2s ease !important;
}}

.hero-wrap {{
    background: linear-gradient(160deg, {hero_from}, {hero_to});
    border: 1px solid {border};
    border-radius: 28px;
    padding: 56px 52px 48px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
}}
.hero-wrap::before {{
    content: "";
    position: absolute; inset: 0;
    background:
        radial-gradient(ellipse 60% 50% at 80% 20%, {accent}22, transparent),
        radial-gradient(ellipse 40% 60% at 10% 80%, {accent2}11, transparent);
    pointer-events: none;
}}
.hero-orbit {{
    position: absolute; right: -60px; top: -60px;
    width: 320px; height: 320px;
    border-radius: 50%;
    border: 1px solid {accent}22;
    animation: spin 30s linear infinite;
}}
.hero-orbit::after {{
    content: "";
    position: absolute; top: 18px; left: 50%;
    width: 10px; height: 10px;
    border-radius: 50%;
    background: {accent};
    box-shadow: 0 0 16px {accent};
    transform: translateX(-50%);
}}
@keyframes spin {{ to {{ transform: rotate(360deg); }} }}
.hero-orbit2 {{
    position: absolute; right: -20px; top: -20px;
    width: 200px; height: 200px;
    border-radius: 50%;
    border: 1px dashed {accent2}33;
    animation: spin 20s linear infinite reverse;
}}
.hero-eyebrow {{
    font-size: 11px; font-weight: 600;
    letter-spacing: 2.5px; text-transform: uppercase;
    color: {accent};
    margin-bottom: 14px;
    display: flex; align-items: center; gap: 8px;
}}
.hero-eyebrow::before {{
    content: ""; display: inline-block;
    width: 24px; height: 2px;
    background: {accent}; border-radius: 2px;
}}
.hero-title {{
    font-family: 'Syne', sans-serif;
    font-size: clamp(36px, 5vw, 58px);
    font-weight: 800;
    line-height: 1.05;
    letter-spacing: -1.5px;
    color: {text};
    margin-bottom: 16px;
}}
.hero-title span {{
    background: linear-gradient(135deg, {accent}, {accent2});
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
}}
.hero-sub {{
    font-size: 17px; line-height: 1.6;
    color: {subtext};
    max-width: 500px;
    margin-bottom: 28px;
}}
.hero-badges {{
    display: flex; flex-wrap: wrap; gap: 10px;
}}
.badge {{
    display: inline-flex; align-items: center; gap: 6px;
    background: {card_bg};
    border: 1px solid {border};
    border-radius: 99px;
    padding: 6px 14px;
    font-size: 13px; font-weight: 500;
    color: {subtext};
    backdrop-filter: blur(8px);
}}
.badge strong {{ color: {text}; }}

.glass {{
    background: {card_bg};
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid {border};
    border-radius: 22px;
    padding: 28px;
    box-shadow: 0 8px 32px {shadow};
}}
.glass-sm {{
    background: {card_bg};
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid {border};
    border-radius: 18px;
    padding: 20px;
    box-shadow: 0 4px 18px {shadow};
}}

.sec-head {{
    font-family: 'Syne', sans-serif;
    font-size: 13px; font-weight: 700;
    letter-spacing: 2px; text-transform: uppercase;
    color: {accent};
    margin-bottom: 16px;
    display: flex; align-items: center; gap: 10px;
}}
.sec-head::after {{
    content: ""; flex: 1; height: 1px;
    background: linear-gradient(90deg, {accent}44, transparent);
}}

.stTextArea textarea {{
    background: {input_bg} !important;
    border: 1.5px solid {border} !important;
    border-radius: 14px !important;
    color: {text} !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 15px !important;
    line-height: 1.6 !important;
    padding: 14px 16px !important;
    transition: border-color .2s !important;
    resize: vertical !important;
    backdrop-filter: blur(8px) !important;
}}
.stTextArea textarea:focus {{
    border-color: {accent} !important;
    box-shadow: 0 0 0 3px {accent}22 !important;
    outline: none !important;
}}
.stTextArea textarea::placeholder {{ color: {subtext} !important; }}

.stButton > button[kind="primary"], .stButton > button {{
    background: linear-gradient(135deg, {accent}, {accent2}) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 14px 28px !important;
    font-size: 15px !important;
    font-weight: 600 !important;
    font-family: 'DM Sans', sans-serif !important;
    letter-spacing: 0.3px !important;
    transition: all .25s ease !important;
    box-shadow: 0 4px 20px {accent}44 !important;
}}
.stButton > button:hover {{
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 28px {accent}66 !important;
}}
.stButton > button:active {{
    transform: translateY(0) !important;
}}

.result-genuine {{
    background: {good}11;
    border: 1.5px solid {good}44;
    border-radius: 18px; padding: 22px;
    margin-bottom: 18px;
}}
.result-fake {{
    background: {bad}11;
    border: 1.5px solid {bad}44;
    border-radius: 18px; padding: 22px;
    margin-bottom: 18px;
}}
.result-headline {{
    font-family: 'Syne', sans-serif;
    font-size: 22px; font-weight: 800;
    margin-bottom: 4px;
    letter-spacing: -0.5px;
}}
.genuine-color {{ color: {good}; }}
.fake-color {{ color: {bad}; }}

.gauge-wrap {{
    display: flex; flex-direction: column;
    align-items: center; gap: 8px;
    padding: 12px 0;
}}
.gauge-label {{
    font-size: 13px; color: {subtext}; font-weight: 500;
}}
.gauge-value {{
    font-family: 'Syne', sans-serif;
    font-size: 34px; font-weight: 800;
    color: {text};
}}

.prob-row {{ margin-bottom: 14px; }}
.prob-header {{
    display: flex; justify-content: space-between;
    font-size: 13px; font-weight: 600; margin-bottom: 6px;
    color: {subtext};
}}
.prob-header span:last-child {{ color: {text}; }}
.prob-track {{
    height: 10px; border-radius: 99px;
    background: {border}; overflow: hidden;
}}
.prob-fill {{
    height: 100%; border-radius: 99px;
    transition: width 0.8s cubic-bezier(.16,1,.3,1);
}}
.fill-good {{ background: linear-gradient(90deg, {good}88, {good}); }}
.fill-bad  {{ background: linear-gradient(90deg, {bad}88, {bad}); }}

.flag-row {{
    display: flex; align-items: flex-start; gap: 12px;
    padding: 12px 0;
    border-bottom: 1px solid {border};
}}
.flag-row:last-child {{ border-bottom: none; }}
.flag-icon {{ font-size: 18px; line-height: 1; flex-shrink: 0; }}
.flag-name {{
    font-size: 13px; font-weight: 600; color: {text};
    margin-bottom: 2px;
    font-family: 'Syne', sans-serif;
}}
.flag-desc {{ font-size: 12px; color: {subtext}; line-height: 1.45; }}

.sample-card {{
    background: {card_bg};
    border: 1px solid {border};
    border-radius: 16px; padding: 16px 18px;
    margin-bottom: 10px;
    cursor: pointer;
    transition: all .2s ease;
    backdrop-filter: blur(8px);
    position: relative;
    overflow: hidden;
}}
.sample-card::before {{
    content: ""; position: absolute;
    left: 0; top: 0; bottom: 0; width: 3px;
    border-radius: 3px 0 0 3px;
}}
.sample-card.genuine::before {{ background: {good}; }}
.sample-card.fake::before    {{ background: {bad}; }}
.sample-card:hover {{
    border-color: {accent}55;
    transform: translateX(3px);
    box-shadow: 0 4px 16px {shadow};
}}
.sample-meta {{
    font-size: 11px; font-weight: 600; letter-spacing: 1px;
    text-transform: uppercase; margin-bottom: 6px;
}}
.sample-meta.genuine {{ color: {good}; }}
.sample-meta.fake    {{ color: {bad}; }}
.sample-text {{
    font-size: 13px; line-height: 1.5; color: {subtext};
    font-style: italic;
}}

.metric-grid {{
    display: grid; grid-template-columns: 1fr 1fr;
    gap: 12px;
}}
.metric-tile {{
    background: {card_bg};
    border: 1px solid {border};
    border-radius: 16px; padding: 16px;
    text-align: center;
    backdrop-filter: blur(8px);
}}
.metric-tile-value {{
    font-family: 'Syne', sans-serif;
    font-size: 26px; font-weight: 800;
    background: linear-gradient(135deg, {accent}, {accent2});
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: 4px;
    letter-spacing: -1px;
}}
.metric-tile-label {{
    font-size: 11px; font-weight: 600;
    letter-spacing: 1.2px; text-transform: uppercase;
    color: {subtext};
}}

.footer {{
    margin-top: 48px;
    background: {card_bg};
    backdrop-filter: blur(16px);
    border: 1px solid {border};
    border-radius: 22px;
    padding: 32px 36px;
}}
.footer-top {{
    display: flex; justify-content: space-between;
    align-items: flex-start;
    padding-bottom: 24px;
    border-bottom: 1px solid {border};
    margin-bottom: 20px;
    flex-wrap: wrap; gap: 20px;
}}
.footer-brand {{
    font-family: 'Syne', sans-serif;
    font-size: 18px; font-weight: 800;
    background: linear-gradient(135deg, {accent}, {accent2});
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
    margin-bottom: 6px;
}}
.footer-tagline {{ font-size: 13px; color: {subtext}; }}
.footer-bottom {{
    display: flex; justify-content: space-between;
    align-items: center; flex-wrap: wrap; gap: 10px;
}}
.footer-copy {{ font-size: 12px; color: {subtext}; }}
.footer-stack {{ display: flex; gap: 8px; flex-wrap: wrap; }}
.stack-pill {{
    font-size: 11px; font-weight: 600;
    background: {tag_bg};
    color: {accent};
    padding: 4px 10px;
    border-radius: 99px;
    border: 1px solid {accent}33;
}}

hr.styled {{
    border: none; height: 1px;
    background: linear-gradient(90deg, transparent, {border}, transparent);
    margin: 28px 0;
}}

.stTextArea label {{ display: none; }}
div[data-testid="stVerticalBlock"] {{ gap: 0 !important; }}
.stMarkdown p {{ margin: 0; }}
</style>
""", unsafe_allow_html=True)

dark = st.session_state.dark_mode
inject_css(dark)

# ── Top bar ───────────────────────────────────────────────────────────────────

col_logo, col_toggle = st.columns([6, 1])
with col_logo:
    st.markdown(
        '<div class="topbar">'
        '<span class="logo-mark">🛡️ TrustedFriend AI</span>'
        '<span class="version-tag">V3</span>'
        '</div>',
        unsafe_allow_html=True
    )
with col_toggle:
    label = "☀️ Light" if dark else "🌙 Dark"
    if st.button(label, key="theme_btn"):
        st.session_state.dark_mode = not st.session_state.dark_mode
        st.rerun()

# ── Hero ──────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="hero-wrap">
    <div class="hero-orbit"></div>
    <div class="hero-orbit2"></div>
    <div class="hero-eyebrow">Powered by ML · NLP · TF-IDF</div>
    <div class="hero-title">
        Detect <span>Fake Reviews</span><br>Before They Mislead
    </div>
    <p class="hero-sub">
        Advanced Natural Language Processing and Logistic Regression trained on 3.1M+ reviews
        to expose deceptive, manipulative, and AI-generated content in seconds.
    </p>
    <div class="hero-badges">
        <div class="badge">🎯 <strong>88.94%</strong> Accuracy</div>
        <div class="badge">⚡ <strong>10K</strong> TF-IDF Features</div>
        <div class="badge">📊 <strong>3.1M+</strong> Reviews Trained</div>
        <div class="badge">🏆 <strong>89%</strong> Weighted F1</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Main layout ───────────────────────────────────────────────────────────────

left, right = st.columns([1.55, 1], gap="large")

# ══════════════════════════════════════════════════════════════════════════════
# LEFT COLUMN
# ══════════════════════════════════════════════════════════════════════════════

with left:

    # ── Analyzer card ─────────────────────────────────────────────────────────
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="sec-head">🔎 ANALYZE A REVIEW</div>', unsafe_allow_html=True)

    review = st.text_area(
        "review_input",
        height=200,
        placeholder="Paste or type a product review here to check its authenticity…",
        label_visibility="collapsed"
    )

    run = st.button("✨ Analyze Review", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

    # ── Results ───────────────────────────────────────────────────────────────
    if run and review.strip():

        # ── Input validation ──────────────────────────────────────────────
        words = review.strip().split()
        cleaned_check = clean_text(review)
        
        is_gibberish = (
            len(words) < 4 or
            len(cleaned_check.strip()) < 10 or
            not any(c.isalpha() for c in review) or
            len(set(words)) == 1 or
            all(w.lower() in ["hello","hi","hiii","hey","oyee","yrr","yo","ok",
                               "okay","hmm","lol","haha","nice","bhai","what","aree","good","bad",
                               "wow","omg","bruh","bro","sis","sup"] 
                for w in words)
        )

        if is_gibberish:
            st.markdown("""
            <div class="result-fake">
                <div class="result-headline fake-color">⚠️ Invalid Input</div>
                <div style="font-size:13px;color:var(--sub,#888);margin-top:4px;">
                    Please enter a meaningful product review to analyze. 
                    Greetings, single words, or random text cannot be evaluated.
                </div>
            </div>
            """, unsafe_allow_html=True)
        
        else:
            cleaned  = clean_text(review)
            vec      = vectorizer.transform([cleaned])
            pred     = model.predict(vec)[0]
            probs    = model.predict_proba(vec)[0]
            fake_p   = round(probs[0] * 100, 1)
            genuine_p= round(probs[1] * 100, 1)
            conf     = round(max(probs) * 100, 1)
            is_fake  = pred == 0

            verdict_class = "result-fake" if is_fake else "result-genuine"
            verdict_label = "🚨 Fake Review Detected" if is_fake else "✅ Genuine Review Detected"
            verdict_color = "fake-color" if is_fake else "genuine-color"
            risk_text     = "High Risk — treat with caution" if is_fake else "Low Risk — appears authentic"

            st.markdown(f"""
            <div class="{verdict_class}">
                <div class="result-headline {verdict_color}">{verdict_label}</div>
                <div style="font-size:13px;color:var(--sub,#888);margin-top:4px;">{risk_text}</div>
            </div>
            """, unsafe_allow_html=True)

            g1, g2 = st.columns([1, 1.2])

            with g1:
                r = 70
                cx, cy = 100, 95
                circumference = math.pi * r
                dash = (conf / 100) * circumference
                color = "#ef4444" if is_fake else "#22c55e"
                needle_angle = -90 + (conf / 100) * 180
                nx = cx + 62 * math.cos(math.radians(needle_angle))
                ny = cy + 62 * math.sin(math.radians(needle_angle))

                st.markdown(f"""
                <div class="glass-sm" style="margin-top:0;">
                <div class="gauge-wrap">
                <svg width="200" height="120" viewBox="0 0 200 120" xmlns="http://www.w3.org/2000/svg">
                  <defs>
                    <linearGradient id="gArc" x1="0%" y1="0%" x2="100%" y2="0%">
                      <stop offset="0%" stop-color="{color}44"/>
                      <stop offset="100%" stop-color="{color}"/>
                    </linearGradient>
                  </defs>
                  <path d="M {cx-r},95 A {r},{r} 0 0,1 {cx+r},95"
                        fill="none" stroke="rgba(128,128,128,0.18)" stroke-width="12"
                        stroke-linecap="round"/>
                  <path d="M {cx-r},95 A {r},{r} 0 0,1 {cx+r},95"
                        fill="none" stroke="url(#gArc)" stroke-width="12"
                        stroke-linecap="round"
                        stroke-dasharray="{dash:.1f} {circumference:.1f}"
                        stroke-dashoffset="0"/>
                  <line x1="{cx}" y1="{cy}" x2="{nx:.1f}" y2="{ny:.1f}"
                        stroke="{color}" stroke-width="2.5" stroke-linecap="round"
                        opacity="0.85"/>
                  <circle cx="{cx}" cy="{cy}" r="5" fill="{color}"/>
                  <text x="{cx-r-4}" y="115" font-size="10" fill="rgba(128,128,128,0.7)" text-anchor="middle">0</text>
                  <text x="{cx}" y="30" font-size="10" fill="rgba(128,128,128,0.7)" text-anchor="middle">50</text>
                  <text x="{cx+r+4}" y="115" font-size="10" fill="rgba(128,128,128,0.7)" text-anchor="middle">100</text>
                </svg>
                <div class="gauge-value">{conf}%</div>
                <div class="gauge-label">Confidence Score</div>
                </div>
                </div>
                """, unsafe_allow_html=True)

            with g2:
                st.markdown(f"""
                <div class="glass-sm" style="margin-top:0;">
                <div class="sec-head" style="font-size:11px;margin-bottom:14px;">PROBABILITIES</div>

                <div class="prob-row">
                  <div class="prob-header">
                    <span>✅ Genuine</span>
                    <span>{genuine_p}%</span>
                  </div>
                  <div class="prob-track">
                    <div class="prob-fill fill-good" style="width:{genuine_p}%;"></div>
                  </div>
                </div>

                <div class="prob-row" style="margin-bottom:0;">
                  <div class="prob-header">
                    <span>🚨 Fake</span>
                    <span>{fake_p}%</span>
                  </div>
                  <div class="prob-track">
                    <div class="prob-fill fill-bad" style="width:{fake_p}%;"></div>
                  </div>
                </div>
                </div>
                """, unsafe_allow_html=True)

            # AI Explanation Panel
            st.markdown("<br>", unsafe_allow_html=True)
            flags = get_ai_explanation(review, is_fake, conf, fake_p, genuine_p)

            st.markdown('<div class="glass">', unsafe_allow_html=True)
            st.markdown('<div class="sec-head">🧠 AI EXPLANATION</div>', unsafe_allow_html=True)

            for icon, name, desc in flags:
                st.markdown(f"""
                <div class="flag-row">
                  <div class="flag-icon">{icon}</div>
                  <div>
                    <div class="flag-name">{name}</div>
                    <div class="flag-desc">{desc}</div>
                  </div>
                </div>
                """, unsafe_allow_html=True)

            st.markdown('</div>', unsafe_allow_html=True)

    elif run:
        st.markdown("""<div style="background:#f5e030;border:1px solid #d4c000;border-radius:10px;padding:14px 18px;display:flex;align-items:center;gap:10px;margin-top:8px;"><span style='font-size:17px;'>⚠️</span><span style='font-size:14px;font-weight:500;color:#2a2000;'>Please enter a review to analyze.</span></div>""", unsafe_allow_html=True)

    # ── Sample gallery ────────────────────────────────────────────────────────
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="sec-head">📌 SAMPLE REVIEW GALLERY</div>', unsafe_allow_html=True)

    samples = [
        ("fake",    "Likely Fake",    "This is a terrible product .The pieces don't fit together it just falls right off"),
        ("genuine", "Likely Genuine", "Battery life is solid — about 6 hours of screen-on time. Build quality feels premium but the camera is only average in low light."),
        ("fake",    "Likely Fake",    "This item is so cute but I don't like it"),
        ("genuine", "Likely Genuine", "Delivery was 2 days late but packaging was intact. The size runs small — I'd recommend sizing up."),
        ("fake",    "Likely Fake",    "Shitt,This is not the product!!!"),
        ("genuine", "Likely Genuine", "Good noise cancellation but the ear cups get warm after 45 minutes. Sound is clear and bass is present without being overpowering."),
    ]

    for kind, label, text in samples:
        st.markdown(f"""
        <div class="sample-card {kind}">
            <div class="sample-meta {kind}">{label}</div>
            <div class="sample-text">"{text}"</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# RIGHT COLUMN
# ══════════════════════════════════════════════════════════════════════════════

with right:

    # ── Model metrics ─────────────────────────────────────────────────────────
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="sec-head">📊 MODEL PERFORMANCE</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="metric-grid">
        <div class="metric-tile">
            <div class="metric-tile-value">88.94%</div>
            <div class="metric-tile-label">Accuracy</div>
        </div>
        <div class="metric-tile">
            <div class="metric-tile-value">89%</div>
            <div class="metric-tile-label">Weighted F1</div>
        </div>
        <div class="metric-tile">
            <div class="metric-tile-value">3.1M+</div>
            <div class="metric-tile-label">Training Reviews</div>
        </div>
        <div class="metric-tile">
            <div class="metric-tile-value">10K</div>
            <div class="metric-tile-label">TF-IDF Features</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── What AI checks ────────────────────────────────────────────────────────
    st.markdown('<div class="glass">', unsafe_allow_html=True)
    st.markdown('<div class="sec-head">🧠 WHAT THE AI CHECKS</div>', unsafe_allow_html=True)

    checks = [
        ("🔴", "Spam & Hyperbolic Language",   "Extreme superlatives and unrealistic praise"),
        ("🟠", "Promotional Tone",              "Marketing phrases inserted into review copy"),
        ("🟡", "Lexical Diversity",             "Repetitive wording patterns in templated text"),
        ("🔵", "Review Authenticity",           "Cross-referenced against trained review profiles"),
        ("🟣", "Manipulative Phrasing",         "Emotional triggers designed to influence purchases"),
        ("🟢", "Specificity & Detail",          "Genuine reviews mention concrete product features"),
    ]

    for icon, name, desc in checks:
        st.markdown(f"""
        <div class="flag-row">
          <div class="flag-icon">{icon}</div>
          <div>
            <div class="flag-name">{name}</div>
            <div class="flag-desc">{desc}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── How it works ──────────────────────────────────────────────────────────
    st.markdown('<div class="glass-sm">', unsafe_allow_html=True)
    st.markdown('<div class="sec-head" style="font-size:11px;">🔬 HOW IT WORKS</div>', unsafe_allow_html=True)

    steps = [
        ("01", "Input",     "Raw review text entered by user"),
        ("02", "Clean",     "Lowercase · strip URLs · remove stopwords"),
        ("03", "Vectorize", "TF-IDF with 10,000 n-gram features"),
        ("04", "Classify",  "Logistic Regression with probability output"),
        ("05", "Explain",   "Heuristic signal flags for interpretability"),
    ]

    for num, title, desc in steps:
        st.markdown(f"""
        <div style="display:flex;gap:12px;align-items:flex-start;padding:9px 0;
                    border-bottom:1px solid rgba(128,128,128,0.12);">
          <div style="font-family:'Syne',sans-serif;font-size:11px;font-weight:800;
                      color:#7c5cfc;min-width:26px;padding-top:2px;">{num}</div>
          <div>
            <div style="font-size:13px;font-weight:600;margin-bottom:2px;">{title}</div>
            <div style="font-size:12px;color:rgba(128,128,128,0.8);">{desc}</div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


# ── Footer ────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="footer">
    <div class="footer-top">
        <div>
            <div class="footer-brand">🛡️ TrustedFriend AI</div>
            <div class="footer-tagline">Fighting fake reviews with Machine Learning & NLP</div>
        </div>
    </div>
    <div class="footer-bottom">
        <div class="footer-copy">© 2025 TrustedFriend AI · Built with Love, Passion and Python</div>
        <div class="footer-stack">
            <span class="stack-pill">Accuracy 88.94%</span>
            <span class="stack-pill">F1 89%</span>
            <span class="stack-pill">3.1M+ Reviews</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# ── Footer link buttons ───────────────────────────────────────────────────────

fc1, fc2, fc3, fc4, fc5 = st.columns([1,1,1,1,4])
with fc1:
    if st.button("📄 Docs", key="btn_docs", use_container_width=True):
        st.session_state.active_modal = "docs"
        st.rerun()
with fc2:
    if st.button("💻 GitHub", key="btn_github", use_container_width=True):
        st.session_state.active_modal = "github"
        st.rerun()
with fc3:
    if st.button("🗃️ Dataset", key="btn_dataset", use_container_width=True):
        st.session_state.active_modal = "dataset"
        st.rerun()
with fc4:
    if st.button("👤 About", key="btn_about", use_container_width=True):
        st.session_state.active_modal = "about"
        st.rerun()

# ── Dialogs ───────────────────────────────────────────────────────────────────

@st.dialog("📄 Documentation", width="large")
def dialog_docs():
    st.caption("How to set up, run, and extend TrustedFriend AI")
    st.divider()

    st.markdown("#### 📦 Requirements")
    st.markdown("- Python 3.8 or higher\n- Libraries: streamlit, scikit-learn, nltk, joblib")

    st.markdown("#### ⚙️ Installation")
    st.code("pip install streamlit scikit-learn nltk joblib", language="bash")
    st.markdown("Place your model files inside a `model/` folder:\n- `model/fake_review_model.pkl`\n- `model/tfidf_vectorizer.pkl`")
    st.code("streamlit run app_v3.py", language="bash")

    st.markdown("#### 🔬 Pipeline Steps")
    steps = ["Input — raw review text",
             "Clean — lowercase, remove URLs & stopwords",
             "Vectorize — TF-IDF with 10,000 features",
             "Classify — Logistic Regression",
             "Explain — heuristic signal flags"]
    st.markdown("\n".join(f"→ {s}  " for s in steps))  
    st.markdown("<br>", unsafe_allow_html=True) 

    st.markdown("#### 🏷️ Output Labels")
    st.markdown("- Label **1** → Genuine review\n- Label **0** → Fake / deceptive review")

    st.divider()
    if st.button("✕  Close", key="close_docs", use_container_width=True):
        st.session_state.active_modal = None
        st.rerun()


@st.dialog("💻 GitHub Repository", width="large")
def dialog_github():
    st.caption("Source code, model training scripts, and contribution guide")
    st.divider()

    st.markdown("#### 📁 Repository Structure")
    st.markdown("")
    files = [
        ("app.py",                    "Main Streamlit application"),
        ("model/fake_review_model.pkl",  "Trained Logistic Regression model"),
        ("model/tfidf_vectorizer.pkl",   "Fitted TF-IDF vectorizer"),
        ("train_model.py",                  "Model training script"),
        ("requirements.txt",             "Python dependencies"),
    ]
    for fname, desc in files:
        st.markdown(f"- `{fname}` — {desc}")

    st.markdown("")
    st.markdown("#### 🤝 How to Contribute")
    st.markdown("")
    st.markdown("- Fork the repository and create a new feature branch")
    st.markdown("- Submit a pull request with a clear description")
    st.markdown("- All contributions welcome: UI, model upgrades, bug fixes")

    st.markdown("")
    st.markdown("#### 🛠️ Tech Stack")
    st.markdown("")
    st.markdown("""
| Area | Technology |
|---|---|
| **Frontend** | Streamlit + custom CSS |
| **NLP** | NLTK stopword removal |
| **ML** | scikit-learn + TF-IDF |
| **Serialization** | joblib |
""")

    st.divider()
    if st.button("✕  Close", key="close_github", use_container_width=True):
        st.session_state.active_modal = None
        st.rerun()


@st.dialog("🗃️ Dataset Information", width="large")
def dialog_dataset():
    st.caption("Training data sources and statistics")
    st.divider()

    c1, c2, c3 = st.columns(3)
    c1.metric("Total Reviews", "3.1M+")
    c2.metric("TF-IDF Features", "10,000")
    c3.metric("Class Balance", "~50 / 50")

    st.markdown("")
    st.markdown("#### 📂 Data Sources")
    st.markdown("")
    st.markdown("- Amazon product reviews (verified vs. unverified purchase signals)")
    st.markdown("- Yelp review challenge dataset")
    st.markdown("- Synthetically generated spam reviews for class balance")

    st.markdown("")
    st.markdown("#### 🔧 Preprocessing Steps")
    st.markdown("")
    st.markdown("- Lowercasing and punctuation removal")
    st.markdown("- URL and number stripping")
    st.markdown("- English stopword removal via NLTK")
    st.markdown("- TF-IDF vectorization with unigram + bigram features")

    st.markdown("")
    st.markdown("#### 🏷️ Label Definition")
    st.markdown("")
    st.markdown("- **Fake (0):** Incentivized, templated, or synthetically generated reviews")
    st.markdown("- **Genuine (1):** Verified organic reviews with natural linguistic variation")

    st.divider()
    if st.button("✕  Close", key="close_dataset", use_container_width=True):
        st.session_state.active_modal = None
        st.rerun()


@st.dialog("👤 About TrustedFriend AI", width="large")
def dialog_about():
    st.caption("Project vision, mission, and model details")
    st.divider()

    st.info(
        "TrustedFriend AI was built to tackle one of e-commerce's biggest trust problems — "
        "fake reviews that mislead consumers and harm honest sellers. NLP and Machine Learning "
        "give anyone the power to verify a review instantly."
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Accuracy",      "88.94%")
    c2.metric("Weighted F1",   "89%")
    c3.metric("Training Data", "3.1M+")
    c4.metric("Features",      "10,000")

    st.markdown("")
    st.markdown("#### 🤖 Model Details")
    st.markdown("")
    st.markdown("- **Algorithm:** Logistic Regression (scikit-learn)")
    st.markdown("- **Features:** TF-IDF with 10,000 unigram + bigram tokens")
    st.markdown("- **Training set:** 3.1M+ labelled reviews")
    st.markdown("- **Evaluation:** Stratified 80 / 20 train-test split")

    st.markdown("")
    st.markdown("#### 📋 Version History")
    st.markdown("")
    st.markdown("- **V1** — Basic classifier with minimal UI")
    st.markdown("- **V2** — Improved layout, confidence score display")
    st.markdown("- **V3** — Glassmorphism UI, SVG gauge, AI explanation panel, dark/light mode, dialogs")

    st.divider()
    if st.button("✕  Close", key="close_about", use_container_width=True):
        st.session_state.active_modal = None
        st.rerun()


# ── Open correct dialog ───────────────────────────────────────────────────────

if st.session_state.active_modal == "docs":
    dialog_docs()
elif st.session_state.active_modal == "github":
    dialog_github()
elif st.session_state.active_modal == "dataset":
    dialog_dataset()
elif st.session_state.active_modal == "about":
    dialog_about()