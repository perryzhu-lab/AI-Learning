from src.chat_session import ChatSession


def test_add_message():
    chat_session = ChatSession()
    assert chat_session.get_count() == 0
    chat_session.add_message("aa")
    chat_session.add_message("bb")
    assert chat_session.get_count() == 2
    assert chat_session.messages[0] == "aa"
    print("添加成功")


def test_clear():
    chat_session = ChatSession()
    chat_session.add_message("aa")
    chat_session.add_message("bb")
    chat_session.clear()
    assert chat_session.get_count() == 0
    assert chat_session.messages == []
    print("清空成功")
