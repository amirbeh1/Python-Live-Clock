import tkinter as tk
from datetime import datetime
import jdatetime

# Create the main window
root = tk.Tk()
root.title("Live Clock and Date")
root.geometry("350x150")
root.configure(bg="#1a1a2e")

# Time Label
time_label = tk.Label(root, font=("Tahoma", 30, "bold"), bg="#1a1a2e", fg="#e94560")
time_label.pack(pady=(20, 5))

# Date Label
date_label = tk.Label(root, font=("Tahoma", 12), bg="#1a1a2e", fg="#a8a8b3")
date_label.pack()

# Dictionaries for Persian names
persian_weekdays = {
    0: "دوشنبه", 1: "سه‌شنبه", 2: "چهارشنبه", 3: "پنجشنبه", 
    4: "جمعه", 5: "شنبه", 6: "یکشنبه"
}
persian_months = {
    1: "فروردین", 2: "اردیبهشت", 3: "خرداد", 4: "تیر", 
    5: "مرداد", 6: "شهریور", 7: "مهر", 8: "آبان", 
    9: "آذر", 10: "دی", 11: "بهمن", 12: "اسفند"
}

def update_time():
    now = datetime.now()
    
    # Format the time
    time_string = now.strftime("%H:%M:%S")
    
    # Convert to Shamsi
    shamsi_date = jdatetime.date.fromgregorian(date=now.date())
    
    # Get Persian names from dictionaries
    weekday_name = persian_weekdays[shamsi_date.weekday()]
    month_name = persian_months[shamsi_date.month]
    
    # Build the date string in Persian
    date_string = f"{weekday_name}، {shamsi_date.day} {month_name} {shamsi_date.year}"

    # Update labels
    time_label.config(text=time_string)
    date_label.config(text=date_string)

    # Schedule next update
    root.after(1000, update_time)

# Start the clock
update_time()
root.mainloop()