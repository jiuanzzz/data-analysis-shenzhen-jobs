import csv

with open("jobs.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(len(rows))
for r in rows:
    print(r["公司"], "|", r["公司规模"], "|", r["薪资下限"], "-", r["薪资上限"], "K")
sql_count=0
for r in rows:
    if r["SQL"] == "1":
        sql_count = sql_count + 1

print("要 SQL 的岗位:", sql_count, "个 / 共", len(rows), "条")
for skill in ["Python", "SQL", "Excel", "BI工具", "统计学", "机器学习"]:
    n = 0
    for r in rows:
        if r[skill] == "1":
            n = n + 1
    print(skill, n, "个")
total=0
for r in rows:
    mid=((int(r["薪资上限"])+int(r["薪资下限"]))/2)
    total=total+mid
    avg=round(total/len(rows),1)
print("平均薪资：",avg,"k")
mids=[]
for r in rows:
    mids.append((int(r["薪资下限"]) + int(r["薪资上限"])) / 2)
mids.sort()
print(mids)
low = 0
mid_count = 0
high = 0

for r in rows:
    m = (int(r["薪资下限"]) + int(r["薪资上限"])) / 2
    if m < 10:
        low = low + 1
    elif m < 20:
        mid_count = mid_count + 1
    else:
        high = high + 1

print("10K以下:", low)
print("10-20K:", mid_count)
print("20K以上:", high)
n = len(mids)
if n % 2 == 1:
    med = mids[n // 2]
else:
    med = (mids[n // 2 - 1] + mids[n // 2]) / 2

print("中位数:", med)