import customtkinter as ctk
from detector import analyze_url

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

app = ctk.CTk()
app.title("Phishing URL Detector")
app.geometry("700x600")
app.resizable(False, False)

def scan_url():
    url = url_entry.get()

    result = analyze_url(url)

    progress.set(result["score"] / 100)

    if result["result"] == "Safe":
        color = "green"
    elif result["result"] == "Suspicious":
        color = "orange"
    else:
        color = "red"

    result_label.configure(
        text=f"{result['result']} ({result['score']}%)",
        text_color=color
    )

    reasons_box.delete("1.0", "end")

    if result["reasons"]:
        reasons_box.insert(
            "end",
            "\n".join(f"• {reason}" for reason in result["reasons"])
        )
    else:
        reasons_box.insert(
            "end",
            "No suspicious signs found."
        )



        
def clear_fields():
    url_entry.delete(0, "end")
    result_label.configure(text="")
    reasons_box.delete("1.0", "end")
    progress.set(0)    

    

title = ctk.CTkLabel(
    app,
    text="Phishing URL Detector",
    font=("Arial", 28, "bold")
)
title.pack(pady=20)


url_entry = ctk.CTkEntry(
    app,
    width=500,
    height=40,
    placeholder_text="Paste URL here..."
)
url_entry.pack(pady=15)


scan_button = ctk.CTkButton(
    app,
    text="Scan URL",
    command=scan_url
)
scan_button.pack(pady=15)
clear_button = ctk.CTkButton(
    app,
    text="Clear",
    command=clear_fields
)

clear_button.pack(pady=5)



result_label = ctk.CTkLabel(
    app,
    text="",
    font=("Arial", 20, "bold")
)
result_label.pack(pady=15)


reasons_title = ctk.CTkLabel(
    app,
    text="Reasons",
    font=("Arial", 18, "bold")
)

reasons_title.pack(pady=(15, 5))


reasons_box = ctk.CTkTextbox(
    app,
    width=500,
    height=150
)

reasons_box.pack(pady=5)
risk_label = ctk.CTkLabel(
    app,
    text="Risk Score",
    font=("Arial", 18, "bold")
)

risk_label.pack(pady=(15, 5))
progress = ctk.CTkProgressBar(
    app,
    width=400
)

progress.pack(pady=15)

progress.set(0)


app.mainloop()