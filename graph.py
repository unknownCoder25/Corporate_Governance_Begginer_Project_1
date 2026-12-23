import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import calendar


df = pd.read_csv("clean_salary.csv")
print(df.shape)

# 1. Salary before and after log
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
sns.histplot(df["Salary"], bins=50, ax=ax[0])
sns.histplot(df["Log_Salary"], bins=40, ax=ax[1])
ax[0].set_title("Salary (Rs. Lacs)")
ax[1].set_title("Log Salary")
plt.tight_layout()
plt.savefig("salary_distribution.png", dpi=150)
plt.show()

# 2. Salary by gender and independence
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
sns.boxplot(data=df, x="Is_Female", y="Log_Salary", ax=ax[0])
sns.boxplot(data=df, x="Is_Independent", y="Log_Salary", ax=ax[1])
ax[0].set_title("0 = Male, 1 = Female")
ax[1].set_title("0 = Not independent, 1 = Independent")
plt.tight_layout()
plt.savefig("salary_by_group.png", dpi=150)
plt.show()

# 3. Salary against date of birth parts
fig, ax = plt.subplots(1, 3, figsize=(15, 4))
for a, col in zip(ax, ["Birth_Year", "Birth_Month", "Birth_Day"]):
    sns.scatterplot(data=df, x=col, y="Log_Salary", s=10, alpha=0.4, ax=a)
    a.set_title(col)
plt.tight_layout()
plt.savefig("salary_vs_birth.png", dpi=150)
plt.show()

# 4. Correlation heatmap
cols = ["Log_Salary", "Is_Female", "Is_Independent",
        "Birth_Year", "Birth_Month", "Birth_Day"]
plt.figure(figsize=(7, 5))
sns.heatmap(df[cols].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0)
plt.tight_layout()
plt.savefig("correlation.png", dpi=150)
plt.show()


monthly = df.groupby("Birth_Month")["Salary"].agg(["mean", "median", "count"])
monthly.index = [calendar.month_abbr[int(m)] for m in monthly.index]
print(monthly.round(2))

plt.figure(figsize=(10, 5))
ax = sns.barplot(x=monthly.index, y=monthly["mean"], color="steelblue")
ax.bar_label(ax.containers[0], fmt="%.0f")
plt.title("Average Salary by Birth Month")
plt.xlabel("Birth Month")
plt.ylabel("Average Salary (Rs. Lacs)")
plt.tight_layout()
plt.savefig("salary_by_month.png", dpi=150)
plt.show()