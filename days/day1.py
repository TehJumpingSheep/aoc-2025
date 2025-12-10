# part 1

import re

with open('inputs/day1.txt') as file:
    lines = [line.rstrip() for line in file]

password = 0
current = 50
for line in lines:
    value = int(re.search("\d+", line)[0])
    temp = current
    if line[0] == 'L':
        current -= value
        current %= 100
    else:
        current += value
        current %= 100

    if current == 0:
        password += 1

print('part 1 ', password)

# part 2