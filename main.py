import csv
from pathlib import Path
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import re
import unicodedata
import os
import sys

import cv2
import numpy as np

import style

# (H) is stored as 0–179. Rough guide:

# 0–10 ≈ red
# 10–25 ≈ orange
# 25–35 ≈ yellow
# 35–85 ≈ green
# 85–105 ≈ cyan/teal
# 105–135 ≈ blue
# 135–160 ≈ purple
# 160–179 ≈ magenta → wraps back to red

lower_green = np.array([35, 25, 30])
upper_green = np.array([85, 255, 255])

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".bmp", ".tif", ".tiff", ".webp"}


def verify_path(path):
    issues = []

    # \s matches any whitespace character (spaces, tabs, newlines)
    if re.search(r"\s", path):
        issues.append("spaces")

    # unicodedata.normalize("NFKD", path) decomposes characters into their base characters and diacritical marks.
    # (i.e, the word "São" becomes "S" + ̃ + "a" + "o")
    # unicodedata.combining(c) returns True if the character c is a diacritical mark (like: ~), and False otherwise.
    if any(unicodedata.combining(c) for c in unicodedata.normalize("NFKD", path)):
        issues.append("accents")

    return issues

def resource_path(relative_path):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    return os.path.join(base_path, relative_path)

def calculate_coverage(folder):
    results = []

    if verify_path(folder):
        messagebox.showerror(
            "Error",
            f"The folder path contains {' and '.join(verify_path(folder))}. "
            "Please choose a folder without spaces or accents.",
        )

        return results

    for file in sorted(Path(folder).iterdir()):
        if not file.is_file() or file.suffix.lower() not in IMAGE_EXTENSIONS:
            continue

        image = cv2.imread(str(file))
        if image is None:
            continue

        hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, lower_green, upper_green)
        total_pixels = hsv.shape[0] * hsv.shape[1]
        green_pixels = np.count_nonzero(mask)
        percentage = (green_pixels / total_pixels) * 100
        results.append((file.name, percentage))

    return results


class Application:
    def __init__(self, window):
        self.window = window
        self.window.title("Color area calculator")
        self.window.geometry("700x480")
        self.window.configure(bg="#E8F5EC")
        self.window.iconbitmap(resource_path("ColorScope.ico"))
        self.results = []

        ttk.Label(
            window,
            text="Select the folder containing the images",
            font=("Segoe UI", 12, "bold"),
            background="#E8F5EC",
        ).pack(pady=(20, 8))

        frame = tk.Frame(window, bg="#E8F5EC")
        frame.pack()

        style.default_button(frame, command=self.choose_folder, text="Choose folder", state="normal").pack(side="left")

        self.folder_label = style.default_label(frame, "No folder selected")
        self.folder_label.pack(padx=8, pady=8, side="right")

        self.result_text = tk.Text(window, height=16, width=80, state="disabled")
        self.result_text.pack(padx=20, pady=8, fill="both", expand=True)

        self.save_button = style.default_button(window, command=self.save_csv, text="Save results as CSV", state="disabled")

        # self.save_button = ttk.Button(
        #     window, text="Save results as CSV", command=self.save_csv, state="disabled"
        # )
        self.save_button.pack(pady=(0, 16))

    def choose_folder(self):
        folder = filedialog.askdirectory(title="Choose the image folder")
        if not folder:
            return

        self.folder_label.config(text=folder)
        self.results = calculate_coverage(folder)
        self.result_text.config(state="normal")
        self.result_text.delete("1.0", tk.END)

        if not self.results:
            self.result_text.insert(tk.END, "No compatible images were found.")
            self.save_button.config(state="disabled")
        else:
            for name, percentage in self.results:
                self.result_text.insert(
                    tk.END, f"{name}: green coverage of {percentage:.2f}%\n"
                )
            self.save_button.config(state="normal")

        self.result_text.config(state="disabled")

    def save_csv(self):
        destination = filedialog.asksaveasfilename(
            title="Save results",
            defaultextension=".csv",
            filetypes=[("CSV file", "*.csv")],
        )
        if not destination:
            return

        with open(destination, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.writer(file, delimiter=";")
            writer.writerow(["Image", "Green coverage (%)"])
            writer.writerows((name, f"{percentage:.2f}") for name, percentage in self.results)

        messagebox.showinfo("Done", "Results saved successfully.")


if __name__ == "__main__":
    window = tk.Tk()
    Application(window)
    window.mainloop()