from collections import Counter

filename = "example1.txt"
# filename = "example2.txt"
filename = "input.txt"

lines = None
with open(filename, "r") as f:
    lines = f.readlines()

counts = Counter(int(x.strip()) for x in lines)
x, y, z = counts.most_common(3)

print(x[0] * y[0] * z[0])

least_common = counts.most_common(len(counts))
print(least_common[-1][0] * least_common[-2][0] * least_common[-3][0])
