from abc import ABC, abstractmethod
class X(ABC):
    @abstractmethod
    def display(self):
        pass
class Y(X): pass
obj = Y()
