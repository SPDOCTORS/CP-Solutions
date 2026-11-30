class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n=n
        self.discount=discount
        self.count=0
        self.mp={}
        for p,price in zip(products,prices):
            self.mp[p]=price

        

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.count+=1
        bill=0
        for p,a in zip(product,amount):
            bill+=a*self.mp[p]
        if self.count%self.n==0:
            bill*=(100-self.discount)/100
        return bill
        


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)