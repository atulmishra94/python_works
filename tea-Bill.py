def chai_bill(cups, *addons, **discount):
    # Cost of chai
    bill = cups * 15

    # Add ₹5 for every addon
    bill += len(addons) * 5

    # Apply discount if discount_percent is provided
    if "discount_percent" in discount:
        discount_amount = bill * discount["discount_percent"] / 100
        bill -= discount_amount

    return bill


# Test cases
print(chai_bill(2))
print(chai_bill(3, "ginger", "masala"))
print(chai_bill(4, "biscuit", discount_percent=10))
print(chai_bill(5, "ginger", "masala", "biscuit", discount_percent=20))