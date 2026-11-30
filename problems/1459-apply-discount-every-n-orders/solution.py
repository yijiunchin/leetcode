class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.rate = (100 - discount) / 100
        self.prices = dict(zip(products, prices))
        self.cnt = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.cnt += 1
        total = sum(self.prices[p] * a for p, a in zip(product, amount))
        return total * self.rate if self.cnt % self.n == 0 else float(total)


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
