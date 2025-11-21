val = [
        1000, 900, 500, 400,
        100, 90, 50, 40,
        10, 9, 5, 4,
        1
    ]
syms = [
        "M", "CM", "D", "CD",
        "C", "XC", "L", "XL",
        "X", "IX", "V", "IV",
        "I"
]
result = ""

num = 3
i = 0
while num > 0:

    for _ in range(num // val[i]):
        result += syms[i]
        num -= val[i]
    
    i += 1
print(result)