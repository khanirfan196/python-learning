
class Chef:

    def cook_food(self):
        return "Chef is preparing your order"


class Order: 

    def __init__(self, dish, quantity, price):
        self.dish = dish 
        self.quantity = quantity 
        self.price = price
        self.chef = Chef() 

    def __str__(self):
        return f"Your order of {self.dish} of quanity {self.quantity} is confirmed. Total amount: {self.price}. {self.chef.cook_food()}"


if __name__ == "__main__":

    order = Order("biryani", "regular", 20)

    print(order)

    


