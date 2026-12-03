class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def showComplex(self):
        print(f"{self.real}i + {self.img}j")

    def add(self, num2):
        new1 = self.real + num2.real
        new2 = self.img + num2.img
        return Complex(new1, new2)

num1 = Complex(1, 5)
num2 = Complex(2, 6)
num1.showComplex()
num2.showComplex()

num3 = num1.add(num2)
num3.showComplex()