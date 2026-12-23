import numpy as np
import pandas as pd

file = "board_data.xlsx"
pay = pd.read_excel(file, sheet_name="Remuneration", header=1)
profile = pd.read_excel(file, sheet_name="Master Profile", header=1)

keys = ["Symbol", "Director First Name",
        "Director Middle Name", "Director Surname"]
profile = profile.drop_duplicates(keys, keep="last")

# Keep salaried records
pay["Salary"] = pd.to_numeric(pay["Salary (Rs.Lacs)"], errors="coerce")
pay = pay[pay["Salary"] > 0]

df = pay.merge(profile, on=keys, how="left", validate="many_to_one")

# Encode inputs
df["Is_Female"] = df["Gender"].map({"F": 1, "M": 0})
df["Is_Independent"] = df["Independent (Yes/No)"].map({"YES": 1, "NO": 0})

dob = pd.to_datetime(df["Date of Birth"], format="%d-%b-%Y", errors="coerce")
df["Birth_Year"] = dob.dt.year
df["Birth_Month"] = dob.dt.month
df["Birth_Day"] = dob.dt.day

features = ["Is_Female", "Is_Independent",
            "Birth_Year", "Birth_Month", "Birth_Day"]
df = df.dropna(subset=features + ["Salary"])
df["Log_Salary"] = np.log1p(df["Salary"])

print(df.shape)
print(df[features + ["Salary"]].describe())
df[features + ["Salary", "Log_Salary"]].to_csv("clean_salary.csv", index=False)