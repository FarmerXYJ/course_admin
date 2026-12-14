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


class Course(models.Model):
    class Level(models.IntegerChoices):
        BEGINNER=(1,'初级')
        MIDDLE=(2,'中级')
        ADVANCED=(3,'高级')

    class Status(models.IntegerChoices):
        OFF=(0,'下架')
        ON=(1,'上架')

    title = models.CharField('标题',max_length=100)
    subtitle=models.CharField('副标题',max_length=200,blank=True)
    intro=models.TextField('简介',blank=True)
    teacher=models.ForeignKey(Teacher,on_delete=models.PROTECT,verbose_name='讲师')
    category=models.ForeignKey(Category,on_delete=models.PROTECT,verbose_name='分类')
    price=models.DecimalField('价格',max_digits=10,decimal_places=2,default=0)
    level=models.IntegerField('难度',choices=Level.choices,default=Level.BEGINNER)
    status=models.IntegerField('状态',choices=Status.choices,default=Status.OFF)
    students_count=models.PositiveBigIntegerField('学习人数',default=0)
    create_time=models.DateTimeField('创建时间',auto_now_add=True)
    update_time=models.DateTimeField('修改时间',auto_now=True)

    class Meta:
        db_table='course'
        ordering=['id']
        verbose_name='课程'
        verbose_name_plural='课程'

    def __str__(self):
        return self.title