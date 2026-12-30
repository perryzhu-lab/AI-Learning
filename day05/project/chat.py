from time_decorator import timer
from collections.abc import Iterator
import json


class Message:
    def __init__(self, role: str, content: str) -> None:
        if not isinstance(role, str):
            raise TypeError("role 必须是字符串")
        if role not in ["user", "assistant", "system"]:
            raise ValueError("role 必须是指定的三种角色之一")
        if not isinstance(content, str):
            raise TypeError("content 必须是字符串")
        if not content.strip():
            raise ValueError("content 不能为空或纯空格")

        self.role = role
        self.content = content

    def show(self) -> None:
        print(f"{self.role}: {self.content}")

    def to_dict(self) -> dict[str, str]:
        message_dic = {}
        message_dic["role"] = self.role
        message_dic["content"] = self.content
        return message_dic

    @classmethod
    def from_dict(cls, data: dict[str, str]) -> "Message":
        role = data["role"]
        content = data["content"]

        return cls(role, content)


class Chat:
    def __init__(self) -> None:
        self.messages: list[Message] = []

    def add_message(self, role: str, content: str) -> None:
        message = Message(role=role, content=content)
        self.messages.append(message)

    def show_history(self) -> None:
        for message in self.messages:
            message.show()

    def clear_history(self) -> None:
        self.messages.clear()

    def iter_history(self) -> Iterator[Message]:
        for message in self.messages:
            yield message

    @timer
    def read_history(self, limit: int) -> None:
        g = self.iter_history()

        for _ in range(limit):
            try:
                message = next(g)
                message.show()
            except StopIteration:
                break

    def save_history(self, file_path: str) -> None:
        with open(file_path, "w", encoding="utf-8") as f:
            for message in self.messages:
                f.write(f"{message.role}: {message.content}\n")

    def save_to_file(self, file_path: str) -> None:
        data = [message.to_dict() for message in self.messages]
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)

    def load_from_file(self, file_path: str) -> None:
        with open(file_path, "r", encoding="utf-8") as f:
            m_dics = json.load(f)

        self.messages = [Message.from_dict(m_dic) for m_dic in m_dics]


if __name__ == "__main__":
    chat = Chat()

    chat.add_message("user", "你好")
    chat.add_message("assistant", "你好呀~")

    chat.save_to_file("./day03/history.json")

    new_chat = Chat()

    files = [
        "./day03/history.json",
        "./day03/abc.json",
        "./day03/broken.json",
        "./day03/invalid.json",
    ]
    for file_path in files:
        try:
            new_chat.load_from_file(file_path)
        except FileNotFoundError as e:
            print(f"文件不存在 {e}")
        except json.JSONDecodeError as e:
            print(f"文件已损坏 {e}")
        except ValueError as e:
            print(f"文件非法 {e}")
        else:
            print("加载成功")
        assert len(new_chat.messages) == 2
        assert new_chat.messages[0].content == "你好"
        assert new_chat.messages[1].content == "你好呀~"
