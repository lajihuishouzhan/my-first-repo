#!/usr/bin/env python3
"""A tiny command-line todo list, built as a first GitHub practice project.

Usage:
    python3 todo.py add "学习 GitHub"
    python3 todo.py list
    python3 todo.py done 1
    python3 todo.py remove 1
"""

import argparse
import json
import os
import sys

DEFAULT_FILE = "todos.json"


def load_todos(path=DEFAULT_FILE):
    """Return the saved todos, or an empty list if there is no file yet."""
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def save_todos(todos, path=DEFAULT_FILE):
    with open(path, "w", encoding="utf-8") as f:
        json.dump(todos, f, ensure_ascii=False, indent=2)
        f.write("\n")


def add_todo(text, path=DEFAULT_FILE):
    todos = load_todos(path)
    todo = {"text": text, "done": False}
    todos.append(todo)
    save_todos(todos, path)
    return todo


def complete_todo(index, path=DEFAULT_FILE):
    """Mark the todo at 1-based *index* as done and return it."""
    todos = load_todos(path)
    todo = todos[index - 1]
    todo["done"] = True
    save_todos(todos, path)
    return todo


def remove_todo(index, path=DEFAULT_FILE):
    """Remove the todo at 1-based *index* and return it."""
    todos = load_todos(path)
    todo = todos.pop(index - 1)
    save_todos(todos, path)
    return todo


def format_todos(todos):
    if not todos:
        return "暂无待办事项。用 add 添加一条吧。"
    lines = []
    for i, todo in enumerate(todos, start=1):
        mark = "x" if todo["done"] else " "
        lines.append(f"{i}. [{mark}] {todo['text']}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description="一个小小的命令行待办清单")
    parser.add_argument("--file", default=DEFAULT_FILE, help="数据文件（默认 todos.json）")
    sub = parser.add_subparsers(dest="command", required=True)

    p_add = sub.add_parser("add", help="添加一条待办")
    p_add.add_argument("text", help="待办内容")

    sub.add_parser("list", help="列出全部待办")

    p_done = sub.add_parser("done", help="把某条待办标记为完成")
    p_done.add_argument("index", type=int, help="待办编号，从 1 开始")

    p_remove = sub.add_parser("remove", help="删除一条待办")
    p_remove.add_argument("index", type=int, help="待办编号，从 1 开始")

    args = parser.parse_args(argv)

    try:
        if args.command == "add":
            add_todo(args.text, args.file)
            print(f"已添加：{args.text}")
        elif args.command == "list":
            print(format_todos(load_todos(args.file)))
        elif args.command == "done":
            todo = complete_todo(args.index, args.file)
            print(f"已完成：{todo['text']}")
        elif args.command == "remove":
            todo = remove_todo(args.index, args.file)
            print(f"已删除：{todo['text']}")
    except IndexError:
        print("编号不存在，先用 list 看看有哪些待办。", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
