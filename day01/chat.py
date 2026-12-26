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


if __name__ == "__main__":
    chat1 = Chat()
    chat2 = Chat()

    chat1.add_message("user", "你好")
    chat2.add_message("user", "再见")

    chat1.show_history()
    chat2.show_history()

    print(chat1.messages is chat2.messages)

    chat1.clear_history()

    assert len(chat1.messages) == 0
    assert len(chat2.messages) == 1
