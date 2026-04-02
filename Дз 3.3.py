lis = [1,2,3,4,5]
size = len(lis)
pp = (size + 1) // 2
firstpart = lis[:pp]
secondpart = lis[pp:]
result = [firstpart, secondpart]
print(result)