# 命令行待办清单

这是 `my-first-repo` 里的第一个练手小项目：一个只用 Python 标准库的命令行待办清单，不需要安装任何依赖。

## 用法

```bash
python3 todo.py add "学习 GitHub"
python3 todo.py add "写第一个项目"
python3 todo.py list
python3 todo.py done 1
python3 todo.py remove 2
```

待办会保存在当前目录的 `todos.json` 里。也可以用 `--file` 指定其他数据文件：

```bash
python3 todo.py --file my-todos.json list
```

## 运行测试

```bash
python3 -m unittest -v
```

## 可以继续练的方向

- 给待办加优先级或截止日期
- 支持按关键词搜索
- 把数据从 JSON 换成 SQLite
