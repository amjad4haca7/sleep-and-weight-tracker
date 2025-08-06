from datetime import date, datetime, timedelta
import pandas as pd
import matplotlib.pyplot as plt

class SleepEntry:
    def dataentry(self,st,wt):
        sleeptime = st
        waketime = wt

        today = date.today()
        today_str = str(today)

        sleep_dt = datetime.strptime(f"{today_str} {sleeptime}", "%Y-%m-%d %H:%M")
        wake_dt = datetime.strptime(f"{today_str} {waketime}", "%Y-%m-%d %H:%M")

        if wake_dt <= sleep_dt:
            wake_dt += timedelta(days=1)

        sleep_duration = (wake_dt - sleep_dt).total_seconds() / 3600
        sleep_duration = round(sleep_duration, 2)

        with open('data.csv', 'a') as f:
                f.write(f'Date : {today}\n')
                f.write(f'Sleep Time : {sleeptime}\n')
                f.write(f'Wake Time : {waketime}\n')
                f.write(f'Slept for : {sleep_duration} hours\n')
                f.write(f'-----------------------------------------------\n\n')

        print("Entry saved.\n")

class DataFetch:
    def plotgraph(self):
        durations = []

        with open("data.csv", "r") as f:
                lines = f.readlines()
                for line in lines:
                    if line.startswith("Slept for :"):
                        parts = line.strip().split()
                        try:
                            hours = float(parts[3])
                            durations.append(hours)
                        except:
                            pass


                categories = {
                    "<6 hrs": 0,
                    "6–8 hrs": 0,
                    ">8 hrs": 0
                }

                for d in durations:
                    if d < 6:
                        categories["<6 hrs"] += 1
                    elif d <= 8:
                        categories["6–8 hrs"] += 1
                    else:
                        categories[">8 hrs"] += 1

        
                labels = list(categories.keys())
                sizes = list(categories.values())
                colors = ['red', 'green', 'violet']
                custom_labels = ['Light Sleep (<6 hrs)', 'Good Sleep (6–8 hrs)', 'Deep Sleep (>8 hrs)']

        plt.figure(figsize=(6,6))
        plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        plt.title("Sleep Quality Distribution")
        plt.legend(custom_labels, title="Sleep Types", loc='upper right')
        plt.axis('equal')
        plt.show()

        print("Analysis Complete!\n")