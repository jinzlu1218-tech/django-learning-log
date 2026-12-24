"""定义 learning_logs 的 URL 模式"""
from django.urls import path
from . import views

app_name = "learning_logs"
urlpatterns = [
    # 主页
    path("", views.index, name="index"), # type: ignore
    #Django 接受请求的 URL,发现该 URL 与模式 ''(实参1) 匹配,因此调用 views.index() 函数（在view.py中定义每一个url模式相对应的函数）。
    # 这将使用 index.html 包含的模板来渲染网页
    #每一个页面对应一个 URL 模式,每一个 URL 模式都对应一个视图函数,每一个视图函数都对应一个模板
    #学习笔记主页对应基础 URL 模式,该模式与 views.index() 函数相关联,该函数使用 index.html 模板来渲染网页
    path('topics/', views.topics, name='topics'), # type: ignore
    #新的 URL 模式为 topics/。在 Django 检查请求的 URL 时,  这个模式将与如下 URL 匹配
    #URL 与该模式匹配的请求都 将交给 views.py 中的 topics() 函数进行处理
    #  特定主题的详细页面  
    path('topics/<int:topic_id>/', views.topic, name='topic'), # type: ignore
]
