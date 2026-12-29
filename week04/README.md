# 第 4 周 · 待办清单服务

## 启动

安装 Git 和 Python 3.9 或更高版本，然后在终端运行以下命令。

```bash
git clone https://github.com/Moss-1998/trainee-homework.git
cd trainee-homework/week04
python3 app.py
```

首次启动会自动创建 SQLite 数据库 `todos.db`。

## 调用示例

另开终端，依次新增待办、查询全部、按关键词搜索。

```bash
curl -X POST http://127.0.0.1:8000/todos -H 'Content-Type: application/json' -d '{"title":"复习 SQL"}'
curl http://127.0.0.1:8000/todos
curl -G http://127.0.0.1:8000/todos --data-urlencode 'q=复习'
```
