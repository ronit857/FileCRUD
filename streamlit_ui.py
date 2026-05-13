import streamlit as st
from pathlib import Path
import os

st.set_page_config(page_title="File Manager", page_icon="🗂️", layout="wide")

st.markdown("""
    <style>
        .main { background-color: #0f1117; }
        h1 { color: #00d4aa; font-family: 'Courier New', monospace; }
        .stButton > button {
            width: 100%;
            background-color: #1e2130;
            color: #00d4aa;
            border: 1px solid #00d4aa;
            border-radius: 4px;
            font-family: 'Courier New', monospace;
            transition: all 0.2s ease;
        }
        .stButton > button:hover {
            background-color: #00d4aa;
            color: #0f1117;
        }
        .stTextInput > div > div > input,
        .stTextArea > div > div > textarea {
            background-color: #1e2130;
            color: #e0e0e0;
            border: 1px solid #00d4aa33;
            font-family: 'Courier New', monospace;
        }
        .file-card {
            background: #1e2130;
            border: 1px solid #2a2d3e;
            border-radius: 6px;
            padding: 8px 14px;
            margin: 4px 0;
            font-family: 'Courier New', monospace;
            font-size: 13px;
            color: #a0a8c0;
        }
        .file-card span { color: #00d4aa; margin-right: 10px; }
    </style>
""", unsafe_allow_html=True)


def list_items():
    return sorted(Path("").rglob("*"))


def render_explorer():
    items = list_items()
    if not items:
        st.info("No files or folders found in the current directory.")
        return
    st.markdown("### 📂 Current Directory")
    for i, item in enumerate(items):
        icon = "📁" if item.is_dir() else "📄"
        st.markdown(
            f'<div class="file-card"><span>{i}</span>{icon} {item}</div>',
            unsafe_allow_html=True,
        )


st.markdown("# 🗂️ FILE MANAGER")
st.markdown("---")

left, right = st.columns([1, 2])

with left:
    st.markdown("### Operations")
    operation = st.radio(
        "Choose an operation:",
        [
            "📄 Create File",
            "👁️ Read File",
            "✏️ Update File",
            "🗑️ Delete File",
            "🔤 Rename File",
            "📁 Create Folder",
            "🗑️ Delete Folder",
        ],
        label_visibility="collapsed",
    )

with right:
    render_explorer()
    st.markdown("---")

    if operation == "📄 Create File":
        st.markdown("### 📄 Create File")
        file_name = st.text_input("File name (e.g. notes.txt)")
        content = st.text_area("File content")
        if st.button("Create File"):
            if not file_name.strip():
                st.error("Please enter a file name.")
            else:
                p = Path(file_name.strip())
                if p.exists():
                    st.error(f"'{file_name}' already exists.")
                else:
                    try:
                        p.write_text(content)
                        st.success(f"✅ '{file_name}' created successfully!")
                    except Exception as e:
                        st.error(str(e))

    elif operation == "👁️ Read File":
        st.markdown("### 👁️ Read File")
        file_name = st.text_input("File name to read")
        if st.button("Read File"):
            if not file_name.strip():
                st.error("Please enter a file name.")
            else:
                p = Path(file_name.strip())
                if not p.exists():
                    st.error(f"'{file_name}' not found.")
                elif p.is_dir():
                    st.error("That is a folder, not a file.")
                else:
                    try:
                        text = p.read_text()
                        st.markdown("**Content:**")
                        st.code(text, language="text")
                    except Exception as e:
                        st.error(str(e))

    elif operation == "✏️ Update File":
        st.markdown("### ✏️ Update File")
        file_name = st.text_input("File name to update")
        mode = st.radio("Update mode", ["Overwrite", "Append"])
        new_content = st.text_area("New content")
        if st.button("Update File"):
            if not file_name.strip():
                st.error("Please enter a file name.")
            else:
                p = Path(file_name.strip())
                if not p.exists():
                    st.error(f"'{file_name}' does not exist.")
                else:
                    try:
                        flag = "w" if mode == "Overwrite" else "a"
                        with open(p, flag) as f:
                            f.write(new_content)
                        st.success(f"✅ '{file_name}' updated ({mode.lower()})!")
                    except Exception as e:
                        st.error(str(e))

    elif operation == "🗑️ Delete File":
        st.markdown("### 🗑️ Delete File")
        file_name = st.text_input("File name to delete")
        confirm = st.checkbox("I confirm I want to delete this file")
        if st.button("Delete File"):
            if not file_name.strip():
                st.error("Please enter a file name.")
            elif not confirm:
                st.warning("Please tick the confirmation checkbox first.")
            else:
                p = Path(file_name.strip())
                if not p.exists():
                    st.error(f"'{file_name}' does not exist.")
                else:
                    try:
                        os.remove(p)
                        st.success(f"🗑️ '{file_name}' deleted.")
                    except Exception as e:
                        st.error(str(e))

    elif operation == "🔤 Rename File":
        st.markdown("### 🔤 Rename File")
        old_name = st.text_input("Current file name")
        new_name = st.text_input("New file name")
        if st.button("Rename File"):
            if not old_name.strip() or not new_name.strip():
                st.error("Please fill in both fields.")
            else:
                p = Path(old_name.strip())
                if not p.exists():
                    st.error(f"'{old_name}' not found.")
                else:
                    try:
                        p.rename(new_name.strip())
                        st.success(f"✅ Renamed to '{new_name}'.")
                    except Exception as e:
                        st.error(str(e))

    elif operation == "📁 Create Folder":
        st.markdown("### 📁 Create Folder")
        folder_name = st.text_input("Folder name")
        if st.button("Create Folder"):
            if not folder_name.strip():
                st.error("Please enter a folder name.")
            else:
                p = Path(folder_name.strip())
                if p.exists():
                    st.error(f"'{folder_name}' already exists.")
                else:
                    try:
                        p.mkdir(parents=True)
                        st.success(f"📁 Folder '{folder_name}' created.")
                    except Exception as e:
                        st.error(str(e))

    elif operation == "🗑️ Delete Folder":
        st.markdown("### 🗑️ Delete Folder")
        folder_name = st.text_input("Folder name to delete")
        confirm = st.checkbox("I confirm I want to delete this folder")
        if st.button("Delete Folder"):
            if not folder_name.strip():
                st.error("Please enter a folder name.")
            elif not confirm:
                st.warning("Please tick the confirmation checkbox first.")
            else:
                p = Path(folder_name.strip())
                if not p.exists():
                    st.error(f"'{folder_name}' not found.")
                else:
                    try:
                        p.rmdir()
                        st.success(f"🗑️ Folder '{folder_name}' deleted.")
                    except OSError:
                        st.error("Folder is not empty. Remove contents first.")
                    except Exception as e:
                        st.error(str(e))