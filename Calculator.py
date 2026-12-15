import tkinter
import math

button_values = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

color_light_gray = "#D4D4D2"
color_black = "#1C1C1C"
color_dark_gray = "#505050"
color_orange = "#FF9500"
color_white = "white"

# Window setup
window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)
window.configure(bg=color_black)

frame = tkinter.Frame(window, bg=color_black)

label = tkinter.Label(
    frame,
    text="0",
    font=("Arial", 45),
    background=color_black,
    foreground=color_white,
    anchor="e",
    width=column_count
)

label.grid(row=0, column=0, columnspan=column_count, sticky="we")

# Calculator variables
A = None
operator = None
start_new = True


def clear_all():
    global A, operator, start_new

    A = None
    operator = None
    start_new = True
    label["text"] = "0"


def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)


def calculate():
    global A, operator

    if A is None or operator is None:
        return

    B = float(label["text"])
    numA = float(A)

    if operator == "+":
        result = numA + B

    elif operator == "-":
        result = numA - B

    elif operator == "×":
        result = numA * B

    elif operator == "÷":
        if B == 0:
            label["text"] = "Cannot divide by 0"
            A = None
            operator = None
            return
        result = numA / B

    label["text"] = remove_zero_decimal(result)

    A = None
    operator = None


def button_clicked(value):
    global A, operator, start_new

    if value == "AC":
        clear_all()

    elif value == "+/-":
        try:
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)
        except ValueError:
            pass

    elif value == "%":
        try:
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)
        except ValueError:
            pass

    elif value == "√":
        try:
            number = float(label["text"])

            if number < 0:
                label["text"] = "Invalid input"
            else:
                result = math.sqrt(number)
                label["text"] = remove_zero_decimal(result)

            A = None
            operator = None
            start_new = True

        except ValueError:
            label["text"] = "Invalid input"

    elif value in ["+", "-", "×", "÷"]:

        if A is not None and operator is not None:
            calculate()

        if label["text"] == "Cannot divide by 0":
            return

        A = label["text"]
        operator = value
        start_new = True

    elif value == "=":
        calculate()
        start_new = True

    elif value == ".":
        if start_new:
            label["text"] = "0."
            start_new = False
        elif "." not in label["text"]:
            label["text"] += "."

    elif value in "0123456789":

        if start_new or label["text"] in [
            "Invalid input",
            "Cannot divide by 0"
        ]:
            label["text"] = value
            start_new = False

        elif label["text"] == "0":
            label["text"] = value

        else:
            label["text"] += value


# Create calculator buttons
for row in range(row_count):
    for column in range(column_count):

        value = button_values[row][column]

        button = tkinter.Button(
            frame,
            text=value,
            font=("Arial", 30),
            width=column_count - 1,
            height=1,
            command=lambda value=value: button_clicked(value)
        )

        if value in top_symbols:
            button.config(
                foreground=color_black,
                background=color_light_gray
            )

        elif value in right_symbols:
            button.config(
                foreground=color_white,
                background=color_orange
            )

        else:
            button.config(
                foreground=color_white,
                background=color_dark_gray
            )

        button.grid(row=row + 1, column=column)

frame.pack()

# Center the window
window.update()

window_width = window.winfo_width()
window_height = window.winfo_height()

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(
    f"{window_width}x{window_height}+{window_x}+{window_y}"
)

window.mainloop()
