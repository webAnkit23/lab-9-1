def add_five_percent(func):
    def wrapper(price):
        increased_price = price + (price * 0.05)
        return func(increased_price)
    return wrapper

@add_five_percent
def show_price(final_price):
    print(f"Final price after 5% increase: ₹{final_price:.2f}")


price = float(input("Enter the original price: ₹"))
show_price(price)
