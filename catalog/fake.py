"""catalog 应用用的假数据（照着 Course 模型的样子手写，不建表、不连数据库）。

字段和 catalog/views.py 里的用法一一对应：
    id             详情页 URL /courses/<id> 用，int
    title          课程名
    level          难度，对应 Course.Level：1 初级 / 2 中级 / 3 高级
    price          价格，0 表示免费
"""

COURSES = [
    {'id': 1, 'title': 'Python 零基础入门', 'level': 1, 'price': 0},
    {'id': 2, 'title': 'Django 全栈实战', 'level': 2, 'price': 299},
    {'id': 3, 'title': '爬虫与数据采集', 'level': 2, 'price': 199},
    {'id': 4, 'title': '数据分析入门（Pandas）', 'level': 2, 'price': 249},
    {'id': 5, 'title': 'Python 自动化办公', 'level': 1, 'price': 99},
    {'id': 6, 'title': 'Django 源码剖析', 'level': 3, 'price': 399},
]
