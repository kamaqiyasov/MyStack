class Stack:
    
    def __init__(self) -> None:
        self._values = []
    
    def size(self) -> int:
        """Возвращает количество элементов в стеке"""
        return len(self._values)
    
    def peek(self):
        """Возвращает верхний элемент стека, но не удаляет его"""
        return self._values[-1] if not self.is_empty() else []
        
    def pop(self):
        """Удаляет верхний элемент стека. Стек изменяется"""
        if self.is_empty():
            raise IndexError("Пустой Stack")
        
        return self._values.pop()
        
    def push(self, value) -> None:
        """Добавляем новый элмент на веришну стека"""
        self._values.append(value)
        
    def is_empty(self) -> bool:
        """Проверка стека на пустоту"""
        return len(self._values) == 0