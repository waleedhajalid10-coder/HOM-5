from tkinter import*

mw=Tk()
mw.title('waleed')
mw.geometry('500x300')

Label(mw, text="MY APP             ", font=("Arial", 30),fg="white",bg="black").place(x=0)


name=Label(mw,text='name:')
name.place(x=50,y=70)
n1=Entry(mw)
n1.place(x=130,y=70)

Email=Label(mw,text='Email:')
Email.place(x=50,y=100)
E1=Entry(mw)
E1.place(x=130,y=100)

password=Label(mw,text='Password:')
password.place(x=50,y=130)
n2=Entry(mw,show="*")    #عدم اظهار كلمة المرور#
n2.place(x=130,y=130)


















mw.mainloop()