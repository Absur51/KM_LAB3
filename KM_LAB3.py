import tkinter as tk
from tkinter import messagebox
from tkinter import simpledialog
import time
import math

# Создание основного окна
root = tk.Tk()

root.title("Часы")
root.geometry("850x650")
root.minsize(520, 520)
root.resizable(True, True)

# Цвета интерфейса
BG = "#111827"
CARD = "#1F2937"
GREEN = "#2DD4BF"
PURPLE = "#8B5CF6"
RED = "#EF4444"
BLUE = "#3B82F6"
WHITE = "#F9FAFB"
GRAY = "#9CA3AF"

root.config(bg=BG)

# ПЕРЕМЕННЫЕ СЕКУНДОМЕРА

temp = 0
start_time = 0
is_stopwatch_working = False
is_stopwatch_stopping = False
point_number = 0

# ПЕРЕМЕННЫЕ ТАЙМЕРА

timer_seconds = 0
timer_finish = 0
is_timer_working = False
is_timer_stopping = False
fullscreen = False

# ФОРМАТИРОВАНИЕ ВРЕМЕНИ

def format_stopwatch(seconds):
    total = int(seconds * 100)
    hours = total // 360000
    minutes = (total // 6000) % 60
    seconds = (total // 100) % 60
    millyseconds = total % 100

    return f"{hours:02}:{minutes:02}:{seconds:02}.{millyseconds:02}"


def format_timer(seconds):
    seconds = math.ceil(seconds)
    hours = seconds // 3600
    minutes = (seconds // 60) % 60
    seconds = seconds % 60

    return f"{hours:02}:{minutes:02}:{seconds:02}"

# СЕКУНДОМЕР

# Получение текущего времени секундомера
def get_stopwatch_time():
    if is_stopwatch_working:
        return temp + time.monotonic() - start_time

    return temp

# Запуск секундомера
def start_stopwatch():
    global start_time, is_stopwatch_working

    but_stop.pack(side="left", padx=8)
    but_check.pack(side="left", padx=8)
    but_start.pack_forget()
    start_time = time.monotonic()
    is_stopwatch_working = True

# Пауза секундомера
def stop_stopwatch():
    global temp, is_stopwatch_working, is_stopwatch_stopping

    temp = get_stopwatch_time()
    but_cont.pack(side="left", padx=8)
    but_end.pack(side="left", padx=8)
    but_stop.pack_forget()
    but_check.pack_forget()
    is_stopwatch_stopping = True
    is_stopwatch_working = False
    lab1.config(text=format_stopwatch(temp))

# Продолжение секундомера
def continue_stopwatch():
    global start_time, is_stopwatch_working, is_stopwatch_stopping

    but_stop.pack(side="left", padx=8)
    but_check.pack(side="left", padx=8)
    but_cont.pack_forget()
    but_end.pack_forget()
    start_time = time.monotonic()
    is_stopwatch_stopping = False
    is_stopwatch_working = True

# Сброс секундомера
def end_stopwatch():
    global temp, point_number, is_stopwatch_working, is_stopwatch_stopping

    temp = 0
    point_number = 0
    lab1.config(text="00:00:00.00")
    but_start.pack(side="left", padx=8)
    but_end.pack_forget()
    but_cont.pack_forget()
    points_list.delete(0, tk.END)
    is_stopwatch_stopping = False
    is_stopwatch_working = False

# Сохранение промежуточного времени
def check_stopwatch():
    global point_number

    point_number += 1
    current_time = get_stopwatch_time()
    text = "Точка " + str(point_number)
    text += "       " + format_stopwatch(current_time)
    points_list.insert(tk.END, text)
    points_list.see(tk.END)

# ТАЙМЕР

# Блокировка полей ввода
def block_timer_fields():
    entry_hours.config(state="disabled")
    entry_minutes.config(state="disabled")
    entry_seconds.config(state="disabled")

# Разблокировка полей ввода
def unblock_timer_fields():
    entry_hours.config(state="normal")
    entry_minutes.config(state="normal")
    entry_seconds.config(state="normal")

# Запуск таймера
def start_timer():
    global timer_seconds, timer_finish, is_timer_working, is_timer_stopping

    try:
        hours = int(entry_hours.get())
        minutes = int(entry_minutes.get())
        seconds = int(entry_seconds.get())

        if hours < 0 or hours > 99:
            messagebox.showerror("Ошибка", "Количество часов должно быть от 0 до 99!")
            return

        if minutes < 0 or minutes > 59:
            messagebox.showerror("Ошибка","Количество минут должно быть от 0 до 59!")
            return

        if seconds < 0 or seconds > 59:
            messagebox.showerror("Ошибка", "Количество секунд должно быть от 0 до 59!")
            return

        if hours == 0 and minutes == 0 and seconds == 0:
            messagebox.showwarning("Внимание", "Установите время больше нуля!")
            return

        timer_finish = time.monotonic() + timer_seconds
        is_timer_working = True
        is_timer_stopping = False
        timer_label.config(text=format_timer(timer_seconds))
        timer_start_button.config(text="Пауза", bg=PURPLE, command=pause_timer)
        timer_status.config(text="Идёт обратный отсчет", fg=GREEN)
        block_timer_fields()

    except ValueError:
        messagebox.showerror("Ошибка", "Введите целые числа в поля времени!")

# Пауза таймера
def pause_timer():
    global timer_seconds, is_timer_working, is_timer_stopping

    timer_seconds = timer_finish - time.monotonic()
    if timer_seconds <= 0:
        finish_timer()
        return

    is_timer_working = False
    is_timer_stopping = True
    timer_label.config(text=format_timer(timer_seconds))
    timer_start_button.config(text="Продолжить", bg=GREEN, command=continue_timer)
    timer_status.config(text="Таймер на паузе", fg=GRAY)

# Продолжение таймера
def continue_timer():
    global timer_finish, is_timer_working, is_timer_stopping

    timer_finish = time.monotonic() + timer_seconds
    is_timer_working = True
    is_timer_stopping = False
    timer_start_button.config(text="Пауза", bg=PURPLE, command=pause_timer)
    timer_status.config(text="Идёт обратный отсчет", fg=GREEN)

# Сброс таймера
def reset_timer():
    global timer_seconds, is_timer_working, is_timer_stopping

    timer_seconds = 0
    is_timer_working = False
    is_timer_stopping = False
    timer_label.config(text="00:00:00", fg=WHITE)
    timer_start_button.config(text="Начать", bg=GREEN, command=start_timer)
    timer_status.config(text="Установите время", fg=GRAY)
    unblock_timer_fields()

    entry_hours.delete(0, tk.END)
    entry_minutes.delete(0, tk.END)
    entry_seconds.delete(0, tk.END)

    entry_hours.insert(0, "00")
    entry_minutes.insert(0, "00")
    entry_seconds.insert(0, "00")

# Окончание работы таймера
def finish_timer():
    global timer_seconds, is_timer_working, is_timer_stopping

    timer_seconds = 0
    is_timer_working = False
    is_timer_stopping = False
    timer_label.config(text="00:00:00", fg=WHITE)
    timer_start_button.config(text="Начать", bg=GREEN, command=start_timer)
    timer_status.config(text="Время вышло!", fg=RED)
    unblock_timer_fields()

    root.bell()

    messagebox.showinfo("Таймер", "Время вышло!")

# ОБНОВЛЕНИЕ ВРЕМЕНИ

def tick():
    if is_stopwatch_working:
        current_time = get_stopwatch_time()
        lab1.config(text=format_stopwatch(current_time))

    if is_timer_working:
        remaining = timer_finish - time.monotonic()
        if remaining <= 0:
            finish_timer()
        else:
            timer_label.config(text=format_timer(remaining))

    root.after(30, tick)

# ПЕРЕКЛЮЧЕНИЕ РЕЖИМОВ

def main_stopwatch():
    timer_frame.pack_forget()
    stopwatch_frame.pack(fill="both", expand=True, padx=20, pady=10)
    but1.config(bg=CARD)
    but2.config(bg=PURPLE)

def main_timer():
    stopwatch_frame.pack_forget()
    timer_frame.pack(fill="both", expand=True, padx=20, pady=10)
    but1.config(bg=PURPLE)
    but2.config(bg=CARD)

# Установка собственного размера окна
def change_screen():
    global fullscreen

    try:
        width = simpledialog.askstring("Размер окна", "Введите ширину окна:")
        if width is None:
            return

        height = simpledialog.askstring("Размер окна", "Введите высоту окна:")
        if height is None:
            return

        width = int(width)
        height = int(height)
        if width < 520 or width > 3000:
            raise ValueError
        if height < 520 or height > 2000:
            raise ValueError

        fullscreen = False
        root.attributes("-fullscreen", False)
        root.geometry(str(width) + "x" + str(height))

    except ValueError:
        messagebox.showerror("Ошибка", "Введите корректные размеры окна!\n"
            "Ширина: от 520 до 3000\nВысота: от 520 до 2000.")

# Полноэкранный режим
def full_screen(event=None):
    global fullscreen

    fullscreen = not fullscreen
    root.attributes("-fullscreen", fullscreen)

# Выход из полноэкранного режима
def exit_full_screen(event=None):
    global fullscreen

    fullscreen = False
    root.attributes("-fullscreen", False)

# Изменение размера цифр
def resize_text(event):
    if event.widget == root:
        size = event.width // 14
        if size < 30: size = 30
        if size > 85: size = 85

        lab1.config(font=("Consolas", size, "bold"))
        timer_label.config(font=("Consolas", size, "bold"))

# ВЕРХНЕЕ МЕНЮ ПРИЛОЖЕНИЯ

menu = tk.Menu(root)
root.config(menu=menu)

# Меню настройки экрана
settings_menu = tk.Menu(menu, tearoff=0)
settings_menu.add_command(label="Задать свой размер окна", command=change_screen)
menu.add_cascade(label="Настройки экрана", menu=settings_menu)

# ОБЩИЙ ИНТЕРФЕЙС

title = tk.Label(root, text="ЧАСЫ", font=("Arial", 24, "bold"), bg=BG, fg=WHITE)
title.pack(pady=12)

# Область переключения режимов
mode_frame = tk.Frame(root, bg=BG)
mode_frame.pack(pady=5)

# Функция создания одинаковых кнопок
def create_button(parent, text, color, command):
    button = tk.Button(parent, text=text, font=("Arial", 12, "bold"), bg=color, fg=WHITE, activebackground=BLUE,
        activeforeground=WHITE, width=13, height=2, relief="flat", borderwidth=0, cursor="hand2", command=command)
    return button

# Кнопки переключения режимов
but1 = create_button(mode_frame, "Таймер", CARD, main_timer)
but2 = create_button(mode_frame, "Секундомер", PURPLE, main_stopwatch)
but1.pack(side="left", padx=5)
but2.pack(side="left", padx=5)

# ИНТЕРФЕЙС СЕКУНДОМЕРА

stopwatch_frame = tk.Frame(root, bg=CARD)
stopwatch_title = tk.Label(stopwatch_frame, text="СЕКУНДОМЕР", font=("Arial", 13, "bold"), bg=CARD, fg=GRAY)
stopwatch_title.pack(pady=12)

# Отображение времени секундомера
lab1 = tk.Label(stopwatch_frame, text="00:00:00.00", font=("Consolas", 60, "bold"), bg=CARD, fg=GREEN)
lab1.pack(pady=8)

# Область кнопок секундомера
stopwatch_buttons = tk.Frame(stopwatch_frame, bg=CARD)
stopwatch_buttons.pack(pady=12)

# Кнопки секундомера
but_start = create_button(stopwatch_buttons, "Начать", GREEN, start_stopwatch)
but_stop = create_button(stopwatch_buttons, "Пауза", PURPLE, stop_stopwatch)
but_end = create_button(stopwatch_buttons, "Сбросить", RED, end_stopwatch)
but_cont = create_button(stopwatch_buttons, "Продолжить", GREEN, continue_stopwatch)
but_check = create_button(stopwatch_buttons, "Точка", BLUE, check_stopwatch)
but_start.pack(side="left", padx=8)

# Заголовок списка промежуточных результатов
points_title = tk.Label(stopwatch_frame, text="Промежуточное время",
    font=("Arial", 12), bg=CARD,fg=GRAY)
points_title.pack(pady=5)

# Список промежуточных результатов
points_list = tk.Listbox(stopwatch_frame, font=("Consolas", 13), bg=BG, fg=WHITE, selectbackground=PURPLE,
    selectforeground=WHITE, relief="flat", highlightthickness=0, justify="center", height=5)
points_list.pack(fill="both", expand=True, padx=25, pady=12)

# ИНТЕРФЕЙС ТАЙМЕРА

timer_frame = tk.Frame(root, bg=CARD)
timer_title = tk.Label(timer_frame, text="ТАЙМЕР", font=("Arial", 13, "bold"), bg=CARD, fg=GRAY)
timer_title.pack(pady=12)

# Отображение времени таймера
timer_label = tk.Label(timer_frame, text="00:00:00",
    font=("Consolas", 60, "bold"), bg=CARD, fg=WHITE)
timer_label.pack(pady=8)

# Область ввода времени
input_frame = tk.Frame(timer_frame, bg=CARD)
input_frame.pack(pady=10)

# Подписи полей
hours_label = tk.Label(input_frame, text="Часы", font=("Arial", 11), bg=CARD, fg=GRAY)
minutes_label = tk.Label(input_frame, text="Минуты", font=("Arial", 11), bg=CARD, fg=GRAY)
seconds_label = tk.Label(input_frame, text="Секунды", font=("Arial", 11), bg=CARD, fg=GRAY)

hours_label.grid(row=0, column=0, pady=5)
minutes_label.grid(row=0, column=1, pady=5)
seconds_label.grid(row=0, column=2, pady=5)

# Функция создания поля ввода
def create_entry(parent):
    entry = tk.Entry(parent, font=("Consolas", 20, "bold"), bg=BG,
        fg=WHITE, insertbackground=WHITE, disabledbackground=BG,
        disabledforeground=GRAY, justify="center", width=5, relief="flat")

    entry.insert(0, "00")
    return entry

# Поля ввода времени
entry_hours = create_entry(input_frame)
entry_minutes = create_entry(input_frame)
entry_seconds = create_entry(input_frame)

entry_hours.grid(row=1, column=0, padx=12)
entry_minutes.grid(row=1, column=1, padx=12)
entry_seconds.grid(row=1, column=2, padx=12)

# Область кнопок таймера
timer_buttons = tk.Frame(timer_frame, bg=CARD)
timer_buttons.pack(pady=18)

# Кнопки таймера
timer_start_button = create_button(timer_buttons, "Начать", GREEN, start_timer)
timer_reset_button = create_button(timer_buttons, "Сбросить", RED, reset_timer)
timer_start_button.pack(side="left", padx=8)
timer_reset_button.pack(side="left", padx=8)

# Информация о состоянии таймера
timer_status = tk.Label(timer_frame, text="Установите время",
    font=("Arial", 12), bg=CARD, fg=GRAY)
timer_status.pack(pady=5)

# ЗАПУСК ПРИЛОЖЕНИЯ

root.bind("<F11>", full_screen)
root.bind("<Escape>", exit_full_screen)

root.bind("<Configure>", resize_text)

main_stopwatch()

tick()

root.mainloop()
