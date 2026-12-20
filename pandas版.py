import pandas as pd

df = pd.read_csv("jobs.csv")

print("形状:", df.shape)
print(df.head())
print("SQL:", df["SQL"].sum())
print("Python:", df["Python"].sum())

df["中位"] = (df["薪资下限"] + df["薪资上限"]) / 2
print("中位数:", df["中位"].median())
print("平均数:", round(df["中位"].mean(), 1))
SQL_jobs = df[df["SQL"] == 1]
print("要求SQL的岗位",len(SQL_jobs))
print(SQL_jobs[["职位名称","公司","中位"]].head())
entry = df[df["经验要求"] == "不限"]
print("不限经验:", len(entry))
print(entry[["职位名称", "公司", "中位", "薪资上限"]])
print(df.groupby("经验要求")["中位"].mean().round(1))
print(df.groupby("公司规模")["中位"].mean().round(1))