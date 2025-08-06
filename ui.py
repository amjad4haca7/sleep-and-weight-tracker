import tkinter as tk
from tkinter import messagebox
import main

root = tk.Tk()
root.title("Sleep And Weight Tracker")
root.geometry("600x400")

# --- Frame 1: Home Page ---
home = tk.Frame(root)
home.pack()

def sleep_choice():
    home.pack_forget()
    sleep.pack()

def weight_choice():
    home.pack_forget()
    weight.pack()

tk.Button(home, text='For Sleep', command=sleep_choice).pack(pady=10)
tk.Button(home, text='For Weight', command=weight_choice).pack(pady=10)
tk.Button(home, text='Exit', command=root.destroy).pack(pady=10)  # use destroy instead of quit

# --- Frame 2.1: Sleep Page ---
sleep = tk.Frame(root)

def time_fetch():
    sleep.pack_forget()
    sleep_entry.pack()

sleep_entry = tk.Frame(root)

def back_to_home_from_sleep():
    sleep.pack_forget()
    home.pack()
def back_to_sleep_from_sleep_entry():
    sleep_entry.pack_forget()
    sleep.pack()
def back_to_weight_from_weight_entry():
    weight_entry.pack_forget()
    weight.pack()

tk.Button(sleep, text='Add Entry', command=time_fetch).pack(pady=10)
tk.Button(sleep, text='Analyse', command=lambda: main.DataFetch().plotgraph()).pack(pady=10)
tk.Button(sleep, text='Back', command=back_to_home_from_sleep).pack(pady=10)

tk.Label(sleep_entry, text="Enter the time in HH:MM (24-hour)", font=("Arial", 14)).pack(pady=20)
tk.Label(sleep_entry, text="Sleep Time:").pack()
sleep_time = tk.Entry(sleep_entry)
sleep_time.pack()

tk.Label(sleep_entry, text="Wake Time:").pack()
wake_time = tk.Entry(sleep_entry)
wake_time.pack()
tk.Button(sleep_entry, text='Back', command=back_to_sleep_from_sleep_entry).pack(pady=10)

def submit_time():
    st = sleep_time.get()
    wt = wake_time.get()
    entry = main.SleepEntry()
    entry.dataentry(st, wt)
    messagebox.showinfo("Success", "Sleep entry added!")

tk.Button(sleep_entry, text='Add Entry', command=submit_time).pack(pady=10)


# --- Frame 3: Weight Page ---
weight = tk.Frame(root)

def weight_fetch():
    weight.pack_forget()
    weight_entry.pack()

weight_entry = tk.Frame(root)

tk.Label(weight_entry, text="Today's Weight:").pack()
w = tk.Entry(weight_entry)
w.pack()

def submit_weight():
    we = w.get()
    entry = main.WeightEntry()
    entry.fileentry(we)
    messagebox.showinfo("Success", "Weight entry added!")
tk.Button(weight_entry, text='Back', command=back_to_weight_from_weight_entry).pack(pady=10)

tk.Button(weight_entry, text='Add Entry', command=submit_weight).pack(pady=10)

def back_to_home_from_weight():
    weight.pack_forget()
    home.pack()

tk.Button(weight, text='Add Entry', command=weight_fetch).pack(pady=10)
tk.Button(weight, text='Analyse', command=lambda: main.WDataFetch().plot()).pack(pady=10)
tk.Button(weight, text='Back', command=back_to_home_from_weight).pack(pady=10)

root.mainloop()
