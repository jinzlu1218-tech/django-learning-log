from django.shortcuts import render,redirect
from .models import Topic,Entry
from .forms import TopicForm,EntryForm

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

def new_topic(request):
    #new_topic() 函数需要处理两种情形:
    # 一是刚进入 new_topic 网页(在这种情况下应显示空表单);
    # 二是对提交的表单数据进行处理,并将用户重定向到网页topics
    """添加新主题""" 
    if request.method != 'POST': 
        #  未提交数据:创建一个新表单  
        form = TopicForm()  
    else:  
        # POST 提交的数据:对数据进行处理  
        form = TopicForm(data=request.POST) 
        if form.is_valid(): 
            #要将用户提交的信息保存到数据库中,必须先通过检查确定它们 是有效的
            form.save() 
            return redirect('learning_logs:topics')  
            #redirect 函数,用户提交主题后将使用这个函数 重定向到网页 topics
            #函数 redirect() 的作用是,将一个视图作为参数,并将用户重定向到与该视图相关联的网页。
    #  显示空表单或指出表单数据无效  
    context = {'form': form}  
    #上面创建了一个TopicForm实例,将其赋给变量 form,再通过字典 context 将这个表单发送给模板new_topic.html
    return render(request, 'learning_logs/new_topic.html', context)

def new_entry(request, topic_id):  
    """在特定主题中添加新条目"""  
    topic = Topic.objects.get(id=topic_id) 
    if request.method != 'POST':  
        #  未提交数据:创建一个空表单  
        form = EntryForm()  
    else:  
        # POST 提交的数据:对数据进行处理  
        form = EntryForm(data=request.POST)  
        if form.is_valid(): 
            new_entry = form.save(commit=False) 
            new_entry.topic = topic  
            new_entry.save() 
            return redirect('learning_logs:topic', topic_id=topic_id) 
            #redirect() 要求提供两个参数:要重定向到的视图,以及要给  视图函数提供的参数
        # 显示空表单或指出表单数据无效  
        context = {'topic': topic, 'form': form} 
        return render(request, 'learning_logs/new_entry.html', context)

def edit_entry(request, entry_id):  
        """编辑既有的条目"""   
        entry = Entry.objects.get(id=entry_id)  
        topic = entry.topic 

        if request.method != 'POST':  
            #  初次请求:使用当前的条目填充表单  
            form = EntryForm(instance=entry)  
        else: 
            # POST 提交的数据:对数据进行处理  
            form = EntryForm(instance=entry, data=request.POST)  
            if form.is_valid(): 
                form.save() 
                return redirect('learning_logs:topic', topic_id=topic.id)   # type: ignore
            
        context = {'entry': entry, 'topic': topic, 'form': form} 
        return render(request, 'learning_logs/edit_entry.html', context)
