from tkinter import *
from translate import Translator

def trans():
    T = Translator(to_lang=Input_2.get())
    Out = (T.translate(Input_1.get()))
    Output.set(Out)


pop = Tk()
pop.wm_title("translator")
Label(pop, image=img)
Label(pop, font="arial 15 bold", text="Language Translator").place(x=100, y=10)
pop.geometry("400x250")
Input_1 = StringVar()
Input_2 = StringVar()
Output = StringVar()
Label(pop, font="arial 12 bold", text="data :").place(x=40, y=60)
Entry(pop, font="arial 10", textvariable=Input_1, bg="Ghost White").place(x=150, y=60)
Label(pop, font="arial 12 bold", text="language :").place(x=40, y=100)
Entry(pop, font="arial 10", textvariable=Input_2, bg="Ghost White").place(x=150, y=100)
Button(pop, font="arial 10", text="Click to Translate", command=trans, bg="sky blue", activebackground="yellow", padx=16.3).place(x=100, y=140)
Label(pop, font="arial 12 bold", text="translation :").place(x=40, y=200)
Entry(pop, font="arial 10", textvariable=Output, bg="Ghost White").place(x=150, y=200)
pop.mainloop()
