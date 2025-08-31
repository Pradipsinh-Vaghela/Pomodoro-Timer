from tkinter import *
import math

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
MARRON = "#670D2F"
OFF_WHITE = "#FFF4B7"
BLACK = "#0F0E0E"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
TIMER = NONE
REPS = 0

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global REPS
    REPS = 0
    window.after_cancel(TIMER)
    title_label.config(text="Timer", fg=MARRON)
    check_mark_label.config(text="")
    canvas.itemconfig(timer_text, text="00:00")

# ---------------------------- TIMER MECHANISM ------------------------------- # 

def start_timer():
    global REPS
    REPS += 1
    work_sec = WORK_MIN * 60
    short_break_min = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if REPS == 8:
        title_label.config(text="Break", fg=BLACK)
        count_down(long_break_sec)

    elif REPS % 2 == 0:
        title_label.config(text="Break", fg=PINK)
        count_down(short_break_min)

    elif REPS % 2 != 0:
        title_label.config(text="Work", fg=MARRON)
        count_down(work_sec)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    global REPS
    global TIMER
    count_min = math.floor(count / 60)
    count_sec = count % 60
    label_check_mark = ""

    if count_sec <= 9:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        TIMER = window.after(1000, count_down, count-1)
    else:
        start_timer()
        for _ in range(math.floor(REPS / 2)):
            label_check_mark += "✅"
        check_mark_label.config(text=label_check_mark)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=OFF_WHITE)

title_label = Label(text="Timer", bg=OFF_WHITE, fg=MARRON, font=(FONT_NAME, 28, "bold"), padx=10, pady=10)
title_label.grid(column=1, row=0)

canvas = Canvas(width=200, height=224, bg=OFF_WHITE, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100,112, image=tomato_img)
timer_text = canvas.create_text(100,130, text="00:00", fill="white", font=(FONT_NAME, 28, "bold"))
canvas.grid(column=1, row=1)

start_btn = Button(text="Start", bg=MARRON, fg=OFF_WHITE, command=start_timer ,padx=10, pady=5)
start_btn.grid(column=0, row=2)

reset_btn = Button(text="Reset", bg=MARRON, fg=OFF_WHITE, padx=10, pady=5, command=reset_timer)
reset_btn.grid(column=2, row=2)

check_mark_label = Label(bg=OFF_WHITE, fg=MARRON, font=(FONT_NAME, 10, "bold"), padx=10, pady=5)
check_mark_label.grid(column=1, row=3)

window.mainloop()
