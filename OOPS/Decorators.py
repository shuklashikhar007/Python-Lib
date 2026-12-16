def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before function call")

        result = func(*args, **kwargs)

        print("After function call")
        return result

    return wrapper


@my_decorator
def add(a, b):
    print("Adding numbers")
    return a + b


ans = add(10, 20)
print(ans)