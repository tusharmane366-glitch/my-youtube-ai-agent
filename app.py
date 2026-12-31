import json
from datetime import datetime, date
from pathlib import Path
import streamlit as st

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)
DB_FILE = DATA_DIR / "content_queue.json"

def load_queue():
    if DB_FILE.exists():
        try:
            return json.loads(DB_FILE.read_text(encoding="utf-8"))
        except Exception:
            return []
    return []

def save_queue(items):
    DB_FILE.write_text(json.dumps(items, ensure_ascii=False, indent=2), encoding="utf-8")

def make_prompt(channel_name, niche, audience, format_type, topic, voice, constraints):
    return f"""
You are the content-planning assistant for a YouTube channel.

CHANNEL: {channel_name or 'Not specified'}
NICHE: {niche}
TARGET AUDIENCE: {audience or 'Not specified'}
FORMAT: {format_type}
VIDEO IDEA: {topic}
CREATOR VOICE: {voice or 'Clear, natural, helpful and conversational'}
CONSTRAINTS: {constraints or 'Do not invent statistics, sources, personal experience or results.'}

Create a complete YouTube content package with these sections:

1. THREE distinct video angles. Recommend one and explain why.
2. FIVE opening hooks (first 15 seconds). Make them specific and honest.
3. A complete spoken script with [ON SCREEN: ...] visual notes for each beat.
4. A concise title + thumbnail-text pairing. Do not repeat the same wording.
5. A YouTube description with the most important promise in the first two lines.
6. Up to 10 relevant tags only if useful.
7. A pinned-comment suggestion.
8. Three possible Shorts ideas derived from this topic.
9. A fact-check list: identify every claim that needs verification and never fabricate sources.
10. A production checklist.

Do not claim that a video has been filmed, edited, rendered, uploaded or published.
Return useful, ready-to-review material. Mark uncertain claims clearly.
""".strip()

st.set_page_config(page_title="My YouTube Agent", page_icon="▶️", layout="centered")
st.title("▶️ My YouTube Agent")
st.caption("Approval-first content workflow • phone-friendly starter • no paid API required")

st.info(
    "This starter creates a content brief and review queue. It does not silently publish. "
    "Use ChatGPT or another AI assistant to run the generated prompt, then paste the reviewed "
    "content below. You remain in control of every upload."
)

with st.expander("Set up your channel profile", expanded=True):
    channel_name = st.text_input("Channel name (optional)")
    niche = st.text_input("Channel topic / niche", placeholder="Example: mobile technology, education, gaming")
    audience = st.text_input("Who watches your videos?", placeholder="Example: beginners in India")
    voice = st.text_area("Your speaking style", placeholder="Example: simple English, friendly, practical, no hype")
    constraints = st.text_area("Things the agent must avoid", placeholder="Example: fake claims, copied scripts, misleading thumbnails")

st.subheader("Create today's content brief")
format_type = st.selectbox("Video format", ["YouTube Short", "Long-form video", "Community post"])
topic = st.text_area("Today's video idea", placeholder="Example: 5 free AI tools students can use on Android")
if st.button("Create AI prompt", type="primary", use_container_width=True):
    if not niche.strip() or not topic.strip():
        st.error("Please enter your channel niche and today's video idea.")
    else:
        prompt = make_prompt(channel_name, niche, audience, format_type, topic, voice, constraints)
        st.session_state["current_prompt"] = prompt
        st.session_state["current_topic"] = topic
        st.session_state["current_format"] = format_type

if "current_prompt" in st.session_state:
    st.success("Your content-generation prompt is ready.")
    st.text_area("Copy this prompt into ChatGPT or another AI assistant", st.session_state["current_prompt"], height=330)
    st.caption("Tip: long-press the prompt to select and copy it on Android.")

st.divider()
st.subheader("Add the generated content to your review queue")
draft_title = st.text_input("Proposed video title")
draft_script = st.text_area("Paste the generated script / post here", height=220)
draft_description = st.text_area("Paste the YouTube description here", height=120)
draft_date = st.date_input("Planned publishing date", value=date.today())

if st.button("Save as draft", use_container_width=True):
    if not draft_title.strip() or not draft_script.strip():
        st.error("Add at least a title and script before saving.")
    else:
        items = load_queue()
        items.append({
            "id": datetime.now().strftime("%Y%m%d%H%M%S%f"),
            "created_at": datetime.now().isoformat(timespec="seconds"),
            "planned_date": draft_date.isoformat(),
            "format": st.session_state.get("current_format", format_type),
            "topic": st.session_state.get("current_topic", topic),
            "title": draft_title.strip(),
            "script": draft_script.strip(),
            "description": draft_description.strip(),
            "status": "DRAFT",
            "approval_note": ""
        })
        save_queue(items)
        st.success("Saved. Nothing has been uploaded.")

st.divider()
st.subheader("Review and permission centre")
items = load_queue()
if not items:
    st.write("Your queue is empty. Create your first draft above.")
else:
    for item in reversed(items):
        with st.expander(f"{item['status']} · {item['planned_date']} · {item['title']}"):
            st.write(f"**Format:** {item.get('format', 'Not set')}")
            st.write(f"**Idea:** {item.get('topic', '')}")
            st.markdown("**Script / content**")
            st.write(item.get("script", ""))
            st.markdown("**Description**")
            st.write(item.get("description", ""))
            st.caption(f"Created: {item.get('created_at', '')}")
            if item["status"] == "DRAFT":
                st.warning("This is only a draft. Review facts, copyright, music, visuals and YouTube policy.")
                if st.button("I approve this content for manual upload", key=f"approve_{item['id']}"):
                    for row in items:
                        if row["id"] == item["id"]:
                            row["status"] = "APPROVED_FOR_MANUAL_UPLOAD"
                            row["approval_note"] = "User explicitly approved in the app."
                    save_queue(items)
                    st.rerun()
                if st.button("Reject this draft", key=f"reject_{item['id']}"):
                    for row in items:
                        if row["id"] == item["id"]:
                            row["status"] = "REJECTED"
                    save_queue(items)
                    st.rerun()
            elif item["status"] == "APPROVED_FOR_MANUAL_UPLOAD":
                st.success("Approved by you. Upload it manually in YouTube Studio.")
                st.link_button("Open YouTube Studio", "https://studio.youtube.com")
            else:
                st.caption("This item is not approved for upload.")

st.divider()
st.subheader("Export your queue")
st.download_button(
    "Download content queue (JSON)",
    data=json.dumps(items, ensure_ascii=False, indent=2),
    file_name="youtube_content_queue.json",
    mime="application/json",
    use_container_width=True
)
st.caption(
    "Safety boundary: this version does not connect to your Google account, does not upload videos, "
    "does not schedule posts, and does not reply to comments. Approval here means approval for you "
    "to upload manually; it is not YouTube publishing authorization."
)
