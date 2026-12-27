from time_decorator import timer


class Message:
    def __init__(self, role, content):
        self.role = role
        self.content = content

    def show(self):
        print(f"{self.role}: {self.content}")


class Chat:
    def __init__(self):
        self.messages = []

    def add_message(self, role, content):
        message = Message(role=role, content=content)
        self.messages.append(message)

    def show_history(self):
        for message in self.messages:
            message.show()

    def clear_history(self):
        self.messages.clear()

    def iter_history(self):
        for message in self.messages:
            yield message

    @timer
    def read_history(self, limit):
        g = self.iter_history()

        for _ in range(limit):
            try:
                message = next(g)
                message.show()
            except StopIteration:
                break


if __name__ == "__main__":
    chat = Chat()

    for i in range(10):
        chat.add_message("user", f"第{i + 1}条消息")

    chat.read_history(3)
