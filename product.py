class Product:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock
        self.sales_history = []
    def sell(self, quantity):
        if quantity <= 0:
            print("Sale quantity must be greater than zero.")
        elif self.stock >= quantity:
            self.stock -= quantity
            self.sales_history.append(quantity)
            print(f"Sold {quantity} unit(s) of {self.name}.")
        else:
            print(f"Not enough stock of {self.name}. Available stock: {self.stock}")
    def total_sold(self):
        return sum(self.sales_history)
    def __str__(self):
        return (
            f"Product: {self.name} | "
            f"Price: {self.price} | "
            f"Stock: {self.stock} | "
            f"Total sold: {self.total_sold()}"
        )
    def __add__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.stock + other.stock
def main():
    product1 = Product("chips", 170, 10)
    product2 = Product("Pofak", 80, 20)
    product1.sell(1)
    product2.sell(3)
    product1.sell(5)
    product2.sell(10)
    print(product1)
    print(product2)
    combined_stock = product1 + product2
    print("Combined stock:", combined_stock)
if __name__ == "__main__":
    main()