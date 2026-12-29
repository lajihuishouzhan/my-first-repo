import os
import tempfile
import unittest

import todo


class TodoTest(unittest.TestCase):
    def setUp(self):
        fd, self.path = tempfile.mkstemp(suffix=".json")
        os.close(fd)
        os.unlink(self.path)  # start with no file, like a first run

    def tearDown(self):
        if os.path.exists(self.path):
            os.unlink(self.path)

    def test_add_and_list(self):
        todo.add_todo("学习 GitHub", self.path)
        todo.add_todo("写第一个项目", self.path)
        todos = todo.load_todos(self.path)
        self.assertEqual([t["text"] for t in todos], ["学习 GitHub", "写第一个项目"])
        self.assertIn("1. [ ] 学习 GitHub", todo.format_todos(todos))

    def test_complete_and_remove(self):
        todo.add_todo("第一条", self.path)
        todo.add_todo("第二条", self.path)
        todo.complete_todo(1, self.path)
        self.assertTrue(todo.load_todos(self.path)[0]["done"])
        removed = todo.remove_todo(1, self.path)
        self.assertEqual(removed["text"], "第一条")
        self.assertEqual(len(todo.load_todos(self.path)), 1)

    def test_empty_list_message(self):
        self.assertIn("暂无待办事项", todo.format_todos([]))


if __name__ == "__main__":
    unittest.main()
