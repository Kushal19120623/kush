#iterator and generator
kushal=[1,2,3,4,5]
it=iter(kushal)
print(next(it))
print(next(it))
print(next(it))
print(next(it))
print(next(it))


def mygen():
    yield 1
    yield 2
    yield 3
    yield 4
    yield 5

gen=mygen()
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
print(next(gen))
