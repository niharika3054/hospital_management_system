from tkinter import *
from tkinter import ttk, messagebox
import pymysql

# ---------------- DATABASE ----------------
def connect_db():
    return pymysql.connect(
        host="localhost",
        user="root",
        password="niru",   # change if needed
        database="hospital_db"
    )

# ---------------- MAIN WINDOW ----------------
root = Tk()
root.title("Niharika Hospital")
root.state("zoomed")

container = Frame(root)
container.pack(fill=BOTH, expand=True)

pages = {}

def show_page(name):
    pages[name].tkraise()

# =====================================================
# PAGE 1 : ANIMATED DASHBOARD
# =====================================================
dashboard = Frame(container, bg="#f9d6e5")
dashboard.place(relwidth=1, relheight=1)
pages["dashboard"] = dashboard

title_lbl = Label(
    dashboard, text="", font=("Segoe Script", 42, "bold"),
    bg="#f9d6e5", fg="#2b2b2b"
)
title_lbl.pack(pady=(100, 20))

quote_lbl = Label(
    dashboard, text="", font=("Segoe UI", 24, "italic"),
    bg="#f9d6e5", fg="#444"
)
quote_lbl.pack(pady=10)

info_lbl = Label(
    dashboard, text="", font=("Segoe UI", 16),
    bg="#f9d6e5", fg="#000"
)
info_lbl.pack(pady=30)

def animate(label, text, speed=70, i=0):
    if i <= len(text):
        label.config(text=text[:i])
        label.after(speed, animate, label, text, speed, i+1)

animate(title_lbl, "Welcome to Niharika’s Hospital")
dashboard.after(2000, lambda: animate(quote_lbl, "Your comfort, our duty"))
dashboard.after(4200, lambda: animate(
    info_lbl,
    "🏥 24×7 Emergency Care\n💉 Trusted Doctors\n🩺 Advanced Treatment\n❤️ Patient-Centric Service",
    40
))

Button(
    dashboard, text="Patient Details →",
    font=("Segoe UI", 15, "bold"),
    bg="#2b2b2b", fg="white",
    padx=20, pady=10,
    command=lambda: show_page("patients")
).pack(pady=60)

# =====================================================
# PAGE 2 : MODERN PATIENT MANAGEMENT
# =====================================================
patients = Frame(container, bg="#eef3f9")
patients.place(relwidth=1, relheight=1)
pages["patients"] = patients

# Header
header = Frame(patients, bg="#4a6cf7", height=80)
header.pack(fill=X)

Label(
    header, text="🏥 Niharika Hospital – Patient Management",
    font=("Segoe UI", 24, "bold"),
    bg="#4a6cf7", fg="white"
).pack(side=LEFT, padx=30)

Button(
    header, text="Exit",
    font=("Segoe UI", 12, "bold"),
    bg="#ff4d4d", fg="white",
    command=lambda: show_page("exit")
).pack(side=RIGHT, padx=30)

content = Frame(patients, bg="#eef3f9")
content.pack(fill=BOTH, expand=True, padx=30, pady=30)

# Left Card
left = Frame(content, bg="white", padx=25, pady=25, relief=RIDGE, bd=2)
left.pack(side=LEFT, fill=Y)

Label(left, text="Patient Details", font=("Segoe UI", 18, "bold"), bg="white").pack(pady=10)

labels = ["Patient ID", "Name", "Blood Group", "Disease", "Health Points", "Medication", "Address"]
entries = {}

for text in labels:
    Label(left, text=text, bg="white", font=("Segoe UI", 12)).pack(anchor=W, pady=3)
    e = Entry(left, width=28, font=("Segoe UI", 12))
    e.pack(pady=3)
    entries[text] = e

def clear():
    for e in entries.values():
        e.delete(0, END)

def fetch():
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM patients")
    rows = cur.fetchall()
    table.delete(*table.get_children())
    for r in rows:
        table.insert("", END, values=r)
    conn.close()

def admit():
    data = tuple(entries[l].get() for l in labels[1:])
    if "" in data:
        messagebox.showerror("Error", "All fields required")
        return
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO patients (name,blood_group,disease,health_points,medication,address) VALUES (%s,%s,%s,%s,%s,%s)",
        data
    )
    conn.commit()
    conn.close()
    fetch()
    clear()

def update():
    pid = entries["Patient ID"].get()
    conn = connect_db()
    cur = conn.cursor()
    cur.execute(
        "UPDATE patients SET name=%s,blood_group=%s,disease=%s,health_points=%s,medication=%s,address=%s WHERE id=%s",
        (
            entries["Name"].get(),
            entries["Blood Group"].get(),
            entries["Disease"].get(),
            entries["Health Points"].get(),
            entries["Medication"].get(),
            entries["Address"].get(),
            pid
        )
    )
    conn.commit()
    conn.close()
    fetch()

def discharge():
    pid = entries["Patient ID"].get()
    conn = connect_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM patients WHERE id=%s", (pid,))
    conn.commit()
    conn.close()
    fetch()
    clear()

btn_frame = Frame(left, bg="white")
btn_frame.pack(pady=15)

Button(btn_frame, text="➕ Admit", bg="#28a745", fg="white", width=10, command=admit).grid(row=0, column=0, padx=5)
Button(btn_frame, text="✏️ Update", bg="#ffc107", fg="black", width=10, command=update).grid(row=0, column=1, padx=5)
Button(btn_frame, text="❌ Discharge", bg="#dc3545", fg="white", width=10, command=discharge).grid(row=0, column=2, padx=5)

# Right Card
right = Frame(content, bg="white", padx=15, pady=15, relief=RIDGE, bd=2)
right.pack(side=RIGHT, fill=BOTH, expand=True)

columns = ("ID", "Name", "Blood", "Disease", "Health", "Medication", "Address")
table = ttk.Treeview(right, columns=columns, show="headings")
for c in columns:
    table.heading(c, text=c)
    table.column(c, width=140)

table.pack(fill=BOTH, expand=True)
fetch()

# =====================================================
# PAGE 3 : EXIT PAGE
# =====================================================
exit_page = Frame(container, bg="#ffe6f0")
exit_page.place(relwidth=1, relheight=1)
pages["exit"] = exit_page

Label(exit_page, text="Visit Again!!! 💖", font=("Segoe UI", 40, "bold"),
      bg="#ffe6f0", fg="black").pack(pady=180)

Label(exit_page, text="Thank you for trusting Niharika’s Hospital.\nWe wish you good health and happiness 🌸",
      font=("Segoe UI", 18), bg="#ffe6f0", fg="black", justify=CENTER).pack(pady=20)

Button(exit_page, text="Close Application", font=("Segoe UI", 14, "bold"),
       bg="black", fg="white", command=root.destroy).pack(pady=40)

# START
show_page("dashboard")
root.mainloop()
