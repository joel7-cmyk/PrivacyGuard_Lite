import tkinter as tk
from scanner import scan_website


def run_scan():
    url = entry.get()
    result = scan_website(url)

    output.delete("1.0", tk.END)

    output.insert(tk.END, "🔐 PrivacyGuard Lite Report\n")
    output.insert(tk.END, "-------------------------\n\n")

    output.insert(tk.END, f"URL: {result['url']}\n")
    output.insert(tk.END, f"SSL: {result['ssl']}\n")
    output.insert(tk.END, f"Score: {result['score']}\n\n")

    output.insert(tk.END, "Headers Issues:\n")
    for h in result["headers"]:
        output.insert(tk.END, f"- {h}\n")

    output.insert(tk.END, "\nCookies Issues:\n")
    for c in result["cookies"]:
        output.insert(tk.END, f"- {c}\n")

    output.insert(tk.END, "\nTrackers:\n")
    for t in result["trackers"]:
        output.insert(tk.END, f"- {t}\n")


# UI Window
app = tk.Tk()
app.title("PrivacyGuard Lite")
app.geometry("600x500")

# Input
entry = tk.Entry(app, width=50)
entry.pack(pady=10)

# Button
btn = tk.Button(app, text="Scan Website", command=run_scan)
btn.pack(pady=5)

# Output box
output = tk.Text(app, height=25, width=70)
output.pack(pady=10)

app.mainloop()