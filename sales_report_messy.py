# sales report
import csv
f = open("C:/Users/ali_3/OneDrive/Desktop/python/project 1/learning-python/sales.csv")
r = csv.reader(f)
next(r)
data = []
for row in r:
    data.append(row)

total = 0
for row in data:
    total = total + float(row[4])
print("total sales: " + str(total))

# sales by branch
b = {}
for row in data:
    if row[1] in b:
        b[row[1]] = b[row[1]] + float(row[4])
    else:
        b[row[1]] = float(row[4])
for k in b:
    print(k + ": " + str(b[k]))

# best salesperson
s = {}
for row in data:
    if row[2] in s:
        s[row[2]] = s[row[2]] + float(row[4])
    else:
        s[row[2]] = float(row[4])
best = ""
best_val = 0
for k in s:
    if s[k] > best_val:
        best = k
        best_val = s[k]
print("best: " + best + " with " + str(best_val))

# average sale
print("average sale: " + str(total / len(data)))

# products sold count
p = {}
for row in data:
    if row[3] in p:
        p[row[3]] += 1
    else:
        p[row[3]] = 1
print(p)
f.close()
