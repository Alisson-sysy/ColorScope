import tkinter as tk

def default_button(window, command, text, state):
    botao = tk.Button(
        window,
        text=text,
        bg="#507445",
        fg="white",
        font=("Arial", 12, "bold"),
        relief="flat",
        padx=10,
        pady=5,
        command=command,
        state=state,
        disabledforeground="#b8b8b8",
    )

    return botao

def default_label(window, text):
    label = tk.Label(
        window,
        text=text,
        font=("Arial", 10),
        bg="#f0f0f0",
        fg="#333333",
        padx=10,
        pady=5,
        bd=1,
        relief="solid",
        highlightbackground="#8f1616"
    )
    return label