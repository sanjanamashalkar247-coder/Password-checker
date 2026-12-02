import tkinter as tk
from tkinter import messagebox

# Password Strength Analyzer

root = tk.Tk()
root.title("Password Strength Analyzer")
root.geometry("520x570")
root.configure(bg="#f2f5fa")
root.resizable(False, False)

COMMON_PASSWORDS = {
    "password", "123456", "12345678",
    "qwerty", "admin", "welcome"
}


def analyze_password():

    password = password_entry.get()

    if password == "":
        messagebox.showwarning(
            "Warning", "Please enter a password"
        )
        return

    lower = any(ch.islower() for ch in password)
    upper = any(ch.isupper() for ch in password)
    digit = any(ch.isdigit() for ch in password)
    special = any(not ch.isalnum() for ch in password)

    score = sum([
        len(password) >= 8,
        len(password) >= 12,
        lower and upper,
        digit,
        special
    ])

    if password.lower() in COMMON_PASSWORDS or len(password) < 8 or score <= 2:
        strength = "WEAK"
        color = "red"

    elif score <= 4:
        strength = "MEDIUM"
        color = "orange"

    else:
        strength = "STRONG"
        color = "green"

    result_label.config(
        text="Password Strength: " + strength,
        fg=color
    )

    strength_bar.delete("all")

    width = int(score / 5 * 400)

    strength_bar.create_rectangle(
        0, 0, width, 18,
        fill=color,
        outline=color
    )

    suggestions = []

    if password.lower() in COMMON_PASSWORDS:
        suggestions.append("Avoid common passwords.")

    if len(password) < 8:
        suggestions.append("Use at least 8 characters.")
    elif len(password) < 12:
        suggestions.append("Use 12 or more characters.")

    if not upper:
        suggestions.append("Add uppercase letters.")

    if not lower:
        suggestions.append("Add lowercase letters.")

    if not digit:
        suggestions.append("Add numbers.")

    if not special:
        suggestions.append("Add special characters.")

    if not suggestions:
        suggestions.append("Good job! All checks passed.")

    suggestion_text.config(state="normal")
    suggestion_text.delete("1.0", tk.END)

    for item in suggestions:
        suggestion_text.insert(tk.END, "• " + item + "\n")

    suggestion_text.config(state="disabled")


def toggle_password():

    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show")


def clear_fields():

    password_entry.delete(0, tk.END)

    result_label.config(
        text="Password Strength: Not checked",
        fg="#26364a"
    )

    strength_bar.delete("all")

    suggestion_text.config(state="normal")
    suggestion_text.delete("1.0", tk.END)
    suggestion_text.config(state="disabled")


# Heading
title = tk.Label(
    root,
    text="Password Strength Analyzer",
    font=("Arial", 21, "bold"),
    bg="#f2f5fa",
    fg="#2058b5"
)
title.pack(pady=25)

# Password Label
tk.Label(
    root,
    text="Enter your password",
    font=("Arial", 12, "bold"),
    bg="#f2f5fa"
).pack()

# Password Entry
entry_frame = tk.Frame(root, bg="#f2f5fa")
entry_frame.pack(padx=40, pady=10)

password_entry = tk.Entry(
    entry_frame,
    font=("Arial", 14),
    show="*",
    width=30
)
password_entry.pack(side="left", ipady=7)

# Show/Hide Button
show_button = tk.Button(
    entry_frame,
    text="Show",
    command=toggle_password
)
show_button.pack(side="left", padx=5)

# Analyze Button
tk.Button(
    root,
    text="Analyze Password",
    command=analyze_password,
    font=("Arial", 12, "bold"),
    bg="#2864df",
    fg="white",
    padx=20,
    pady=10
).pack(pady=15)

# Result
result_label = tk.Label(
    root,
    text="Password Strength: Not checked",
    font=("Arial", 15, "bold"),
    bg="#f2f5fa"
)
result_label.pack(pady=10)

# Strength Bar
strength_bar = tk.Canvas(
    root,
    width=400,
    height=18,
    bg="#dce3ed",
    highlightthickness=0
)
strength_bar.pack()

# Suggestions
tk.Label(
    root,
    text="Suggestions",
    font=("Arial", 14, "bold"),
    bg="#f2f5fa",
    fg="#2058b5"
).pack(pady=20)

suggestion_text = tk.Text(
    root,
    height=7,
    width=48,
    font=("Arial", 11)
)
suggestion_text.pack(padx=40)
suggestion_text.config(state="disabled")

# Clear Button
tk.Button(
    root,
    text="Clear",
    command=clear_fields,
    font=("Arial", 11, "bold"),
    padx=20
).pack(pady=15)

# Footer
tk.Label(
    root,
    text="Password is checked locally and is not saved.",
    bg="#f2f5fa",
    fg="gray"
).pack()

root.mainloop()