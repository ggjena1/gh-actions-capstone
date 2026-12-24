def add(a, b):
	return a + b

def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed.")
    return a / b

if __name__ == "__main__":
    print("Sample Python Application")
    print(f"10 + 5 = {add(10, 5)}")
    print(f"10 / 5 = {divide(10, 5)}")