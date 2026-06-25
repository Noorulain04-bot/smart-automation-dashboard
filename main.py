import customtkinter as ctk
from tkinter import filedialog, messagebox
from datetime import datetime
import threading

from file_organizer import organize_files
from pdf_merger import merge_pdfs
from email_sender import send_email
from excel_report import generate_excel_report
from scheduler import start_scheduler_task


# ---------------- APP ----------------

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

app = ctk.CTk()
app.title("Smart Automation Dashboard")
app.state("zoomed")


# ---------------- MAIN ----------------

main = ctk.CTkFrame(app)
main.pack(fill="both", expand=True, padx=20, pady=20)


# ---------------- STATUS ----------------

status_label = ctk.CTkLabel(main, text="STATUS: READY", font=("Arial", 16, "bold"))
status_label.pack(pady=10)


def set_status(text, color="white"):
    status_label.configure(text=f"STATUS: {text}", text_color=color)


# ---------------- LOG BOX ----------------

log_box = ctk.CTkTextbox(main, width=900, height=200)
log_box.pack(pady=10)


def add_log(msg):
    now = datetime.now().strftime("%H:%M:%S")
    log_box.insert("end", f"[{now}] {msg}\n")
    log_box.see("end")


# ---------------- RUNNER ----------------

def run_task(task_func, success_msg):
    set_status("RUNNING...", "orange")

    def worker():
        try:
            result = task_func()
            add_log(result)
            set_status(success_msg, "lightgreen")
        except Exception as e:
            add_log(str(e))
            set_status("ERROR", "red")

    threading.Thread(target=worker).start()


# ---------------- ACTIONS ----------------

def run_organizer():
    folder = filedialog.askdirectory()
    if not folder:
        return

    run_task(lambda: organize_files(folder), "FILES DONE")


def run_pdf():
    pdfs = filedialog.askopenfilenames(filetypes=[("PDF", "*.pdf")])
    if not pdfs:
        return

    save = filedialog.asksaveasfilename(defaultextension=".pdf")
    if not save:
        return

    run_task(lambda: merge_pdfs(list(pdfs), save), "PDF DONE")


def run_email():
    win = ctk.CTkToplevel(app)
    win.title("Email")
    win.geometry("400x400")

    r = ctk.CTkEntry(win, width=300)
    r.pack(pady=10)

    s = ctk.CTkEntry(win, width=300)
    s.pack(pady=10)

    m = ctk.CTkTextbox(win, width=300, height=120)
    m.pack(pady=10)

    def send():
        run_task(
            lambda: send_email(r.get(), s.get(), m.get("1.0", "end")),
            "EMAIL SENT"
        )

    ctk.CTkButton(win, text="SEND", fg_color="#ec4899", command=send).pack(pady=15)


def run_report():
    file = filedialog.asksaveasfilename(defaultextension=".xlsx")
    if not file:
        return

    run_task(lambda: generate_excel_report(file), "REPORT DONE")


def run_scheduler():
    run_task(lambda: start_scheduler_task(), "SCHEDULE DONE")


# ---------------- TITLE ----------------

ctk.CTkLabel(
    main,
    text="🚀 SMART AUTOMATION DASHBOARD",
    font=("Arial", 30, "bold")
).pack(pady=10)


# ---------------- CARD SYSTEM (FIXED VISIBILITY) ----------------

def card(title, desc, color, cmd):
    f = ctk.CTkFrame(main, width=280, height=170, fg_color=color, corner_radius=20)
    f.pack_propagate(False)

    ctk.CTkLabel(f, text=title, font=("Arial", 20, "bold")).pack(pady=(25, 5))
    ctk.CTkLabel(f, text=desc).pack()

    btn = ctk.CTkButton(
        f,
        text="OPEN",
        width=120,
        height=35,
        fg_color="black",
        hover_color="gray25",
        command=cmd
    )
    btn.pack(pady=15)

    return f


# ---------------- ROWS (IMPORTANT FIX) ----------------

row1 = ctk.CTkFrame(main, fg_color="transparent")
row1.pack(pady=10)

card("📁 FILES", "Organize Files", "#22c55e", run_organizer).pack(in_=row1, side="left", padx=15)
card("📄 PDF", "Merge PDFs", "#3b82f6", run_pdf).pack(in_=row1, side="left", padx=15)


row2 = ctk.CTkFrame(main, fg_color="transparent")
row2.pack(pady=10)

card("📧 EMAIL", "Send Gmail", "#ec4899", run_email).pack(in_=row2, side="left", padx=15)
card("📊 REPORTS", "Excel File", "#f59e0b", run_report).pack(in_=row2, side="left", padx=15)


row3 = ctk.CTkFrame(main, fg_color="transparent")
row3.pack(pady=10)

card("⏰ SCHEDULER", "Auto Tasks", "#06b6d4", run_scheduler).pack(in_=row3)


# ---------------- RUN ----------------

app.mainloop()