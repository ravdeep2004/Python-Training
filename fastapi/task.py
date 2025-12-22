import pandas as pd
import requests

url = "https://69465581ed253f51719dd78e.mockapi.io/get-students/students_data"

data = requests.get(url).json()
df = pd.DataFrame(data)

df["createdAt"] = pd.to_datetime(df["createdAt"])
df["joining_date"] = pd.to_datetime(df["joining_date"])


df["created_before_joining"] = df["createdAt"] < df["joining_date"]

grouped = df.groupby("created_before_joining")

if True in grouped.groups:
    print("Valid students:")
    print(grouped.get_group(True).shape)
else:
    print("No valid students found")

if False in grouped.groups:
    print("Invalid students:")
    print(grouped.get_group(False).shape)

