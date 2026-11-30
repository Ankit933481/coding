class Cashier:
    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.factor = (100 - discount) / 100
        self.price_map = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count += 1
        bill = sum(self.price_map[p] * qty for p, qty in zip(product, amount))
        if self.count % self.n == 0:
            bill *= self.factor
        return float(bill)