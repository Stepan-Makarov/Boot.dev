def should_serve_customer(customer_age, on_break, time):
    return (customer_age >= 21) & (on_break == False) & ((time >= 5) & (time <= 10))
