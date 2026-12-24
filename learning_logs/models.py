from django.db import models

# Create your models here.
class Topic(models.Model):
    """A topic the user is learning about."""
    text = models.CharField(max_length=200)
    #属性 text 是一个 CharField——由字符组成的数据,即文本
    date_added = models.DateTimeField(auto_now_add=True)
    #  属性 date_added 是一个 DateTimeField——记录日期和时间的字段。参数 auto_now_add=True 告诉 Django 在创建新条目时自动将这个属性设置为当前日期和时间
    def __str__(self):
        """Return a string representation of the model."""
        return self.text
    #__str__() 方法,那么每当需要生成表示模型实例的输出时, Django 都将调用这个方法
class Entry(models.Model):
    """Something specific learned about a topic.学到的有关某个主题的具体知识"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    text = models.TextField()
    #属性 text,它是一个 TextField 实例(见❸)。这种字 段的长度不受限制,因为我们不想限制条目的长度
    date_added = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = 'entries'

    def __str__(self):
        """Return a string representation of the model.返回一个表示条目的简单字符串"""
        return f"{self.text[:50]}..."
