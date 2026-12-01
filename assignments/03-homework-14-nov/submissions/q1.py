N = int(input())
a = []
for i in range(N):
    num = int(input())
    a.append(num)
sum = 0
for i in range(len(a)):
    sum += a[i]
print("TOTAL:", sum)
print(f"AVERAGE: {sum/N:.2f}")
max = 0
for i in range(len(a)):
    if a[i] > max:
        max = a[i]
print("HIGHEST: ", max)
