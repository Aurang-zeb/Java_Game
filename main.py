import tkinter as tk
from tkinter import messagebox
import json
import sqlite3  
import database

class QuizApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Adaptive Quiz App")
        self.root.geometry("500x400")
        
        # Load questions
        with open('question.json') as f:
          self.questions = json.load(f)
        self.current_user = None
        self.show_login_screen()
    
    def show_login_screen(self):
        # Clear the window basically remove all elements from window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Login widgets
        tk.Label(self.root, text="Username:").pack()
        #Input box will create
        self.username_entry = tk.Entry(self.root)
        #place it on default postion at tkinter window
        self.username_entry.pack()
        #create label for password box
        tk.Label(self.root, text="Password:").pack()
        #create input field for password
        self.password_entry = tk.Entry(self.root, show="*")
        #postion it after previous element because pack stack it verticaly
        self.password_entry.pack()
        
        tk.Button(self.root, text="Login Please", command=self.login).pack()
        tk.Button(self.root, text="Register Please", command=self.register).pack()
    
    def login(self):
        # Very simple login - in real app, add password hashing
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        conn = sqlite3.connect('quiz_users.db')
        c = conn.cursor()
        c.execute("SELECT id FROM users WHERE username=? AND password=?", (username, password))
        user = c.fetchone()
        conn.close()
        
        if not username or not password:
              messagebox.showerror("Error", "Username and password cannot be empty")
        else:
            self.current_user = user[0]
            self.show_quiz_screen()
          
    
    def register(self):
        # Similar to login but creates new user
        username = self.username_entry.get()
        password = self.password_entry.get()
        if not username or not password:
              messagebox.showerror("Error", "Must Enter valid name and password")
        try:
            conn = sqlite3.connect('quiz_users.db')
            c = conn.cursor()
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", "Registration successful!")
        except:
            messagebox.showerror("Error", "Username already exists")
    
    def show_quiz_screen(self):
        # Clear the window
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Simple quiz interface
        tk.Label(self.root, text="Select a category:").pack()
        
        for category in self.questions.keys():
            tk.Button(self.root, text=category, 
                     command=lambda c=category: self.start_quiz(c)).pack()
    
    def start_quiz(self, category):
        # This is where you'll show questions
        messagebox.showinfo("Quiz", f"Starting {category} quiz!")
        # You'll need to implement the actual quiz logic here

if __name__ == "__main__":
    root = tk.Tk()
    app = QuizApp(root)
    root.mainloop()

