import matplotlib.pyplot as plt
from datetime import date
import pandas as pd
import os

class WeightEntry:
    # def __init__(self,we):
    #     self.weight=we
    #     self.today=date.today()
    #     self.today_str=str(self.today)

    def fileentry(self,we):
        self.weight=we
        self.today=date.today()
        self.today_str=str(self.today)
        self.a = [[self.today_str, self.weight]]
        self.b = pd.DataFrame(self.a, columns=['Date', 'Weight'])
        file_exists = os.path.exists("weight.csv")
        
        if file_exists:
            exist = pd.read_csv('weight.csv')
            if self.today_str in exist['Date'].values:
                print("Entry for today already exists. Duplicate not saved.\n")
            else:
                self.b.to_csv("weight.csv", mode='a', header=False, index=False)
                print("Entry saved.\n")
        else:
            self.b.to_csv("weight.csv", mode='a', header=True, index=False)
            print("Entry saved.\n")
    
class WDataFetch():
    def plot(self): 
        self.df = pd.read_csv("weight.csv")
        # df["Date"] = pd.to_datetime(df["Date"])
        plt.plot(self.df["Date"], self.df["Weight"], marker='o', linestyle='-')

        plt.xlabel("Date")
        plt.ylabel("Weight (kg)")
        plt.title("Weight Progress Over Time")
        plt.grid(True)
        plt.xticks(rotation=45)
        plt.tight_layout()
        plt.show()            

# ob=WeightEntry(69.5)
# ob.fileentry()


