class StoreProduct:
    def __init__(self):
        self.products = {
            1: {"name": "Mobile", "price": 20000},
            2: {"name": "Laptop", "price": 50000},
            3: {"name": "Vada Pav", "price": 25},
            4: {"name": "PS 5", "price": 100000},
            5: {"name": "Graphic card", "price": 120000},
            6: {"name": "Paav Bhaji", "price": 80},
            7: {"name": "Headphones", "price": 1500},
            8: {"name": "Speaker", "price": 2500},
            9: {"name": "Samosa", "price": 30},
            10: {"name": "Paneer chilli", "price": 250},
        }
        self.cart = {}

    def display_products(self):
        print("\nAvailable Products")
        for pid, product in self.products.items():
            print(f"{pid}. {product['name']} - ₹{product['price']}")

    def add_to_cart(self):
        product_id = int(input("Enter Product Number: "))
        if product_id not in self.products:
            print("No product available.")
            return

        quantity = int(input("Enter Quantity: "))
        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

        self.cart[product_id] = self.cart.get(product_id, 0) + quantity
        product = self.products[product_id]
        print(
            f"Added {quantity} x {product['name']} "
            f"to cart (₹{product['price'] * quantity})."
        )

    def display_cart(self):
        if not self.cart:
            print("\nYour cart is empty.")
            return

        print("\nYour Cart")
        total = 0
        for product_id, quantity in self.cart.items():
            product = self.products[product_id]
            item_total = product["price"] * quantity
            total += item_total
            print(
                f"{product_id}. {product['name']} - "
                f"₹{product['price']} x {quantity} = ₹{item_total}"
            )
        print("Total Amount:", f"₹{total}")

    def remove_from_cart(self):
        product_id = int(input("Enter Product Number to remove from cart: "))
        if product_id in self.cart:
            del self.cart[product_id]
            print("Item removed from cart.")
        else:
            print("That product is not in your cart.")


def main():
    store = StoreProduct()

    while True:
        print("\nShopping cart")
        print("1. View Products")
        print("2. Add Product to Cart")
        print("3. View Cart")
        print("4. Remove Item from Cart")
        print("5. Exit")

        try:
            choice = int(input("Enter Choice: "))

            if choice == 1:
                store.display_products()

            elif choice == 2:
                store.display_products()
                store.add_to_cart()

            elif choice == 3:
                store.display_cart()

            elif choice == 4:
                store.remove_from_cart()

            elif choice == 5:
                print("Thank You for Shopping!")
                break

            else:
                print("Invalid Choice!")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


if __name__ == "__main__":
    main()
