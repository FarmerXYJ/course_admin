from django import forms

class FeedbackForm(forms.Form):
    kind=forms.ChoiceField(label='反馈类型', choices=[('advice','建议'),('bug','问题')])
    content=forms.CharField(label='内容',max_length=500,widget=forms.Textarea)
    need_reply=forms.BooleanField(label='希望回复',required=False)

class CourseSearchForm(forms.Form):
    key=forms.CharField(label='关键字',required=False)
    layer=forms.ChoiceField(required=False,choices=[('','不限'),('1','初级'),('2','中级'),('3','高级')])
    