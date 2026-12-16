class Pizza:
    def __init__(self):
        self.size = "Medium"
        self.toppings = []

    def __str__(self):
        items = ", ".join(self.toppings) if self.toppings else "plain cheese"
        return f"{self.size} pizza with {items}"


class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def set_size(self, size):
        self.pizza.size = size
        return self  # Returns the builder itself to enable chaining

    def add_topping(self, topping):
        self.pizza.toppings.append(topping)
        return self

    def build(self):
        return self.pizza


my_pizza = (
    PizzaBuilder()
    .set_size("Large")
    .add_topping("Mushrooms")
    .add_topping("Olives")
    .build()
)

print(my_pizza)  # Large pizza with Mushrooms, Olives