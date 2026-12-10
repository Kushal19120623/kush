#mapping 
nums=[1,2,3,4,5]
res=map(lambda x:x**2,nums)
print(list(res))

#filter
nums=[1,2,3,4,5]
res=filter(lambda x:x%2==0,nums)
print(list(res))

#reduce
from functools import reduce
nums=[1,2,3,4,5]    
res=reduce(lambda x,y:x+y,nums)
print(res)

cart=[
    {"name":"laptop","price":10000,"quantity":1},
    {"name":"mouse","price":500,"quantity":2},
    {"name":"keyboard","price":1000,"quantity":1},
    {"name":"monitor","price":5000,"quantity":1}

]
k=list(map(lambda x: x["name"] + ": " + str(x["price"]), cart))