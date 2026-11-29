def greet(name):
    print("Hello", name, "welcome to AI learning!")

greet("Yashwanth")
greet("Priya")
greet("Arun")


def ai_cost(input_tokens, output_tokens):
    cost = (input_tokens * 0.30 + output_tokens * 2.50) / 1000000
    return cost

one = ai_cost(49, 35)
print("Cost for 1 call:", one)
print("Cost for 10,000 calls:", one * 10000)