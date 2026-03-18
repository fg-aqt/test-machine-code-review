# This is intentionally bad code that should fail review:
def calculate_total(order):
    # no type checks, mutates input, magic numbers, poor naming
    for i in range(len(order)):
        order[i] = order[i] * 1.08  # hidden tax rate
    return sum(order) + 10  # invisible fee

data = [100, "200", None]
print(calculate_total(data))

# No tests, no docstrings, no error handling, and side effects in helper.