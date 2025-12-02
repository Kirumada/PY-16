def test(st):
    result={}
    for item in st:
        result[item[0]]=item[1:]
    return result

students=[[1, 'Jack','VII'], [2,'Mike', 'VII'], [3, 'Lucas','VIII'], [4,'Dustin', 'VIII'], [5,'Will','VIII']]    

print("/nOriginal list of lists:")
print(students)
print("/nConverted list of dictionary:")
print(test(students))
