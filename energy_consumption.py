#importing libraries
import tkinter as tk
from tkinter import messagebox
import numpy as np
import pandas as pd

#Energy tracker Class
class EnergyTracker:
    def __init__(self,file="data_csv"):
        self.file = file
        try:
            self.df = pd.read_csv(self.file) 
        except FileNotFoundError:
            self.df = pd.DataFrame(columns = ["kwh"])
    
    def add_usage(self,kwh):
        new_row = pd.DataFrame({"kwh":[kwh]})
        self.df = pd.concat([self.df,new_row],ignore_index= True)
        self.df.to_csv(self.file,index = False)

    def total_usage(self):
        values = self.df["kwh"].to_numpy()
        return np.sum(values)

    def average_usage(self):
        values = self.df["kwh"].to_numpy()
        return np.mean(values)
    
    def last_7_days_usage(self):
        values = self.df["kwh"].to_numpy()
        return np.sum(values[-7:])
    
    def check_high_usage(self,limit=15):
        if self.df["kwh"].iloc[-1] > limit:
            return True
        return False
    
#GUI tkinter interface
class EnergyApp:
    def __init__(self,root):
        self.tracker = EnergyTracker()
        self.root = root
        self.root.title("Energy Consumption Tracker")
        self.root.geometry("400x300")

        self.label = tk.Label(root,text="Enter today's usage (kWh): ")
        self.label.pack(pady=10)

        
        self.entry = tk.Entry(root)
        self.entry.pack(pady=5)

        self.button = tk.Button(root,text="Add usage",command=self.add_usage)
        self.button.pack(pady=10)

        self.stats_text = tk.Text(root,height=10,width=50)
        self.stats_text.pack(pady=10)

        self.show_stats()

    def add_usage(self):
        try:
            kwh = float(self.entry.get())
        except ValueError:
            messagebox.showerror("Error","Please enter a valid number")
            return
        
        self.tracker.add_usage(kwh)
        self.entry.delete(0,tk.END)
        self.show_stats()

        if self.tracker.check_high_usage():
            messagebox.showwarning("Warning","High energy usage today!")
        
    def show_stats(self):
        self.stats_text.delete(1.0,tk.END)
        self.stats_text.insert(tk.END,"Stats\n")
        self.stats_text.insert(tk.END,f"Total usage: {self.tracker.total_usage()}kWh\n")
        self.stats_text.insert(tk.END,f"Average daily usage: {round(self.tracker.average_usage(),2)} kWh\n")
        self.stats_text.insert(tk.END,f"Last 7 days usage:  {self.tracker.last_7_days_usage()} kWh\n")


    #Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = EnergyApp(root)
    root.mainloop()
        

    
        
        

