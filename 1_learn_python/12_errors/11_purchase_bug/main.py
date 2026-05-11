def purchase_item(price, gold_available):
    if gold_available >= price:
        output = gold_available - price
        return output
    raise Exception("not enough gold")
