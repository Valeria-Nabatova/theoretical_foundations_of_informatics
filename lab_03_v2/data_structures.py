# data_structures.py

class Node:
    """Узел для связных структур данных."""
    def __init__(self, value):
        self.value = value
        self.next = None

class LinkedList:
    """Связный список для истории выдач."""
    def __init__(self):
        self.head = None
        self.tail = None

    def append(self, value):
        """Добавление в конец связного списка истории выдач."""
        new_node = Node(value)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def reverse(self):
        """Разворачивает связный список, меняя ссылки next"""
        prev = None
        current = self.head
        self.tail = self.head

        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev


    def __repr__(self):
        """Возврат строкового представления связного списка."""
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return " -> ".join(values)

class Stack:
    """Очередь возвратов - последняя выданная книга возвращается 1-й (LIFO)."""
    def __init__(self):
        self.head = None

    def push(self, isbn):
        """Добавляет ISBN выданной книги на вершину стека."""
        new_node = Node(isbn)
        new_node.next = self.head
        self.head = new_node

    def pop(self):
        """Удаляет и возвращает ISBN с вершины стека (последнюю выданную книгу)."""
        if not self.head:
            raise IndexError("Стек пуст")
        val = self.head.value
        self.head = self.head.next
        return val

    def remove(self, isbn):
        """Удаление конкретной ISBN, т.к. книга может находиться не на вершине стека."""
        prev = None
        current = self.head
        while current:
            if current.value == isbn:
                if prev:
                    prev.next = current.next
                else:
                    self.head = current.next
                return True
            prev = current
            current = current.next
        return False

    def __repr__(self):
        """Возврат строкового представления стека."""
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return "Stack(" + " -> ".join(values) + ")"

class Queue:
    """Реализация очереди выдач - добавление в хвост, извлечение из головы (FIFO)."""
    def __init__(self):
        self.head = None
        self.tail = None

    def enqueue(self, record):
        """Добавление новой записи о выдаче в конец очереди."""
        new_node = Node(record)
        if not self.head:
            self.head = self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def dequeue(self):
        """Извлечение и возврат записи из головы очереди."""
        if not self.head:
            raise IndexError("Очередь пуста")
        val = self.head.value
        self.head = self.head.next
        if not self.head: 
            self.tail = None
        return val

    def __repr__(self):
        """ Извлечение номеров выдач и возврат строкового представления очереди.""" 
        values = []
        current = self.head
        while current:
            values.append(str(current.value['number'])) 
            current = current.next
        return "Queue(" + " -> ".join(values) + ")"