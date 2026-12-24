# Learning Log · Django 学习笔记系统

一个基于 Django 的个人学习笔记 Web 应用：以「主题（Topic）→ 条目（Entry）」两层模型组织知识，
支持多用户注册、登录与注销，用户登录后可创建主题、为任意主题添加条目，并随时修改已有内容；
内容同时可通过 Django Admin 后台维护。

## 技术栈

| 层次 | 选型 |
|---|---|
| 语言 / 运行时 | Python 3.x |
| Web 框架 | Django 6.1（MTV、ORM、内置认证系统、模板继承、Admin） |
| 数据库 | SQLite 3（Django ORM + migrations 版本化管理） |
| 前端 | Django Templates（`base.html` 模板继承、`{% url %}` 反向解析） |
| 表单与安全 | `ModelForm`、CSRF Token、`@login_required` 访问控制 |
| 工程化 | Git / GitHub，依赖由 `requirements.txt` 锁定 |

## 功能

- **用户系统**：注册（`UserCreationForm`）、登录、注销，密码由 Django 内置 PBKDF2 哈希存储
- **主题管理**：登录用户可新建主题，主题列表按创建时间排序
- **条目管理**：为任意主题添加条目，条目按创建时间倒序展示（最新在前）
- **编辑能力**：主题与条目均支持在线修改，表单校验失败时回显错误
- **权限控制**：新建/编辑操作受 `@login_required` 保护，未登录自动跳转登录页
- **后台管理**：`admin.py` 注册 `Topic`、`Entry`，支持后台检索、增删改
- **数据可迁移**：模型变更通过 `makemigrations` / `migrate` 落库，迁移文件随仓库版本化

## 核心设计

- **数据建模**：`Topic` 1 : N `Entry`，外键 `on_delete=CASCADE`，`DateTimeField(auto_now_add=True)` 自动写入创建时间
- **路由与视图解耦**：`learning_logs/urls.py` 与 `users/urls.py` 各自维护命名 URL 命名空间，
  每个 URL 模式对应一个视图函数与一个模板，URL 模板标签统一反向解析
- **模板复用**：`base.html` 提供导航与页面骨架，`index` / `topics` / `topic` / `new_topic` /
  `new_entry` / `edit_entry` / `register` / `login` 均继承扩展，避免重复结构
- **表单层**：`forms.py` 定义 `TopicForm`、`EntryForm`（`ModelForm`），视图只负责组装上下文与跳转
- **认证与安全**：使用 Django 内置 `auth` 视图与 `LoginRequiredMixin`/装饰器，模板中通过 `request.user` 区分登录态

## 目录结构

```
py_Django_learning_log/
├── ll_project/          # 项目配置（settings / urls / wsgi / asgi）
├── learning_logs/       # 核心应用：Topic、Entry 模型与视图、模板、表单
├── users/               # 用户应用：注册、登录、注销
├── manage.py
└── requirements.txt
```

## 本地运行

```bash
python -m venv ll_env
source ll_env/Scripts/activate        # Windows；macOS/Linux: source ll_env/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

打开 `http://127.0.0.1:8000/`，先注册账号再登录即可使用；后台入口 `http://127.0.0.1:8000/admin/`。

## 后续规划

- 条目关键词检索与主题标签
- 为 `Topic` 增加 `owner` 外键，实现用户间数据完全隔离
- 编写单元测试（模型、视图、权限三类用例）
- 生产化部署（gunicorn + Nginx + PostgreSQL，`DEBUG=False` 与环境变量注入 `SECRET_KEY`）
