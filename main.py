class MyIterable:
    def __init__(self, n):
        self.n = n

    def __iter__(self):
        return (i for i in range(self.n))


obj = MyIterable(5)

for item in obj:
    print(item)


