# ===== 第 1 关：看数据长什么样（12/16）=====
import pandas as pd
df=pd.read_csv("jobs.csv")
print(df.shape)
print(df.columns)
print(df.head())
print(df.shape[0])
# ===== 第 2 关：数一数（12/17）=====
a=df[df["SQL"]==1]
print(a.shape[0])
b=df[df["Python"]==1]
c=df[df["学历要求"]=="本科"]
d=df[df["经验要求"]=="不限"]
print(b.shape[0])
print(c.shape[0])
print(d.shape[0])
# ===== 第 3 关：算一算（12/17）=====
df["中位"]=(df["薪资下限"]+df["薪资上限"])/2
print(df["中位"].mean())
print(df["中位"].median())
e=df.sort_values("薪资上限",ascending=False)
print(e.head(1)["公司"])
# ===== 第 4 关：筛选 + 排序（12/18）=====
f=df[df["薪资下限"]>=20]
print(f["公司"])
g=df.sort_values("中位")
print(g.head(3)[["公司","中位"]])
h=df[df["公司规模"]=="10000以上"]
print(h[["公司","薪资上限"]])
print(len(h))
# ===== 第 5 关：分组（12/19）=====
i=df.groupby("学历要求")
print(i.size())
j=df.groupby("公司规模")["中位"].mean()
print(j.round(1))
k=df.groupby("经验要求")["中位"].max()
print(k.round(1))