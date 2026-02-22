def caching_fibonacci():
    # Дадаю пустий список
    cache = {}

    def fibonacci(n):
        # Базові якщо менше 0 або 1
        if n <= 0:
            return 0
        if n == 1:
            return 1

        # Перевіряю чи є щось в кєш
        if n in cache:
            return cache[n]

        # якщо немає в кєш
        cache[n] = fibonacci(n - 1) + fibonacci(n - 2)
        return cache[n]

    # Повертаю функцію
    return fibonacci


# Приклад
fib = caching_fibonacci()

print(fib(10))  # 55
print(fib(15))  # 610