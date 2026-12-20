import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 中文字体设置。不写这两行，标题和坐标轴上的中文会显示成一个个方块。
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读原始数据。再新建一列「中位」= (薪资下限 + 薪资上限) / 2。
# 为什么不用薪资下限：只留下限太片面，下限很低、上限很高的岗位会被低估，中位更能代表这个岗位的实际水平。
df = pd.read_csv("jobs.csv")
df["中位"] = (df["薪资下限"] + df["薪资上限"]) / 2

# 按「经验要求」分成 4 组，每组算中位的平均值，得到图上那 4 个数：
# 1-3年 15.5 ｜ 3-5年 25.2 ｜ 5年以上 27.3 ｜ 不限 18.2
data = df.groupby("经验要求")["中位"].mean()

# data.index 是行标签（这里是 1-3年 / 3-5年 / 5年以上 / 不限），data.values 是每组的平均薪资。
# 横轴放标签、纵轴放数值，plt.bar 才不会把类别扔掉。
plt.figure(figsize=(8, 5))
plt.bar(data.index, data.values, color="#059669")
plt.title("不同经验要求的平均薪资")
plt.ylabel("平均薪资(k)")

# 在每根柱子上方标出具体数值。没有这两行，柱子照样会画出来，只是高度只能靠眼睛估。
for i, v in enumerate(data.values):
    plt.text(i, v + 0.4, str(v), ha="center")

# 自动调整边距，防止坐标轴标签或标题被图边缘裁掉。
# dpi=150 是分辨率，数字越大越清晰（图片的尺寸由上面的 figsize 决定，不是 dpi）。
plt.tight_layout()
plt.savefig("经验薪资.png", dpi=150)
print("图已保存：经验薪资.png")