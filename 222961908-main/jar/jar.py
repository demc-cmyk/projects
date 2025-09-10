class Jar:
    def __init__(self,capacity=12,size=0):
        self.capacity=capacity
        self.size=size

    def __str__(self):
        return self.size*"🍪"

    def deposit(self, n):
        self.n=n
        if self.n+self._size<=self._capacity:
            self._size+=self.n
        else:
            raise ValueError

    def withdraw(self, n):
        self.n=n
        if self.n<=self._size:
            self._size-=self.n
        else:
            raise ValueError

    @property
    def capacity(self):
        return self._capacity
    @capacity.setter
    def capacity(self,capacity):
        if capacity<0:
            raise ValueError
        else:
            self._capacity=capacity
    @property
    def size(self):
        return self._size
    @size.setter
    def size(self,size):
        self._size=size
def main():
    jar=Jar(size=3,capacity=-1)
    print(jar)
    jar.deposit(1)
    print(jar)
    jar.withdraw(2)
    print(jar)


if __name__=='__main__':
    main()
