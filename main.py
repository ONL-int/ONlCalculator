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

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", font=("Arial", 45), background=color_winter_gray,
                      foreground=color_white, anchor="e")

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button( frame, text=value, font=("Arial", 30), width=column_count - 1, height=1,
                                 command=lambda value=value: button_clicked(value))
        button.grid(row=row+1, column=column)

frame.pack()

def button_clicked(value):
    pass

window.mainloop()