from django.db import models


class Teacher(models.Model):
    class Title(models.TextChoices):
        ASSISTANT = '助教', '助教'
        LECTURER = '讲师', '讲师'
        SENIOR = '高级讲师', '高级讲师'
        PROFESSOR = '教授', '教授'

    name = models.CharField('姓名', max_length=50)
    title = models.CharField('职称', max_length=50, choices=Title.choices, blank=True)
    phone = models.CharField('手机号', max_length=11, blank=True)
    avatar = models.CharField('头像地址', max_length=255, blank=True)
    intro = models.CharField('简介', max_length=200, blank=True)
    create_time = models.DateTimeField('创建时间', auto_now_add=True)
    update_time = models.DateTimeField('修改时间', auto_now=True)

    class Meta:
        db_table = 'teacher'
        ordering = ['-create_time']
        verbose_name = '讲师'
        verbose_name_plural = '讲师'

    def __str__(self):
        return self.name


class Category(models.Model):
    name = models.CharField('名称', max_length=50, unique=True)
    sort = models.IntegerField('排序', default=0)
    create_time = models.DateTimeField('创建时间', auto_now_add=True)
    update_time = models.DateTimeField('修改时间', auto_now=True)

    class Meta:
        db_table = 'category'
        ordering = ['sort']
        verbose_name = '课程分类'
        verbose_name_plural = '课程分类'

    def __str__(self):
        return self.name