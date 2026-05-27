from tkinter import *

window = Tk()

window.title("Getting Started with Widgets")
window.geometry("400x300")
window.config(bg="lightblue")

def calculate():
    num1 = int(entry1.get())
    num2 = int(entry2.get())

    product = num1 * num2

    result_box.delete("1.0", END)
    result_box.insert(END, product)

label1 = Label(
    window,
    text="This application calculates the product of two numbers",
    bg="lightblue",
    font=("Arial", 10))

label1.pack(pady=10)

label2 = Label(
    window,
    text="Enter First Number",
    bg="lightblue")

label2.pack()

entry1 = Entry(window)
entry1.pack()

label3 = Label(
    window,
    text="Enter Second Number",
    bg="lightblue")


label3.pack()

entry2 = Entry(window)
entry2.pack()

button = Button(
    window,
    text="Calculate Product",
    command=calculate,
    bg="yellow")


button.pack(pady=10)

result_box = Text(window, height=2, width=20)
result_box.pack()

window.mainloop()