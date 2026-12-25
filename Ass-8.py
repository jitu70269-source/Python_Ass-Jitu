def my_generator():
    yield 10
    yield 20
    yield 30
    yield 40
    yield 50

for value in my_generator():
    print(value)