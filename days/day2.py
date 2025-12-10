# part 1

with open('inputs/day2.txt') as file:
    lines = [line.rstrip() for line in file]

ranges = lines[0].split(',')
total = 0

for range_str in ranges:
    first = int(range_str.split('-')[0])
    second = int(range_str.split('-')[1])
    min_value = 0
    if(first < second):
        min_value = first
    else:
        min_value = second
    
    for i in range (first, second + 1):
        i = str(i)
        firstpart, secondpart = i[:len(i)//2], i[len(i)//2:]
        if(firstpart == secondpart):
            print('yay')
            print(i)
            total += int(i)

print(total)

# part 2 // not done

with open('inputs/day2example.txt') as file:
    lines = [line.rstrip() for line in file]

ranges = lines[0].split(',')
total = 0

for range_str in ranges:
    first = int(range_str.split('-')[0])
    second = int(range_str.split('-')[1])
    min_value = 0
    if(first < second):
        min_value = first
    else:
        min_value = second
    
    for i in range (first, second + 1):
        i = str(i)
        firstpart, secondpart = i[:len(i)//2], i[len(i)//2:]
        if(firstpart == secondpart):
            print('yay')
            print(i)
            total += int(i)

print(total)
