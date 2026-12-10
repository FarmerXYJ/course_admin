"""studio 的模板上下文处理器。

base.html 的页头里有 {{ current_teacher.name }}（{{ current_teacher.title }}），
所有继承 base.html 的页面都要拿到它。放在这里就不用每个视图都往 context 里塞一遍。

启用方式（course_admin/settings.py 的 TEMPLATES -> OPTIONS -> context_processors）：
    'studio.context_processors.current_teacher',
"""

from .fake import CURRENT_TEACHER


def current_teacher(request):
    return {'current_teacher': CURRENT_TEACHER}
