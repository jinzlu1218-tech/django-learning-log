from django.shortcuts import render
from .models import Topic

# Create your views here.
def index(request):  
    """学习笔记的主页""" 
    return render(request, 'learning_logs/index.html')
#这里向 render() 函数提供了两个实参:对象 request 和 一个可用于创建网页的模板。下面来编写这个模板

def topics(request):
    """显示所有主题"""
    topics = Topic.objects.order_by('date_added')
    #查询数据库,并按 date_added 排序
    context = {'topics': topics}
    #将查询结果存储在字典 context 中,以便在模板中使用
    return render(request, 'learning_logs/topics.html', context)
    #在创建使用数据的网页时,调用了render(),并向它传递对象 request、要使用的模板和字典context
#topics() 函数需要从数据库中获取一些数据,并将其交给给模板

def topic(request, topic_id):
    """显示单个主题及其所有条目"""
    topic = Topic.objects.get(id=topic_id)
    #根据传入的 topic_id 获取相应的主题
    entries = topic.entry_set.order_by('-date_added') # type: ignore
    #使用外键关系,获取与主题相关的条目,并按 date_added 排序，date_added 前面的减号指定按降序排列,即先 显示最近的条目
    context = {'topic': topic, 'entries': entries}
    return render(request, 'learning_logs/topic.html', context)
