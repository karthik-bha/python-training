N = int(input())
d = {}
for i in range(N):
    a = input().split()
    if a[0] == "ADD":
        if a[1] not in d:
            d[a[1]] = a[2]
            print("ADDED")
        else:
            print("EXISTS")


    if a[0] == "VIEW":
        print(f"CONTACTS: {len(d)}\n{d}")

    if a[0] == "SEARCH":
        if a[1] not in d:
            print("NOT FOUND")
        else:
            print("FOUND: ",d.get(a[1]))

    if a[0] == "UPDATE":
        if a[1] not in d:
            print("NOT FOUND")
        else:
            d[a[1]] = a[2]
            print("UPDATED")

    if a[0] == "DELETE":
        if a[1] not in d:
            print("NOT FOUND")
        else:
            d.pop(a[1])
            print("DELETED")
# trigger eval 2