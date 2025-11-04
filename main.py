import random

class Queue:
    def __init__(self, size):
        self.size = size
        self.queue = []
        self.front = 0
        self.rear = -1

    def enqueue(self, item):
        if not self.isfull():
            self.queue.append(item)
            self.rear += 1
        else:
            print("Черга заповнена!")

    def dequeue(self):
        if not self.isempty():
            item = self.queue[self.front]
            self.front += 1
            return item
        else:
            print("Черга порожня!")
            return None

    def peek(self):
        if not self.isempty():
            return self.queue[self.front]
        else:
            return None

    def isfull(self):
        return len(self.queue) - self.front >= self.size

    def isempty(self):
        return self.front > self.rear

    def print_queue(self):
        if not self.isempty():
            print(self.queue[self.front:self.rear+1])
        else:
            print("Черга порожня!")


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def main():
    size = 55
    q = Queue(size)

    for _ in range(size):
        num = random.randint(1, 1000)
        q.enqueue(num)

    print("Всі елементи черги:")
    q.print_queue()

    print("\nПрості числа в черзі:")
    for i in q.queue[q.front:q.rear+1]:
        if is_prime(i):
            print(i, end=" ")


if __name__ == "__main__":
    main()