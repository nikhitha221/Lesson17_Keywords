for i in range(31):
    if i % 20 == 0:
        print("twist")
    elif i % 15 == 0:
        pass
    elif i % 10 == 0:
        print("buzz")
    elif i % 5 == 0:
        print("fizz")
    elif i % 3 == 0:
        print("pop")
    else:
        print(i)