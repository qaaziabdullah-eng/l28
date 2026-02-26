class Computer:
    def __init__(self):
        self.__maxprice = 90000

    def sell(self):
        print("Selling Price: {}".format(self.__maxprice))

    def setMaxprice(self, price):
        self.__maxprice = price

c = Computer()
c.sell()

# change the price
c.__maxprice = 50000
c.sell()

# using setter function
c.setMaxprice(10000)
c.sell()
