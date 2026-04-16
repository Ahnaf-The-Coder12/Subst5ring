s = input("Enter string: ")
n = len(s)

for i in range(1, 1 << n):
    res = ""
    for j in range(n):
        if (i >> j) & 1:
            res += s[j]
    print(res)