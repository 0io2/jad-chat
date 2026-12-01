# -*- coding: utf-8 -*-
import tkinter as tk
from tkinter import scrolledtext
from datetime import datetime
import threading
import g4f

# --- منطق الذكاء الاصطناعي ---
MODELS = ["gpt-4o-mini", "gpt-4", "gpt-3.5-turbo"]


def ask_free_ai(prompt):
    for model in MODELS:
        try:
            response = g4f.ChatCompletion.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
            )
            if response:
                return str(response)
        except Exception as e:
            print(f"[{model}] خطأ:", e)
    return "الخوادم مشغولة حالياً، يرجى المحاولة لاحقاً."


def get_reply(msg):
    msg_lower = msg.lower()

    dev_keywords = ["من برمجك", "مين مبرمجك", "من المبرمج", "من سواك",
                    "مين سواك", "صانعك", "المطور", "برمجك"]
    if any(k in msg_lower for k in dev_keywords):
        return "👩‍💻 برمجتني المبدعات: جنى، أسيل، ودانة."

    teacher_keywords = ["من افضل معلم", "من أفضل معلم", "مين افضل معلم",
                        "افضل معلمه", "أفضل معلمة", "افضل معلمة"]
    if any(k in msg_lower for k in teacher_keywords):
        return "🌟 أفضل معلمة هي مس عزيزة بلا منازع!"

    if "تاريخ اليوم" in msg_lower or "date today" in msg_lower:
        return f"📅 تاريخ اليوم هو: {datetime.now().strftime('%Y-%m-%d')}"

    if "من انت" in msg_lower or "من أنت" in msg_lower:
        return "🤖 أنا JAD Chat، مساعدك الذكي المطور بواسطة فريق المبدعات."

    return ask_free_ai(msg)


# --- وظائف الواجهة ---
def show_answer(answer):
    chat_display.config(state=tk.NORMAL)
    chat_display.delete("loading_start", tk.END)
    chat_display.insert(tk.END, "🤖 JAD Chat:\n" + answer + "\n" + "—" * 30 + "\n\n", "ai")
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)
    send_button.config(state=tk.NORMAL)


def process_message():
    question = entry.get()
    if not question.strip():
        return

    send_button.config(state=tk.DISABLED)
    chat_display.config(state=tk.NORMAL)
    chat_display.insert(tk.END, "👤 أنت:\n" + question + "\n\n", "user")
    entry.delete(0, tk.END)

    chat_display.mark_set("loading_start", "end-1c")
    chat_display.mark_gravity("loading_start", tk.LEFT)
    chat_display.insert(tk.END, "🤖 JAD Chat:\nجاري التفكير... ⏳\n\n", "ai_loading")
    chat_display.config(state=tk.DISABLED)
    chat_display.see(tk.END)

    def run_in_background():
        answer = get_reply(question)
        root.after(0, lambda: show_answer(answer))

    threading.Thread(target=run_in_background, daemon=True).start()


# --- النافذة الرئيسية ---
root = tk.Tk()
root.title("JAD Chat AI v2.0")
root.geometry("500x750")
root.configure(bg="#101820")

header = tk.Label(root, text="🤖 JAD Chat AI", font=("Segoe UI", 18, "bold"),
                  bg="#101820", fg="#F2AA4C")
header.pack(pady=10)

chat_display = scrolledtext.ScrolledText(
    root, wrap=tk.WORD, state=tk.DISABLED, font=("Segoe UI", 11),
    bg="#1A222D", fg="#FFFFFF", borderwidth=0, padx=10, pady=10
)
chat_display.pack(padx=15, pady=5, fill=tk.BOTH, expand=True)

chat_display.tag_configure("user", foreground="#F2AA4C", font=("Segoe UI", 11, "bold"))
chat_display.tag_configure("ai", foreground="#88D8B0", font=("Segoe UI", 11))
chat_display.tag_configure("ai_loading", foreground="#AAAAAA", font=("Segoe UI", 10, "italic"))

input_frame = tk.Frame(root, bg="#101820")
input_frame.pack(fill=tk.X, padx=15, pady=20)

entry = tk.Entry(input_frame, font=("Segoe UI", 13), bg="#2D3748", fg="white",
                 insertbackground="white", borderwidth=10, relief=tk.FLAT)
entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=5)
entry.bind("<Return>", lambda event: process_message())

send_button = tk.Button(input_frame, text="إرسال 🚀", command=process_message,
                        bg="#F2AA4C", fg="#101820", font=("Segoe UI", 11, "bold"),
                        relief=tk.FLAT, padx=15, cursor="hand2")
send_button.pack(side=tk.RIGHT, padx=5)

footer = tk.Label(root, text="Developed by Aseel, Jana & Dana", font=("Segoe UI", 8),
                  bg="#101820", fg="#555555")
footer.pack(pady=5)

root.mainloop()
