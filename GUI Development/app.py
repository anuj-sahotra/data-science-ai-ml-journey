from tkinter import *
from mydb import Database
from tkinter import messagebox

class NLPApp:
    
    def __init__(self):
        
        # create an object
        self.dbo = Database()
        
        ## login ka gui load karna
        self.root = Tk()  # GUI bnaya
        self.root.title("NLPApp")
        self.root.iconbitmap('favicon.ico')
        self.root.geometry("350x600")
        self.root.configure(bg='white')
        
        self.login_gui()
        self.root.mainloop() # GUI ko screen pe rkha
        
    def login_gui(self):
        
        self.clear()
        
        heading = Label(self.root, text="NLPApp", bg='white', fg='red')
        heading.pack()
        heading.configure(font=('verdana', 24, 'bold'))
        
        label1 = Label(self.root, text="Enter E-mail")
        label1.pack(pady=(10,10))
        
        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(5,10), ipady=4)
        
        label2 = Label(self.root, text="Enter Password")
        label2.pack(pady=(10,10))
                
        self.password_input = Entry(self.root, width=50)
        self.password_input.pack(pady=(5,10), ipady=4)
        
        login_btn = Button(self.root, text="Login", width=30, height=2, command=self.perform_login)
        login_btn.pack(pady=(7, 7))
        
        label3 = Label(self.root, text="Not a member?")
        label3.pack(pady=(20,10))
        
        redirect_btn = Button(self.root, text="Register Now", command=self.register_gui)
        redirect_btn.pack(pady=(7, 7))
        
    def register_gui(self):
        # Create the existing gui
        self.clear()

        heading = Label(self.root, text="NLPApp", bg='white', fg='red')
        heading.pack()
        heading.configure(font=('verdana', 24, 'bold'))
                        
        label0 = Label(self.root, text="Enter Name")
        label0.pack(pady=(10,10))                
        self.name_input = Entry(self.root, width=50)
        self.name_input.pack(pady=(5,10), ipady=4)

        label1 = Label(self.root, text="Enter E-mail")
        label1.pack(pady=(10,10))
        
        self.email_input = Entry(self.root, width=50)
        self.email_input.pack(pady=(5,10), ipady=4)

                        
        label2 = Label(self.root, text="Enter Password")
        label2.pack(pady=(10,10))
                                
        self.password_input = Entry(self.root, width=50, show='*')
        self.password_input.pack(pady=(5,10), ipady=4)
                        
        register_btn = Button(self.root, text="Register", width=30, height=2, command = self.perform_registration)
        register_btn.pack(pady=(7, 7))
                        
        label3 = Label(self.root, text="Already a member")
        label3.pack(pady=(20,10))
                        
        redirect_btn = Button(self.root, text="Login Now", command=self.login_gui)
        redirect_btn.pack(pady=(7, 7))
                        
        
    def clear(self):
        for i in self.root.pack_slaves():
            i.destroy()
                
    def perform_registration(self):
        name = self.name_input.get()
        email = self.email_input.get()
        password = self.password_input.get()

        response = self.dbo.add_data(name, email, password)
        
        if response:
            messagebox.showinfo('Success', 'Registration successful, you can login now!!')
        else:
            messagebox.showerror('Error', 'Email already exist')
            
    def perform_login(self):
        
        email = self.email_input.get()
        password = self.password_input.get()
        
        response = self.dbo.search(email, password)
        if response:
            messagebox.showinfo('Success', 'Login Successful')
            
            self.home_gui()
            
        else:
            messagebox.showerror('Error', 'Incorrect e-mail/password')
        
    def home_gui(self):
        
        self.clear()
        
        heading = Label(self.root, text="NLPApp", bg='white', fg='red')
        heading.pack(pady=(30, 30))
        heading.configure(font=('verdana', 24, 'bold'))
        
        sentiment_btn = Button(self.root, text="Sentiment Analysis", width=30, height=4, command = self.sentiment_gui)
        sentiment_btn.pack(pady=(7, 7))
        
        ner_btn = Button(self.root, text="Name Entity Prediction", width=30, height=2, command = self.perform_registration)
        ner_btn.pack(pady=(7, 7))
        
        emotion_btn = Button(self.root, text="Emotion Predicition", width=30, height=2, command = self.perform_registration)
        emotion_btn.pack(pady=(7, 7))
        
        logout_btn = Button(self.root, text="Logout", command=self.login_gui)
        logout_btn.pack(pady=(7, 7))
         
    def sentiment_gui(self):
        
        self.clear() 
        
        heading = Label(self.root, text="NLPApp", bg='white', fg='red')
        heading.pack(pady=(30, 20))
        heading.configure(font=('verdana', 24, 'bold'))
        
        heading2 = Label(self.root, text="Sentiment Analysis", bg='white', fg='Black')
        heading2.pack(pady=(10, 20))
        heading2.configure(font=('verdana', 24))
        
        label1= Label(self.root, text='Enter the text')
        label1.pack(pady=(10, 10))
        
        self.sentiment_input = Entry(self.root, width=50)
        self.sentiment_input.pack(pady=(5,10), ipady=4)
                
        sentiment_btn = Button(self.root, text='Analyse Sentiment', command=self.do_sentiment_analysis)
        sentiment_btn.pack(pady=(10, 10))
        
        self.sentiment_result = Label(self.root, text = '', fg='black')
        self.sentiment_result.pack(pady=(10, 10))
        self.sentiment_result.configure(font=('verdana', 16 , 'italic'))
        
        goback_btn = Button(self.root, text='Go back', command=self.home_gui)
        goback_btn.pack(pady=(6,6))
        
    def do_sentiment_analysis(self):
        
        text = self.sentiment_input.get()
        result = "See you Later"
        print(result)
        
        self.sentiment_result['text'] = result
    
nlp = NLPApp()