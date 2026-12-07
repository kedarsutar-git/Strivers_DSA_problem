num = 583214

# Sort digits in ascending order
ascending = int("".join(sorted(str(num))))
print(ascending)   # 123458


# Sort digits in descending order / reverse-sorted
descending = int("".join(sorted(str(num), reverse=True)))
print(descending)  # 854321


# Simply reverse the digit order (not sort)
reversed_num = int(str(num)[::-1])
print(reversed_num)  # 412385



