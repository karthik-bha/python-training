N = int(input())
a = []
for i in range(N):
    num = int(input())
    if num == 0:
        print("Expense should not be 0")
        break
    a.append(num)
sum = 0
for i in range(len(a)):
    sum += a[i]
print("TOTAL:", sum)
print(f"AVERAGE: {sum/N:.3f}")
max = 0
for i in range(len(a)):
    if a[i] > max:
        max = a[i]
print("HIGHEST: ", max)
