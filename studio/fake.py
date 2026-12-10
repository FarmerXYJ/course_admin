"""studio 应用用的假数据（照着真实模型的样子手写，不建表、不连数据库）。

课程字段和模板里的用法一一对应：
    id            详情页 URL /studio/courses/<id>/ 用，int
    title         课程名（注意是 title，不是 name）
    price         价格，0 表示免费
    status        True 已上架 / False 未上架
    create_time   date 对象，模板里用 {{ course.create_time|date:"Y-m-d" }}
    student_count 学员数，首页汇总后交给 wan 过滤器换算成「万」
    chapters      章节名列表，详情页直接 {{ ch }} 输出
"""

from datetime import date

# 当前登录的讲师，base.html 里的 {{ current_teacher.name }} / {{ current_teacher.title }}
# 由 studio.context_processors.current_teacher 注入，所以每个视图都不用自己传。
CURRENT_TEACHER = {
    'name': '李老师',
    'title': 'Python 讲师',
}

COURSES = [
    {
        'id': 1,
        'title': 'Python 零基础入门',
        'price': 0,
        'status': True,
        'create_time': date(2024, 3, 1),
        'student_count': 3200,
        'chapters': ['环境搭建与第一个程序', '变量与数据类型', '条件判断与循环', '函数与模块'],
    },
    {
        'id': 2,
        'title': 'Django 全栈实战',
        'price': 299,
        'status': True,
        'create_time': date(2024, 5, 12),
        'student_count': 1500,
        'chapters': ['项目结构与路由', '视图与模板', '模型与迁移', '表单与用户登录', '上线部署'],
    },
    {
        'id': 3,
        'title': '爬虫与数据采集',
        'price': 199,
        'status': True,
        'create_time': date(2024, 7, 8),
        'student_count': 800,
        'chapters': ['HTTP 与 requests', 'HTML 解析', '反爬与请求头', '数据入库'],
    },
    {
        'id': 4,
        'title': '数据分析入门（Pandas）',
        'price': 249,
        'status': False,
        'create_time': date(2024, 9, 20),
        'student_count': 4200,
        'chapters': ['Series 与 DataFrame', '数据清洗', '分组聚合'],
    },
    {
        'id': 5,
        'title': 'Python 自动化办公',
        'price': 99,
        'status': True,
        'create_time': date(2025, 1, 6),
        'student_count': 9000,
        'chapters': ['文件与目录批处理', 'Excel 自动化', '邮件与定时任务'],
    },
]

