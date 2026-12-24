from django import forms
from .models import Topic,Entry

class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        fields = ['text']
        labels = {'text': ''}
#这里指定根据模型 Topic 创建表单(见❷),并且其中只包含字段text。
# 字典 labels 中的空字符串告诉 Django 不要为字段 text 生成标签

class EntryForm(forms.ModelForm):  
    class Meta:
        model = Entry 
        fields = ['text'] 
        labels = {'text': ''} 
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}