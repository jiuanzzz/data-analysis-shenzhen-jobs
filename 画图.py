import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# 中文字体设置。不写这两行，标题和坐标轴上的中文会显示成一个个方块。
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei"]
plt.rcParams["axes.unicode_minus"] = False

# 读原始数据。
df = pd.read_csv("jobs.csv")

# 要统计的 6 个技能。这 6 列在表里都是 0/1 编码：1 表示 JD 里提到了这项技能。
skills = ["SQL", "Python", "Excel", "BI工具", "统计学", "机器学习"]

# 逐个技能数有多少条岗位要求它。写成循环，是因为 6 个技能如果一个个写，就要重复 6 遍同样的代码。
counts = []
for s in skills:
    counts.append(df[s].sum())

# 画柱状图：横轴是 6 个技能名，纵轴是要求该技能的岗位数。
plt.figure(figsize=(8, 5))
plt.bar(skills, counts, color="#4f46e5")
plt.title("深圳数据分析岗技能要求(30 条样本)")
plt.ylabel("岗位数量")

# 在每根柱子上方标出具体数值。没有这两行，柱子照样会画出来，只是高度只能靠眼睛估。
for i, v in enumerate(counts):
    plt.text(i, v + 0.4, str(v), ha="center")

# 自动调整边距，防止坐标轴标签或标题被图边缘裁掉。
# dpi=150 是分辨率，数字越大越清晰（图片的尺寸由上面的 figsize 决定，不是 dpi）。
plt.tight_layout()
plt.savefig("技能要求.png", dpi=150)
print("图已保存：技能要求.png")