import tkinter

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values) #5
column_count = len(button_values[0]) #4

color_winter_gray = "#656565"
color_russian_red = "#D40000"
color_titanium = "#898580"
color_white = "white"
color_black_aura = "#11100F"

#window setup
window = tkinter.Tk() #create the window
window.title("calculator")
window.resizable(False, False)
window.config(background=color_black_aura)

frame = tkinter.Frame(window, background=color_titanium)
frame.pack()   #  CRITICAL: Pack the frame into te window so it expands

label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=color_winter_gray,
    foreground=color_white,
    anchor="e",
    width=11,
    padx=15,
    pady=10
)

label.grid(row=0, column=0)

window.mainloop()