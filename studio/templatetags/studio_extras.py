"""studio 应用的自定义模板过滤器。

用法：在模板顶部先加载标签库，再使用过滤器。

    {% load studio_extras %}
    {{ total_students|wan }}

注意：目录必须是 <app>/templatetags/xxx.py，且本目录要有 __init__.py，
否则 {% load xxx %} 会报 "'xxx' is not a registered tag library"。
"""

from decimal import Decimal, InvalidOperation

from django import template

register = template.Library()

# 一万，超过这个数量级才需要换算
WAN = 10000


@register.filter
def wan(value, digits=1):
    """把数字换算成以「万」为单位的简写，用于展示学员总数这类大数字。

    9999         -> 9999
    12345        -> 1.2万
    123456       -> 12.3万
    1230000      -> 123万
    12345|wan:2  -> 1.23万

    传入的不是数字（None、'abc'、字典等）时原样返回，
    这样模板里出错也不会抛异常，页面照常渲染。
    """
    try:
        num = Decimal(str(value))
    except (InvalidOperation, TypeError, ValueError):
        return value

    # Decimal('NaN') / Decimal('Infinity') 也原样返回
    if not num.is_finite():
        return value

    # 不足一万，直接按原值显示
    if abs(num) < WAN:
        return value

    try:
        digits = int(digits)
    except (TypeError, ValueError):
        digits = 1

    text = f"{num / WAN:.{max(digits, 0)}f}"
    # 去掉小数末尾多余的 0：1.20 -> 1.2，2.00 -> 2
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return f"{text}万"
