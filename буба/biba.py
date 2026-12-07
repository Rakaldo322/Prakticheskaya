# Первая практическая

users = [
{"name": "Alice", "age": 25, "email": "alice@example.com"},
{"name": "Bob", "age": 17},
{"name": "Charlie", "age": 30, "email": "charlie@example.com"},
{"name": "David", "email": "david@example.com"}
]

adults = [u["name"] for u in users if u.get("age", 0) >= 18 and u.get("email")]

print("\n--Первая--\n")
print(adults)

# Вторая практическая

class CycleList:
    def __init__(self, data):
        self.data = list(data)

    def __getitem__(self, index):
        if not self.data:
            raise IndexError("CycleList is empty")
        
        if isinstance(index, slice):
            return self.data[index]
        
        return self.data[index % len(self.data)]

    def __len__(self):
        return len(self.data)

    def __iter__(self):
        return iter(self.data)

    def __str__(self):
        return str(self.data)

    def __repr__(self):
        return f"CycleList({self.data!r})"



cl = CycleList([1, 2, 3])

print("\n--Вторая--\n")
print(cl[0])  # 1
print(cl[3])  # 1
print(cl[5])  # 3
print(cl[-1]) # 3
print(len(cl))  # 3
print(cl)       # [1, 2, 3]
print(list(cl)) # [1, 2, 3]

# Третья практическая

import time
from functools import wraps

def retry(max_attempts=3, delay=1):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"{attempt}я ошибка") #Добавил принт для наглядности
                    last_exception = e
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise last_exception
        return wrapper
    return decorator


## Проверка декоратора
import random

@retry(max_attempts=3, delay=1)
def random_function():
    """Какая то функция"""
    r = random.random()
    if r < 0.7:
        raise ValueError("Ошибка!")
    return r


print("\n--Третья--\n")
print(random_function.__name__)   # random_function
print(random_function.__doc__)    # Какая то функция

for i in range(10):
    print(random_function())