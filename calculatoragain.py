import tkinter
from tkmacosx import Button

button_values = [
    ["AC", "+/-", "%", "÷"], 
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "+/-", "%"]

# count of rows and collumns
row_count = len(button_values)
collumn_count = len(button_values[0])


# colors for ur calculator
Alice_blue = '#f0f8ff'
Aqua_Marine = '#7fffd4'
bisque = '#cdb79e'
orange = "#ffa500"
black = "#000000"


# tkinter.Tk() features create a window
window = tkinter.Tk()
window.title("Calculator again")
window.resizable(False,False)


# same features create a frame
frame = tkinter.Frame()
label = tkinter.Label(frame, text = "0", font=("Arial", 45), 
                      background=orange,foreground=Alice_blue,
 anchor="w"   ,    width=collumn_count              ) #anchor positions text, "w" means left
# Undert hsi line i made grid for buttons and label(where numbers are written)
label.grid(row = 0, column=0, columnspan=collumn_count, sticky="we")
#"we" here means west to east left to right
for row in range(row_count):
    for column in range(collumn_count):
        value = button_values[row][column]
        button = Button(frame, text=value, font=("Arial", 30),
                width=90, height=70, borderless=1,
                command=lambda value=value: button_clicked(value))
        
        if value in top_symbols:
            button.config(fg=black,bg=Aqua_Marine)
        elif value in right_symbols:
            button.config(fg=black, bg=bisque)
        else:
            button.config(fg=black, bg=Alice_blue)
        button.grid(row=row+1, column=column)

      
       
       
        frame.pack()



        # button clicking logic x+y x-y x*y x/y

        #A+B, A-B, A*B, A/B
A = "0"
operator = None
B = None

def clear_all():
    global A, B, operator
    A = "0"
    operator = None
    B = None

def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_clicked(value):
    global right_symbols, top_symbols, label, A, B, operator

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B = label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal(numA + numB)
                elif operator == "-":
                    label["text"] = remove_zero_decimal(numA - numB)
                elif operator == "×":
                    label["text"] = remove_zero_decimal(numA * numB)
                elif operator == "÷":
                    label["text"] = remove_zero_decimal(numA / numB)
                elif operator == "√":
                    label["text"] = remove_zero_decimal(numA ** (1 / numB))
                clear_all()

        elif value in "+-×÷": #500 +, *
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"
            
            operator = value

    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"] = "0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) / 100
            label["text"] = remove_zero_decimal(result)           
        
    elif value == "√":
        result = float(label["text"]) ** 0.5
        label["text"] = remove_zero_decimal(result)

    else: #digits or .
        if value == ".":
            if value not in label["text"]:
                label["text"] += value

        elif value in "0123456789":
            if label["text"] == "0":
                label["text"] = value #replace 0
            else:
                label["text"] += value #append digit




# label.pack()
        #center the window
window.update() #update window with the new size dimensions
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width/2) - (window_width/2))
window_y = int((screen_height/2) - (window_height/2))

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")


# create a lable with tkinter, and customise



# pack the labele and freame very similar to plt.show() to see the result

window.mainloop()
