
# Remove even element in list


l=[1,3,5,4,2,8,6]
def even(l):
    odds = []
    
    for num in l:
        if num % 2 != 0:
            odds.append(num)
    
    return odds

print(even(l))