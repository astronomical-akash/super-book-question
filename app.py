"""
app.py  — NEET Question Bank  |  Streamlit Dashboard
=====================================================
Pages:
  🏠 Home         — stats overview
  🔧 Run Pipeline — select MD file, run pipeline, live log
  📖 Quiz Viewer  — browse, edit, delete & manage extracted questions
"""

import os, re, json, glob, copy, shutil, subprocess, sys
from html import escape as html_escape
from pathlib import Path
from datetime import datetime

import streamlit as st

# ── Config ────────────────────────────────────────────────────
ROOT          = Path(__file__).parent
BIOLOGY_DIR   = ROOT / "MTG_NEET_Biology_output"
CHEMISTRY_DIR = ROOT / "MTG_NEET_Chemistry_output"
PHYSICS_DIR   = ROOT / "MTG_NEET_Physics_output"
PIPELINE      = ROOT / "pipeline2.py"

QTYPES     = ["standard", "assertion_reason", "match_the_following", "statement_based", "diagram_based"]
DIFFS      = ["Easy", "Medium", "Hard"]
OPT_IDS    = ["a", "b", "c", "d"]
IMG_EXTS   = ["jpg", "jpeg", "png", "gif", "webp", "svg"]

st.set_page_config(
    page_title="NEET Question Bank",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── CSS ───────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
  html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
  #MainMenu, footer { visibility: hidden; }

  section[data-testid="stSidebar"] { background: #0f172a; }
  section[data-testid="stSidebar"] * { color: #cbd5e1 !important; }

  .stat-card {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    border: 1px solid #334155; border-radius: 12px;
    padding: 20px 24px; text-align: center; color: #f1f5f9;
  }
  .stat-num { font-size: 2.4rem; font-weight: 700; color: #38bdf8; }
  .stat-lbl { font-size: 0.85rem; color: #94a3b8; margin-top: 4px; }

  .q-card {
    background: #1e293b; border: 1px solid #334155;
    border-radius: 10px; padding: 16px 20px; margin-bottom: 10px; color: #e2e8f0;
  }
  .q-type-badge {
    display: inline-block; padding: 2px 10px; border-radius: 20px;
    font-size: 0.72rem; font-weight: 600; letter-spacing: 0.5px;
    text-transform: uppercase; background: #334155; color: #7dd3fc; margin-bottom: 6px;
  }
  .q-source { font-size: 0.78rem; color: #64748b; margin-top: 4px; }
  .option-row { padding: 5px 0; color: #cbd5e1; font-size: 0.9rem; }
  .option-correct { color: #4ade80 !important; font-weight: 600; }
  .option-letter { font-weight: 700; color: #7dd3fc; margin-right: 8px; }
  .explanation-box {
    background: #0f172a; border-left: 3px solid #38bdf8;
    border-radius: 6px; padding: 10px 14px; margin-top: 10px;
    font-size: 0.88rem; color: #94a3b8;
  }
  .edit-panel {
    background: #0f172a; border: 1px solid #1e3a5f;
    border-radius: 10px; padding: 20px; margin-top: 8px;
  }
  .log-box {
    background: #0a0f1a; border: 1px solid #1e293b; border-radius: 8px;
    padding: 16px; font-family: 'Courier New', monospace; font-size: 0.8rem;
    color: #a3e635; max-height: 420px; overflow-y: auto;
    white-space: pre-wrap; word-break: break-all;
  }
  .pill {
    display: inline-block; padding: 3px 12px; border-radius: 20px;
    font-size: 0.78rem; font-weight: 600; background: #0f4c75;
    color: #7dd3fc; margin-right: 6px;
  }
  .pill-green  { background: #14532d; color: #4ade80; }
  .pill-yellow { background: #422006; color: #fbbf24; }
  .pill-red    { background: #4c0519; color: #f87171; }
  .main-header {
    background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0c1a2e 100%);
    border: 1px solid #1e3a5f; border-radius: 14px;
    padding: 28px 32px; margin-bottom: 28px;
  }
  .main-header h1 { color: #f1f5f9; font-size: 2rem; margin: 0; }
  .main-header p  { color: #64748b; margin: 6px 0 0; }
  div[data-testid="stExpander"] { border: 1px solid #334155 !important; border-radius:8px !important; }
  .stButton>button { border-radius: 6px; font-weight: 500; }
  .section-label { font-size:0.75rem; color:#475569; font-weight:600; text-transform:uppercase; letter-spacing:0.5px; margin-bottom:4px; }
</style>
""", unsafe_allow_html=True)


# ── JSON utilities ────────────────────────────────────────────

def read_json_file(path: str) -> dict | None:
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except Exception:
        return None

def write_json_file(path: str, data: dict):
    data["metadata"]["total_questions"] = len(data.get("questions", []))
    Path(path).write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8"
    )
    load_json.clear()

def save_question_to_file(json_path: str, updated_q: dict):
    """Overwrite one question by id in a JSON file."""
    data = read_json_file(json_path)
    if not data:
        return False
    for i, q in enumerate(data["questions"]):
        if q["id"] == updated_q["id"]:
            data["questions"][i] = updated_q
            break
    else:
        return False
    write_json_file(json_path, data)
    return True

def delete_question_from_file(json_path: str, q_id: str):
    """Remove a question by id from a JSON file and re-index."""
    data = read_json_file(json_path)
    if not data:
        return False
    data["questions"] = [q for q in data["questions"] if q["id"] != q_id]
    # Re-index ids sequentially
    for i, q in enumerate(data["questions"]):
        q["id"] = f"q{i+1}"
    write_json_file(json_path, data)
    return True

def save_uploaded_image(uploaded_file, chapter_dir: Path) -> str:
    """Save an uploaded file to chapter_dir/images/, return relative filename."""
    img_dir = chapter_dir / "images"
    img_dir.mkdir(exist_ok=True)
    dest = img_dir / uploaded_file.name
    # Avoid overwriting: append suffix if exists
    stem, ext = dest.stem, dest.suffix
    counter = 1
    while dest.exists():
        dest = img_dir / f"{stem}_{counter}{ext}"
        counter += 1
    dest.write_bytes(uploaded_file.getbuffer())
    return f"images/{dest.name}"

# ── Cached loaders ────────────────────────────────────────────

@st.cache_data(ttl=10)
def load_json(path: str) -> dict | None:
    return read_json_file(path)

@st.cache_data(ttl=30)
def get_all_md_files():
    files = []
    for d in [BIOLOGY_DIR, CHEMISTRY_DIR, PHYSICS_DIR]:
        for f in sorted(glob.glob(str(d / "**" / "*.md"), recursive=True)):
            p = Path(f)
            subject = "Biology" if "Biology" in str(d) else ("Chemistry" if "Chemistry" in str(d) else "Physics")
            folder  = p.parent.name
            m = re.match(r'^(\d+)_(.*)', folder)
            ch_num  = m.group(1) if m else "?"
            ch_name = m.group(2).replace("_", " ") if m else folder
            json_file = p.parent / f"{p.stem}_questions.json"
            files.append({
                "path":    str(f),
                "subject": subject,
                "ch_num":  ch_num,
                "ch_name": ch_name,
                "label":   f"Ch.{ch_num} — {ch_name}",
                "done":    json_file.exists(),
                "json":    str(json_file) if json_file.exists() else None
            })
    return files

def get_done_stats():
    files = get_all_md_files()
    total = len(files)
    done  = sum(1 for f in files if f["done"])
    qs    = 0
    for f in files:
        if f["json"]:
            d = load_json(f["json"])
            if d:
                qs += d.get("metadata", {}).get("total_questions", 0)
    return total, done, qs

# ── Colour helpers ───────────────────────────────────────────
def type_color(qtype: str) -> str:
    return {
        "standard":            "#3b82f6",
        "assertion_reason":    "#a855f7",
        "match_the_following": "#f59e0b",
        "statement_based":     "#10b981",
        "diagram_based":       "#ef4444",
    }.get(qtype, "#64748b")


# ══════════════════════════════════════════════════════════════
#  QUESTION EDITOR  (full form)
# ══════════════════════════════════════════════════════════════

def render_editor(q: dict, json_path: str, chapter_dir: Path, unique_key: str):
    """
    Renders a full edit form for a question.
    On save, writes back to `json_path`.
    """
    q_id = q["id"]

    # ── We use a form so all widgets submit together ──────────
    with st.form(key=f"form_{unique_key}"):
        st.markdown('<div class="edit-panel">', unsafe_allow_html=True)

        # ── Row 1: type / difficulty / answer / source ────────
        c1, c2, c3, c4 = st.columns([2, 1.5, 1.5, 2])
        qtype = c1.selectbox("Type", QTYPES, index=QTYPES.index(q.get("type", "standard")),
                              key=f"type_{unique_key}")
        diff  = c2.selectbox("Difficulty", DIFFS,
                              index=DIFFS.index(q.get("difficulty", "Medium")),
                              key=f"diff_{unique_key}")
        ans   = c3.selectbox("Correct Answer", OPT_IDS,
                              index=OPT_IDS.index(q.get("answer", "a")),
                              key=f"ans_{unique_key}")
        src   = c4.text_input("Source / Year", value=q.get("source", ""),
                               key=f"src_{unique_key}")

        st.markdown("---")

        # ── Question text & LaTeX ─────────────────────────────
        qt  = st.text_area("Question Text (plain)", value=q.get("question_text", ""),
                            height=80, key=f"qt_{unique_key}")
        ql  = st.text_area("Question LaTeX ($...$)", value=q.get("question_latex", ""),
                            height=80, key=f"ql_{unique_key}")

        # ── Question image ────────────────────────────────────
        q_has_img = st.checkbox("Question has image",
                                value=bool(q.get("has_image")),
                                key=f"qhi_{unique_key}")
        q_img_file  = None
        q_alt_text  = ""
        existing_q_img = (q.get("media") or {}).get("url", "") if q.get("has_image") else ""
        if q_has_img:
            qi_c1, qi_c2 = st.columns([3, 2])
            q_img_file = qi_c1.file_uploader("Upload question image",
                                              type=IMG_EXTS, key=f"qimg_{unique_key}")
            q_alt_text = qi_c2.text_input("Alt text",
                                           value=(q.get("media") or {}).get("alt_text", ""),
                                           key=f"qalt_{unique_key}")
            if existing_q_img:
                abs_path = chapter_dir / existing_q_img
                if abs_path.exists():
                    qi_c1.image(str(abs_path), width=220, caption="Current image")
                else:
                    qi_c1.caption(f"Current: `{existing_q_img}`")

        st.markdown("---")

        # ── Options ───────────────────────────────────────────
        st.markdown("**Options**")
        opts = q.get("options", [{"id": x, "text": "", "latex": "", "has_image": False, "image": None}
                                   for x in OPT_IDS])
        new_opts = []
        for opt in opts:
            oid = opt.get("id", "?")
            st.markdown(f'<div class="section-label">Option {oid.upper()}</div>', unsafe_allow_html=True)
            oc1, oc2 = st.columns(2)
            ot = oc1.text_input(f"Text", value=opt.get("text", ""), key=f"ot_{oid}_{unique_key}")
            ol = oc2.text_input(f"LaTeX", value=opt.get("latex", ""), key=f"ol_{oid}_{unique_key}")

            opt_has_img = st.checkbox(f"Option {oid.upper()} has image",
                                      value=bool(opt.get("has_image")),
                                      key=f"ohi_{oid}_{unique_key}")
            opt_img_file  = None
            opt_img_saved = None
            if opt_has_img:
                oi_c1, oi_c2 = st.columns([3, 2])
                opt_img_file = oi_c1.file_uploader(f"Upload image for option {oid.upper()}",
                                                    type=IMG_EXTS,
                                                    key=f"oimg_{oid}_{unique_key}")
                existing_oi  = (opt.get("image") or {}).get("url", "") if opt.get("has_image") else ""
                opt_alt = oi_c2.text_input("Alt text", value=(opt.get("image") or {}).get("alt_text", ""),
                                            key=f"oalt_{oid}_{unique_key}")
                if existing_oi:
                    abs_oi = chapter_dir / existing_oi
                    if abs_oi.exists():
                        oi_c1.image(str(abs_oi), width=180, caption="Current image")
            else:
                opt_alt = ""

            # Build updated option
            new_opt = {
                "id": oid, "text": ot, "latex": ol,
                "has_image": opt_has_img,
                "image": None
            }
            if opt_has_img:
                existing_oi = (opt.get("image") or {}).get("url", "") if opt.get("has_image") else ""
                new_opt["image"] = {
                    "url":      existing_oi,   # might be updated on save
                    "alt_text": opt_alt
                }
            # Store file for post-submit save
            new_opt["_img_file"] = opt_img_file
            new_opts.append(new_opt)

        st.markdown("---")

        # ── Explanation ───────────────────────────────────────
        st.markdown("**Explanation / Solution**")
        expl  = st.text_area("Explanation (plain)", value=q.get("explanation", ""),
                              height=80, key=f"expl_{unique_key}")
        expll = st.text_area("Explanation LaTeX", value=q.get("explanation_latex", ""),
                              height=80, key=f"expll_{unique_key}")

        # ── Solution image ────────────────────────────────────
        sol_has_img = st.checkbox("Explanation has image",
                                  value=bool(q.get("explanation_image")),
                                  key=f"shi_{unique_key}")
        sol_img_file = None
        sol_alt = ""
        existing_sol_img = (q.get("explanation_image") or {}).get("url", "") if q.get("explanation_image") else ""
        if sol_has_img:
            si_c1, si_c2 = st.columns([3, 2])
            sol_img_file = si_c1.file_uploader("Upload solution image",
                                                type=IMG_EXTS, key=f"simg_{unique_key}")
            sol_alt = si_c2.text_input("Alt text",
                                        value=(q.get("explanation_image") or {}).get("alt_text", ""),
                                        key=f"salt_{unique_key}")
            if existing_sol_img:
                abs_si = chapter_dir / existing_sol_img
                if abs_si.exists():
                    si_c1.image(str(abs_si), width=220, caption="Current solution image")

        st.markdown('</div>', unsafe_allow_html=True)

        # ── Submit ────────────────────────────────────────────
        btn_c1, btn_c2 = st.columns([1, 5])
        submitted = btn_c1.form_submit_button("💾 Save", type="primary", use_container_width=True)
        btn_c2.form_submit_button("Cancel", use_container_width=False)

        if submitted:
            # Upload images
            q_media = q.get("media")
            if q_has_img:
                if q_img_file:
                    saved_url = save_uploaded_image(q_img_file, chapter_dir)
                    q_media = {"type": "image", "url": saved_url, "alt_text": q_alt_text}
                elif existing_q_img:
                    q_media = {"type": "image", "url": existing_q_img, "alt_text": q_alt_text}
                else:
                    q_media = {"type": "image", "url": "", "alt_text": q_alt_text}
            else:
                q_media = None

            # Option images
            clean_opts = []
            for no in new_opts:
                file_obj = no.pop("_img_file", None)
                if no.get("has_image"):
                    existing_url = (no.get("image") or {}).get("url", "")
                    alt_t = (no.get("image") or {}).get("alt_text", "")
                    if file_obj:
                        saved_url = save_uploaded_image(file_obj, chapter_dir)
                        no["image"] = {"url": saved_url, "alt_text": alt_t}
                    elif existing_url:
                        no["image"] = {"url": existing_url, "alt_text": alt_t}
                    else:
                        no["image"] = {"url": "", "alt_text": alt_t}
                else:
                    no["image"] = None
                clean_opts.append(no)

            # Solution image
            sol_img_data = None
            if sol_has_img:
                if sol_img_file:
                    saved_url = save_uploaded_image(sol_img_file, chapter_dir)
                    sol_img_data = {"url": saved_url, "alt_text": sol_alt}
                elif existing_sol_img:
                    sol_img_data = {"url": existing_sol_img, "alt_text": sol_alt}
                else:
                    sol_img_data = {"url": "", "alt_text": sol_alt}

            # Build updated question
            updated_q = {
                **q,
                "type":              qtype,
                "difficulty":        diff,
                "answer":            ans,
                "source":            src,
                "question_text":     qt,
                "question_latex":    ql,
                "has_image":         q_has_img,
                "media":             q_media,
                "options":           clean_opts,
                "explanation":       expl,
                "explanation_latex": expll,
                "explanation_image": sol_img_data,
            }

            if save_question_to_file(json_path, updated_q):
                st.session_state[f"edit_{unique_key}"] = False
                st.session_state["last_saved"] = q_id
                st.rerun()
            else:
                st.error("Failed to save. Check file path.")


# ══════════════════════════════════════════════════════════════
#  QUESTION VIEW CARD
# ══════════════════════════════════════════════════════════════

def render_question_view(q: dict, idx: int, show_answer: bool, chapter_dir: Path):
    qtype  = q.get("type", "standard")
    qtext  = q.get("question_text", q.get("question_latex", ""))
    opts   = q.get("options", [])
    answer = q.get("answer", "")
    expl   = q.get("explanation", "")
    source = q.get("source", "")
    diff   = q.get("difficulty", "")
    diff_col = {"Easy": "#4ade80", "Medium": "#fbbf24", "Hard": "#f87171"}.get(diff, "#94a3b8")

    badge = f'<span class="q-type-badge" style="background:{type_color(qtype)}22;color:{type_color(qtype)}">{qtype.replace("_"," ")}</span>'
    dpill = f'<span class="pill" style="background:{diff_col}22;color:{diff_col}">{diff}</span>' if diff else ""
    src_h = f'<span class="q-source">📅 {html_escape(source)}</span>' if source else ""

    st.markdown(f"""
    <div class="q-card">
      <div style="display:flex;align-items:center;gap:8px;margin-bottom:5px">
        <span style="color:#475569;font-size:0.8rem;font-weight:600">Q{idx}</span>
        {badge}{dpill}
      </div>
      <div style="font-size:1rem;color:#f1f5f9;line-height:1.6">{html_escape(qtext)}</div>
      {src_h}
    </div>""", unsafe_allow_html=True)

    # Question image
    if q.get("has_image") and q.get("media"):
        url = q["media"].get("url", "")
        alt = q["media"].get("alt_text", "Image")
        abs_p = chapter_dir / url if url else None
        if abs_p and abs_p.exists():
            st.image(str(abs_p), caption=alt, width=400)
        else:
            st.caption(f"🖼 `{url}` — *{alt}*")

    # Options
    for opt in opts:
        oid   = opt.get("id", "")
        otext = opt.get("text", "")
        is_ok = show_answer and oid == answer
        cls   = "option-correct" if is_ok else ""
        icon  = "✅ " if is_ok else ""
        st.markdown(
            f'<div class="option-row"><span class="option-letter">{oid.upper()}.</span>'
            f'<span class="{cls}">{icon}{html_escape(otext)}</span></div>',
            unsafe_allow_html=True
        )
        if opt.get("has_image") and opt.get("image"):
            ou = opt["image"].get("url","")
            abs_ou = chapter_dir / ou if ou else None
            if abs_ou and abs_ou.exists():
                st.image(str(abs_ou), width=280, caption=opt["image"].get("alt_text",""))
            elif ou:
                st.caption(f"🖼 option image: `{ou}`")

    # Explanation block
    if show_answer:
        if expl:
            sol_img = q.get("explanation_image")
            sol_md  = f'<div class="explanation-box">💡 {html_escape(expl)}</div>'
            st.markdown(sol_md, unsafe_allow_html=True)
        if q.get("explanation_image"):
            su = q["explanation_image"].get("url","")
            abs_su = chapter_dir / su if su else None
            if abs_su and abs_su.exists():
                st.image(str(abs_su), width=400, caption=q["explanation_image"].get("alt_text","Solution"))
            elif su:
                st.caption(f"🖼 solution image: `{su}`")

    st.markdown("<div style='height:2px'></div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
#  QUESTION LIST (with edit / delete per question)
# ══════════════════════════════════════════════════════════════

def show_questions_tab(qs: list, json_path: str, chapter_dir: Path,
                       page_key: str, show_answer: bool,
                       qtype_filter: list, diff_filter: list, search_term: str):

    # Filters
    if qtype_filter:
        qs = [q for q in qs if q.get("type") in qtype_filter]
    if diff_filter:
        qs = [q for q in qs if q.get("difficulty") in diff_filter]
    if search_term:
        qs = [q for q in qs if search_term.lower() in q.get("question_text","").lower()]

    if not qs:
        st.info("No questions match the current filters.")
        return

    from collections import Counter
    tc = Counter(q.get("type","standard") for q in qs)
    pills = " ".join(
        f'<span class="pill" style="background:{type_color(t)}22;color:{type_color(t)}">'
        f'{t.replace("_"," ")} ({n})</span>' for t, n in tc.items()
    )
    st.markdown(f"**{len(qs)} questions** &nbsp;{pills}", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

    # Pagination
    per_page = 10
    pages    = max(1, (len(qs) + per_page - 1) // per_page)
    pk       = f"page_{page_key}"
    if pk not in st.session_state:
        st.session_state[pk] = 0
    st.session_state[pk] = min(st.session_state[pk], pages - 1)

    pg_c1, pg_c2, pg_c3 = st.columns([1, 3, 1])
    if pg_c1.button("◀ Prev", key=f"prev_{page_key}", disabled=st.session_state[pk] == 0):
        st.session_state[pk] -= 1; st.rerun()
    pg_c2.markdown(
        f"<div style='text-align:center;color:#64748b;padding:6px'>"
        f"Page {st.session_state[pk]+1} / {pages}</div>", unsafe_allow_html=True)
    if pg_c3.button("Next ▶", key=f"next_{page_key}", disabled=st.session_state[pk] >= pages-1):
        st.session_state[pk] += 1; st.rerun()

    start   = st.session_state[pk] * per_page
    page_qs = qs[start:start + per_page]

    # ── Show each question ────────────────────────────────────
    for i, q in enumerate(page_qs, start=start+1):
        q_id      = q["id"]
        edit_key  = f"edit_{page_key}_{q_id}"
        delc_key  = f"delc_{page_key}_{q_id}"
        is_editing = st.session_state.get(edit_key, False)
        is_delconf = st.session_state.get(delc_key, False)

        # Flash saved badge
        if st.session_state.get("last_saved") == q_id:
            st.success(f"✅ Q{i} saved successfully")
            del st.session_state["last_saved"]

        label = f"Q{i}. {q.get('question_text','')[:90]}…"
        with st.expander(label, expanded=is_editing):

            # ── Action row ────────────────────────────────────
            ac1, ac2, ac3, _ = st.columns([1, 1, 1, 5])

            # Edit toggle
            if ac1.button("✏️ Edit" if not is_editing else "✖ Close",
                          key=f"ebtn_{page_key}_{q_id}",
                          type="secondary" if not is_editing else "primary",
                          use_container_width=True):
                st.session_state[edit_key] = not is_editing
                st.session_state.pop(delc_key, None)
                st.rerun()

            # Delete
            if not is_editing:
                if not is_delconf:
                    if ac2.button("🗑️ Del", key=f"delbtn_{page_key}_{q_id}",
                                  use_container_width=True):
                        st.session_state[delc_key] = True
                        st.rerun()
                else:
                    if ac2.button("✅ Confirm", key=f"delok_{page_key}_{q_id}",
                                  type="primary", use_container_width=True):
                        delete_question_from_file(json_path, q_id)
                        st.session_state.pop(delc_key, None)
                        st.rerun()
                    if ac3.button("Cancel", key=f"delno_{page_key}_{q_id}",
                                  use_container_width=True):
                        st.session_state.pop(delc_key, None)
                        st.rerun()

            st.markdown("")  # spacer

            # ── Show editor OR read-only view ──────────────────
            if is_editing:
                render_editor(q, json_path, chapter_dir, f"{page_key}_{q_id}")
            else:
                render_question_view(q, i, show_answer, chapter_dir)


# ══════════════════════════════════════════════════════════════
#  SIDEBAR NAV
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 🧬 NEET QB")
    st.markdown("---")
    page = st.radio(
        "Navigate",
        ["🏠 Home", "🔧 Run Pipeline", "📖 Quiz Viewer"],
        label_visibility="collapsed"
    )
    st.markdown("---")
    total_ch, done_ch, total_qs = get_done_stats()
    st.metric("Chapters Done",   f"{done_ch}/{total_ch}")
    st.metric("Questions Ready", f"{total_qs:,}")


# ══════════════════════════════════════════════════════════════
# 🏠  HOME
# ══════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.markdown("""
    <div class="main-header">
      <h1>🧬 NEET Question Bank</h1>
      <p>Extract · Structure · Review · Edit — NEET MCQs powered by Gemini AI</p>
    </div>""", unsafe_allow_html=True)

    files = get_all_md_files()
    bio   = sum(1 for f in files if f["subject"]=="Biology"   and f["done"])
    chem  = sum(1 for f in files if f["subject"]=="Chemistry" and f["done"])
    phys  = sum(1 for f in files if f["subject"]=="Physics"   and f["done"])

    c1, c2, c3, c4 = st.columns(4)
    c1.markdown(f'<div class="stat-card"><div class="stat-num">{total_qs:,}</div><div class="stat-lbl">Total Questions</div></div>', unsafe_allow_html=True)
    c2.markdown(f'<div class="stat-card"><div class="stat-num" style="color:#4ade80">{bio}</div><div class="stat-lbl">Biology Chapters</div></div>', unsafe_allow_html=True)
    c3.markdown(f'<div class="stat-card"><div class="stat-num" style="color:#f59e0b">{chem}</div><div class="stat-lbl">Chemistry Chapters</div></div>', unsafe_allow_html=True)
    c4.markdown(f'<div class="stat-card"><div class="stat-num" style="color:#a78bfa">{phys}</div><div class="stat-lbl">Physics Chapters</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.subheader("📋 Chapter Status")
    subj_filter = st.selectbox("Filter", ["All", "Biology", "Chemistry", "Physics"])
    filtered = [f for f in files if subj_filter=="All" or f["subject"]==subj_filter]

    hc = st.columns([1, 2, 4, 2])
    for col, h in zip(hc, ["**Ch.**","**Subject**","**Chapter**","**Status**"]):
        col.markdown(h)
    st.markdown("<hr style='border-color:#1e293b;margin:4px 0'>", unsafe_allow_html=True)

    for f in filtered:
        c1, c2, c3, c4 = st.columns([1, 2, 4, 2])
        c1.markdown(f"`{f['ch_num']}`")
        sc = {"Biology":"green","Chemistry":"orange","Physics":"violet"}[f["subject"]]
        c2.markdown(f":{sc}[{f['subject']}]")
        c3.markdown(f["ch_name"])
        if f["done"]:
            d = load_json(f["json"])
            n = d["metadata"]["total_questions"] if d else "?"
            c4.markdown(f'<span class="pill pill-green">✓ {n} Qs</span>', unsafe_allow_html=True)
        else:
            c4.markdown('<span class="pill pill-yellow">⏳ Pending</span>', unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# 🔧  RUN PIPELINE
# ══════════════════════════════════════════════════════════════
elif page == "🔧 Run Pipeline":
    st.markdown("""
    <div class="main-header">
      <h1>🔧 Run Pipeline</h1>
      <p>Select a chapter markdown file and extract questions using Gemini AI</p>
    </div>""", unsafe_allow_html=True)

    files     = get_all_md_files()
    subj      = st.selectbox("Subject", ["Biology", "Chemistry", "Physics"])
    subj_files = [f for f in files if f["subject"] == subj]
    options   = {f["label"]: f for f in subj_files}
    chosen_label = st.selectbox("Chapter", list(options.keys()))
    chosen    = options[chosen_label]

    col_info, col_btn = st.columns([3, 1])
    with col_info:
        st.markdown(f"""
        **File:** `{chosen['path']}`  
        **Status:** {"✅ Already processed" if chosen['done'] else "⏳ Not yet processed"}
        """)
    run_clicked = col_btn.button("▶ Run Pipeline", type="primary", use_container_width=True)

    if chosen["done"] and not run_clicked:
        d = load_json(chosen["json"])
        if d:
            m = d["metadata"]
            st.success(f"✅ `{Path(chosen['json']).name}` — **{m['total_questions']} questions** extracted on {m.get('extracted_at','')[:10]}")

    if run_clicked:
        st.markdown("---")
        log_placeholder  = st.empty()
        prog_placeholder = st.empty()
        log_lines, q_count, chunk_done, chunk_total = [], 0, 0, 0
        log_placeholder.markdown('<div class="log-box">Starting pipeline…\n</div>', unsafe_allow_html=True)

        pipe_env = os.environ.copy()
        pipe_env["PYTHONIOENCODING"] = "utf-8"

        cmd = [sys.executable, str(PIPELINE), chosen["path"]]
        proc = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                 text=True, encoding="utf-8", errors="replace",
                                 env=pipe_env, cwd=str(ROOT))

        for line in proc.stdout:
            line = line.rstrip()
            log_lines.append(line)
            m = re.search(r'Split into (\d+) chunks', line)
            if m: chunk_total = int(m.group(1))
            m = re.search(r'Chunk (\d+)/(\d+)', line)
            if m: chunk_done = int(m.group(1)); chunk_total = max(chunk_total, int(m.group(2)))
            m = re.search(r'DONE — (\d+) total', line)
            if m: q_count = int(m.group(1))

            display = html_escape("\n".join(log_lines[-60:]))
            log_placeholder.markdown(f'<div class="log-box">{display}</div>', unsafe_allow_html=True)
            if chunk_total > 0:
                prog_placeholder.progress(
                    min(chunk_done / chunk_total, 1.0),
                    text=f"Chunk {chunk_done}/{chunk_total}  |  {q_count} questions so far"
                )

        proc.wait()
        get_all_md_files.clear()
        load_json.clear()

        md_path   = Path(chosen["path"])
        json_path = str(md_path.parent / f"{md_path.stem}_questions.json")
        final     = read_json_file(json_path)

        if final:
            n = final["metadata"]["total_questions"]
            prog_placeholder.progress(1.0, text=f"✅ Done — {n} questions extracted")
            st.success(f"✅ **{n} questions** saved to `{md_path.stem}_questions.json`")
            st.balloons()
        elif proc.returncode not in (0, 1):
            st.error(f"Pipeline crashed (exit code {proc.returncode}). See log above.")
        else:
            st.warning("Pipeline finished but output JSON was not found. Check the log for errors.")


# ══════════════════════════════════════════════════════════════
# 📖  QUIZ VIEWER  (with Edit / Delete / Image upload)
# ══════════════════════════════════════════════════════════════
elif page == "📖 Quiz Viewer":
    st.markdown("""
    <div class="main-header">
      <h1>📖 Quiz Viewer</h1>
      <p>Browse, edit and manage extracted NEET questions by chapter</p>
    </div>""", unsafe_allow_html=True)

    files      = get_all_md_files()
    done_files = [f for f in files if f["done"]]

    # Also pick up JSON files that exist even without a corresponding pipeline run
    # (manually created section JSONs like the Physics one)
    extra_section_dirs = []
    for d in [BIOLOGY_DIR, CHEMISTRY_DIR, PHYSICS_DIR]:
        for sec_json in glob.glob(str(d / "**" / "sections" / "*.json"), recursive=True):
            chapter_folder = Path(sec_json).parent.parent
            subj = "Biology" if "Biology" in str(d) else ("Chemistry" if "Chemistry" in str(d) else "Physics")
            folder = chapter_folder.name
            m = re.match(r'^(\d+)_(.*)', folder)
            ch_num  = m.group(1) if m else "?"
            ch_name = m.group(2).replace("_"," ") if m else folder
            label   = f"[Sec] Ch.{ch_num} — {ch_name}"
            # add if not already in done_files
            if not any(f["ch_name"].replace(" ","_") in folder for f in done_files):
                entry = {
                    "path": str(chapter_folder / f"{chapter_folder.name}.md"),
                    "subject": subj, "ch_num": ch_num, "ch_name": ch_name,
                    "label": label, "done": True, "json": None,
                    "_section_only": True
                }
                if entry not in done_files:
                    done_files.append(entry)

    if not done_files:
        st.info("No chapters processed yet. Go to **🔧 Run Pipeline** to extract questions.")
        st.stop()

    # ── Sidebar filters ───────────────────────────────────────
    with st.sidebar:
        st.markdown("### 🔧 Filters")
        show_answer  = st.toggle("Show Answers & Explanations", value=False)
        qtype_filter = st.multiselect("Question Type", QTYPES, default=[])
        diff_filter  = st.multiselect("Difficulty", DIFFS, default=[])
        search_term  = st.text_input("🔍 Search", "")

    # ── Chapter selector ──────────────────────────────────────
    col_s, col_c = st.columns([1, 3])
    with col_s:
        subj = st.selectbox("Subject", ["All"] + sorted({f["subject"] for f in done_files}))
    with col_c:
        subj_done = [f for f in done_files if subj=="All" or f["subject"]==subj]
        label_map = {f["label"]: f for f in subj_done}
        chosen_label = st.selectbox("Chapter", list(label_map.keys()))

    chosen      = label_map[chosen_label]
    chapter_dir = Path(chosen["path"]).parent

    # ── Load data ─────────────────────────────────────────────
    combined_json = chosen.get("json")
    data          = load_json(combined_json) if combined_json else None
    questions     = (data.get("questions", []) if data else [])
    meta          = (data.get("metadata", {}) if data else {})

    # Section JSON files
    sec_dir   = chapter_dir / "sections"
    sec_files = sorted(sec_dir.glob("*.json")) if sec_dir.exists() else []

    # ── Meta banner ───────────────────────────────────────────
    if data:
        m_c1, m_c2, m_c3, m_c4 = st.columns(4)
        m_c1.metric("Total Questions", meta.get("total_questions", len(questions)))
        m_c2.metric("Subject",         meta.get("subject",""))
        m_c3.metric("Source",          meta.get("source_book",""))
        m_c4.metric("Schema",          meta.get("schema_version",""))
    else:
        st.info("No combined JSON file found. Showing section files below.")

    st.markdown("---")

    # ── Tabs ──────────────────────────────────────────────────
    tab_labels = []
    if data and questions:
        tab_labels = ["📦 All Questions"]
    tab_labels += [f.stem.split("__")[-1].replace("_"," ").title() for f in sec_files]

    if not tab_labels:
        st.warning("No question data found for this chapter.")
        st.stop()

    tabs = st.tabs(tab_labels)
    tab_idx = 0

    # All Questions tab
    if data and questions:
        with tabs[tab_idx]:
            show_questions_tab(
                qs=questions,
                json_path=combined_json,
                chapter_dir=chapter_dir,
                page_key="all",
                show_answer=show_answer,
                qtype_filter=qtype_filter,
                diff_filter=diff_filter,
                search_term=search_term,
            )
        tab_idx += 1

    # Section tabs
    for sec_f, tab in zip(sec_files, tabs[tab_idx:]):
        with tab:
            sec_data = read_json_file(str(sec_f))
            if sec_data:
                sec_qs  = sec_data.get("questions", [])
                sec_m   = sec_data.get("metadata", {})
                sm_c1, sm_c2 = st.columns([3,1])
                sm_c1.caption(f"Section: **{sec_m.get('section', sec_f.stem)}** — {sec_m.get('total_questions',len(sec_qs))} questions  |  `{sec_f.name}`")
                show_questions_tab(
                    qs=sec_qs,
                    json_path=str(sec_f),
                    chapter_dir=chapter_dir,
                    page_key=sec_f.stem,
                    show_answer=show_answer,
                    qtype_filter=qtype_filter,
                    diff_filter=diff_filter,
                    search_term=search_term,
                )
            else:
                st.error(f"Could not load `{sec_f.name}`")
