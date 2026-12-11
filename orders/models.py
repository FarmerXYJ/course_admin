from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField('姓名', max_length=50)
    phone = models.CharField('手机号', max_length=11, blank=True, unique=True)
    create_time = models.DateTimeField('创建时间', auto_now_add=True)

    class Meta:
        db_table = 'student'
        ordering = ['-create_time']
        verbose_name = '学员'
        verbose_name_plural = '学员'

    def __str__(self):
        return self.name