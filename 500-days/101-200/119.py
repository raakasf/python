from abc import ABC, abstractmethod
class P(ABC):
    @abstractmethod
    def calc(self, x):
        pass
class Q(P):
    def calc(self, x):
        return x * 2
print(Q().calc(5))
