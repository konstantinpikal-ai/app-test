import streamlit as st

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(page_title="To-Do List", page_icon="✅", layout="centered")

# ── Minimal custom CSS ────────────────────────────────────────────────────────
st.markdown("""
<style>
    .stApp { max-width: 600px; margin: auto; }
    .task-done { text-decoration: line-through; color: #aaa; }
    .task-text { font-size: 1.05rem; }
</style>
""", unsafe_allow_html=True)

# ── State init ────────────────────────────────────────────────────────────────
if "tasks" not in st.session_state:
    st.session_state.tasks = []   # list of {"text": str, "done": bool}

# ── Header ────────────────────────────────────────────────────────────────────
st.title("✅ To-Do List")
st.divider()

# ── Add task ──────────────────────────────────────────────────────────────────
with st.form("add_task", clear_on_submit=True):
    col1, col2 = st.columns([5, 1])
    new_task = col1.text_input("New task", placeholder="What needs to be done?", label_visibility="collapsed")
    submitted = col2.form_submit_button("Add", use_container_width=True)

if submitted and new_task.strip():
    st.session_state.tasks.append({"text": new_task.strip(), "done": False})
    st.rerun()

# ── Task list ─────────────────────────────────────────────────────────────────
if not st.session_state.tasks:
    st.caption("No tasks yet — add one above!")
else:
    for i, task in enumerate(st.session_state.tasks):
        col1, col2 = st.columns([10, 1])

        # Checkbox toggles done state
        checked = col1.checkbox(
            task["text"],
            value=task["done"],
            key=f"task_{i}",
        )
        if checked != task["done"]:
            st.session_state.tasks[i]["done"] = checked
            st.rerun()

        # Delete button
        if col2.button("🗑", key=f"del_{i}", help="Delete task"):
            st.session_state.tasks.pop(i)
            st.rerun()

# ── Footer stats ──────────────────────────────────────────────────────────────
if st.session_state.tasks:
    st.divider()
    total = len(st.session_state.tasks)
    done  = sum(t["done"] for t in st.session_state.tasks)
    st.caption(f"{done} / {total} tasks completed")

    if done > 0:
        if st.button("Clear completed", type="secondary"):
            st.session_state.tasks = [t for t in st.session_state.tasks if not t["done"]]
            st.rerun()
