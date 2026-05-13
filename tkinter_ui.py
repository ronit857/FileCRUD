import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from pathlib import Path
import os

BG        = "#0f1117"
PANEL     = "#1e2130"
ACCENT    = "#00d4aa"
TEXT      = "#e0e0e0"
MUTED     = "#a0a8c0"
DANGER    = "#ff4b4b"
FONT_MONO = ("Courier New", 10)
FONT_BOLD = ("Courier New", 10, "bold")
FONT_HEAD = ("Courier New", 14, "bold")


def list_items():
    return sorted(Path("").rglob("*"))


class FileManagerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🗂️  File Manager — CRUD")
        self.geometry("960x640")
        self.configure(bg=BG)
        self.resizable(True, True)
        self._build_ui()
        self.refresh_explorer()

    def _build_ui(self):
        hdr = tk.Frame(self, bg=BG)
        hdr.pack(fill="x", padx=20, pady=(16, 0))
        tk.Label(hdr, text="🗂️  FILE MANAGER", font=("Courier New", 18, "bold"),
                 bg=BG, fg=ACCENT).pack(side="left")

        body = tk.Frame(self, bg=BG)
        body.pack(fill="both", expand=True, padx=20, pady=12)

        sidebar = tk.Frame(body, bg=PANEL, width=200)
        sidebar.pack(side="left", fill="y", padx=(0, 12))
        sidebar.pack_propagate(False)

        tk.Label(sidebar, text="OPERATIONS", font=FONT_BOLD,
                 bg=PANEL, fg=ACCENT, pady=10).pack(fill="x")

        self.op_var = tk.StringVar(value="Create File")
        ops = [
            ("📄  Create File",   "Create File"),
            ("👁️   Read File",     "Read File"),
            ("✏️   Update File",   "Update File"),
            ("🗑️   Delete File",   "Delete File"),
            ("🔤  Rename File",   "Rename File"),
            ("📁  Create Folder", "Create Folder"),
            ("🗑️   Delete Folder", "Delete Folder"),
        ]
        for label, value in ops:
            tk.Radiobutton(
                sidebar, text=label, variable=self.op_var, value=value,
                font=FONT_MONO, bg=PANEL, fg=TEXT,
                selectcolor=BG, activebackground=PANEL,
                activeforeground=ACCENT, indicatoron=False,
                relief="flat", pady=7, padx=10, anchor="w",
                command=self._on_op_change,
            ).pack(fill="x", pady=1, padx=4)

        right = tk.Frame(body, bg=BG)
        right.pack(side="left", fill="both", expand=True)

        exp_frame = tk.Frame(right, bg=PANEL)
        exp_frame.pack(fill="x", pady=(0, 10))
        tk.Label(exp_frame, text="📂  DIRECTORY EXPLORER", font=FONT_BOLD,
                 bg=PANEL, fg=ACCENT, pady=6, padx=10).pack(side="left")
        tk.Button(exp_frame, text="⟳ Refresh", font=FONT_MONO, bg=PANEL,
                  fg=ACCENT, relief="flat", bd=0, cursor="hand2",
                  command=self.refresh_explorer).pack(side="right", padx=10)

        self.explorer = tk.Listbox(
            right, font=FONT_MONO, bg=PANEL, fg=MUTED,
            selectbackground=ACCENT, selectforeground=BG,
            relief="flat", bd=0, highlightthickness=0, height=8,
        )
        self.explorer.pack(fill="x")

        tk.Frame(right, bg=ACCENT, height=1).pack(fill="x", pady=10)

        self.op_panel = tk.Frame(right, bg=BG)
        self.op_panel.pack(fill="both", expand=True)

        self._on_op_change()

    def refresh_explorer(self):
        self.explorer.delete(0, "end")
        items = list_items()
        if not items:
            self.explorer.insert("end", "  (empty directory)")
        for i, item in enumerate(items):
            icon = "📁" if item.is_dir() else "📄"
            self.explorer.insert("end", f"  {i:>3}  {icon}  {item}")

    def _clear_panel(self):
        for w in self.op_panel.winfo_children():
            w.destroy()

    def _label(self, parent, text):
        tk.Label(parent, text=text, font=FONT_MONO, bg=BG,
                 fg=MUTED, anchor="w").pack(fill="x", pady=(8, 2))

    def _entry(self, parent):
        e = tk.Entry(parent, font=FONT_MONO, bg=PANEL, fg=TEXT,
                     insertbackground=ACCENT, relief="flat", bd=4)
        e.pack(fill="x")
        return e

    def _textarea(self, parent, height=6):
        t = scrolledtext.ScrolledText(
            parent, font=FONT_MONO, bg=PANEL, fg=TEXT,
            insertbackground=ACCENT, relief="flat", bd=4, height=height,
        )
        t.pack(fill="both", expand=True, pady=(0, 8))
        return t

    def _btn(self, parent, text, cmd, color=ACCENT):
        tk.Button(
            parent, text=text, font=FONT_BOLD, bg=color, fg=BG,
            relief="flat", padx=14, pady=6, cursor="hand2", command=cmd,
        ).pack(pady=(10, 0), anchor="w")

    def _status(self, parent):
        lbl = tk.Label(parent, text="", font=FONT_MONO, bg=BG,
                       fg=ACCENT, anchor="w", wraplength=520)
        lbl.pack(fill="x", pady=(8, 0))
        return lbl

    def _set_status(self, lbl, msg, ok=True):
        lbl.config(text=msg, fg=ACCENT if ok else DANGER)

    def _on_op_change(self):
        self._clear_panel()
        op = self.op_var.get()
        panel = self.op_panel

        tk.Label(panel, text=f"  {op.upper()}", font=FONT_HEAD,
                 bg=BG, fg=TEXT, pady=6).pack(fill="x")

        if op == "Create File":
            self._label(panel, "File name:")
            e_name = self._entry(panel)
            self._label(panel, "Content:")
            e_cont = self._textarea(panel)
            st = self._status(panel)

            def create():
                name = e_name.get().strip()
                if not name:
                    self._set_status(st, "⚠ Enter a file name.", False); return
                p = Path(name)
                if p.exists():
                    self._set_status(st, f"⚠ '{name}' already exists.", False); return
                try:
                    p.write_text(e_cont.get("1.0", "end-1c"))
                    self._set_status(st, f"✅ '{name}' created.")
                    self.refresh_explorer()
                except Exception as ex:
                    self._set_status(st, str(ex), False)

            self._btn(panel, "Create File", create)

        elif op == "Read File":
            self._label(panel, "File name:")
            e_name = self._entry(panel)
            out = self._textarea(panel, height=8)
            out.config(state="disabled")
            st = self._status(panel)

            def read():
                name = e_name.get().strip()
                if not name:
                    self._set_status(st, "⚠ Enter a file name.", False); return
                p = Path(name)
                if not p.exists() or p.is_dir():
                    self._set_status(st, f"⚠ '{name}' not found.", False); return
                try:
                    text = p.read_text()
                    out.config(state="normal")
                    out.delete("1.0", "end")
                    out.insert("end", text)
                    out.config(state="disabled")
                    self._set_status(st, f"✅ Showing '{name}'.")
                except Exception as ex:
                    self._set_status(st, str(ex), False)

            self._btn(panel, "Read File", read)

        elif op == "Update File":
            self._label(panel, "File name:")
            e_name = self._entry(panel)
            mode_var = tk.StringVar(value="Overwrite")
            fr = tk.Frame(panel, bg=BG)
            fr.pack(fill="x", pady=4)
            for m in ("Overwrite", "Append"):
                tk.Radiobutton(fr, text=m, variable=mode_var, value=m,
                               font=FONT_MONO, bg=BG, fg=TEXT,
                               selectcolor=BG, activebackground=BG,
                               activeforeground=ACCENT).pack(side="left", padx=4)
            self._label(panel, "New content:")
            e_cont = self._textarea(panel)
            st = self._status(panel)

            def update():
                name = e_name.get().strip()
                if not name:
                    self._set_status(st, "⚠ Enter a file name.", False); return
                p = Path(name)
                if not p.exists():
                    self._set_status(st, f"⚠ '{name}' does not exist.", False); return
                try:
                    flag = "w" if mode_var.get() == "Overwrite" else "a"
                    with open(p, flag) as f:
                        f.write(e_cont.get("1.0", "end-1c"))
                    self._set_status(st, f"✅ '{name}' updated ({mode_var.get().lower()}).")
                except Exception as ex:
                    self._set_status(st, str(ex), False)

            self._btn(panel, "Update File", update)

        elif op == "Delete File":
            self._label(panel, "File name:")
            e_name = self._entry(panel)
            st = self._status(panel)

            def delete():
                name = e_name.get().strip()
                if not name:
                    self._set_status(st, "⚠ Enter a file name.", False); return
                p = Path(name)
                if not p.exists():
                    self._set_status(st, f"⚠ '{name}' does not exist.", False); return
                if messagebox.askyesno("Confirm Delete", f"Delete '{name}'?"):
                    try:
                        os.remove(p)
                        self._set_status(st, f"🗑️ '{name}' deleted.")
                        self.refresh_explorer()
                    except Exception as ex:
                        self._set_status(st, str(ex), False)

            self._btn(panel, "Delete File", delete, DANGER)

        elif op == "Rename File":
            self._label(panel, "Current name:")
            e_old = self._entry(panel)
            self._label(panel, "New name:")
            e_new = self._entry(panel)
            st = self._status(panel)

            def rename():
                old = e_old.get().strip(); new = e_new.get().strip()
                if not old or not new:
                    self._set_status(st, "⚠ Fill both fields.", False); return
                p = Path(old)
                if not p.exists():
                    self._set_status(st, f"⚠ '{old}' not found.", False); return
                try:
                    p.rename(new)
                    self._set_status(st, f"✅ Renamed to '{new}'.")
                    self.refresh_explorer()
                except Exception as ex:
                    self._set_status(st, str(ex), False)

            self._btn(panel, "Rename File", rename)

        elif op == "Create Folder":
            self._label(panel, "Folder name:")
            e_name = self._entry(panel)
            st = self._status(panel)

            def mkdir():
                name = e_name.get().strip()
                if not name:
                    self._set_status(st, "⚠ Enter a folder name.", False); return
                p = Path(name)
                if p.exists():
                    self._set_status(st, f"⚠ '{name}' already exists.", False); return
                try:
                    p.mkdir(parents=True)
                    self._set_status(st, f"📁 Folder '{name}' created.")
                    self.refresh_explorer()
                except Exception as ex:
                    self._set_status(st, str(ex), False)

            self._btn(panel, "Create Folder", mkdir)

        elif op == "Delete Folder":
            self._label(panel, "Folder name:")
            e_name = self._entry(panel)
            st = self._status(panel)

            def rmdir():
                name = e_name.get().strip()
                if not name:
                    self._set_status(st, "⚠ Enter a folder name.", False); return
                p = Path(name)
                if not p.exists():
                    self._set_status(st, f"⚠ '{name}' not found.", False); return
                if messagebox.askyesno("Confirm Delete", f"Delete folder '{name}'?"):
                    try:
                        p.rmdir()
                        self._set_status(st, f"🗑️ Folder '{name}' deleted.")
                        self.refresh_explorer()
                    except OSError:
                        self._set_status(st, "⚠ Folder not empty.", False)
                    except Exception as ex:
                        self._set_status(st, str(ex), False)

            self._btn(panel, "Delete Folder", rmdir, DANGER)


if __name__ == "__main__":
    app = FileManagerApp()
    app.mainloop()