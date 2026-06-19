import pandas as pd
from pandas import DataFrame
from warnings import filterwarnings

filterwarnings(action="ignore")

file_path = 'datasets/transaction_data.csv'
df = pd.read_csv(file_path)

def transformer(df: pd.DataFrame) -> DataFrame | None:
    df.drop_duplicates(inplace=True)
    df["Device Used"].replace({"Deskto": "Desktop", "Mobil": "Mobile"}, inplace=True)
    df["Transaction Status"].replace({"Faile": "Failed", "Succes": "Success"}, inplace=True)
    df["Timestamp"] = pd.to_datetime(df["Timestamp"])
    df.insert(7, "Transaction Date", df["Timestamp"].dt.date)
    df.insert(8, "Transaction Time", df["Timestamp"].dt.time)
    df.insert(9, "Transaction Month", df["Timestamp"].dt.month)
    df.replace({"Transaction Month": {1: "January", 2: "February", 3: "March", 4: "April", 5: "May", 6: "June",
                                      7: "July", 8: "August", 9: "September", 10: "October", 11: "November",
                                      12: "December"}}, inplace=True)

    for i in range(df.shape[0]):
        for r in (("N", ""), ("W", "")):
            df["Geolocation (Latitude/Longitude)"].iloc[i] = df["Geolocation (Latitude/Longitude)"].iloc[
                i].replace(*r)
    df.insert(12, "longitude",
              [float(df["Geolocation (Latitude/Longitude)"][i].split()[0]) for i in range(df.shape[0])])
    df.insert(13, "latitude",
              [float(df["Geolocation (Latitude/Longitude)"][i].split()[-1]) for i in range(df.shape[0])])
    df["Transaction Date"] = pd.to_datetime(df["Transaction Date"])
    return df
data = transformer(df)
data.to_csv("datasets/Clean_data_two.csv", index=False)