import tkinter as tk
import requests

API_URL = "http://127.0.0.1:8000/status/"


def refresh_data():
    try:
        response = requests.get(API_URL, timeout=5)
        if response.status_code == 200:
            data = response.json()
            center_lbl.config(text=f"Center: {data.get('command_center', 'N/A')}")
            status_lbl.config(
                text=f"Status: {data.get('status', 'N/A')}",
                fg="#15803d",
            )
            units_lbl.config(text=f"Active Units: {data.get('active_units', 'N/A')}")
            alerts_lbl.config(text=f"Alerts: {data.get('alerts', 'N/A')}")
        else:
            status_lbl.config(
                text=f"Request failed (HTTP {response.status_code})",
                fg="#b91c1c",
            )
    except requests.exceptions.RequestException:
        status_lbl.config(
            text="Server unreachable",
            fg="#b91c1c",
        )


root = tk.Tk()
root.title("Remote Command Center")
root.geometry("360x220")
root.configure(padx=20, pady=20)

tk.Label(root, text="Remote Command Center Output", font=("Segoe UI", 13, "bold")).pack(anchor="w", pady=(0, 10))
center_lbl = tk.Label(root, text="Center: --", font=("Segoe UI", 10))
center_lbl.pack(anchor="w", pady=2)

status_lbl = tk.Label(root, text="Status: --", font=("Segoe UI", 10, "bold"))
status_lbl.pack(anchor="w", pady=2)

units_lbl = tk.Label(root, text="Active Units: --", font=("Segoe UI", 10))
units_lbl.pack(anchor="w", pady=2)

alerts_lbl = tk.Label(root, text="Alerts: --", font=("Segoe UI", 10))
alerts_lbl.pack(anchor="w", pady=(2, 12))

tk.Button(root, text="Refresh", command=refresh_data, padx=12, pady=5).pack(anchor="w")

refresh_data()
root.mainloop()