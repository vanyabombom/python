def process_data(*args, **kwargs):
    if "name" in kwargs:
        print(f"Hello, {kwargs['name']}")

    total = sum(x for x in args if type(x) in (int, float))

    print(f"Сума чисел: {total}")
    return total


print("1")
process_data(10, "рядок", 5.5, [1, 2], 4, name="name1")

print("\n2")
process_data(1, 2, "hello", 3, None, is_admin=True)

print("\n3")
process_data("a", "b", "c", name="name2")
