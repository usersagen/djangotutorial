from django.contrib import admin
from .models import Question,Choice

# 自定义后台表单
class ChoiceInline(admin.TabularInline):    # 表格形式显示
    model = Choice      # 指定内联编辑的模型
    extra = 3           # 显示额外的空表单，用于快速添加

class QuestionAdmin(admin.ModelAdmin):
    # 字段分组
    fieldsets = [
        (None, {"fields": ["question_text"]}),
        ("Date information", {"fields": ["pub_date"], "classes": ["collapse"]}),
    ]
    inlines = [ChoiceInline]    # 内联编辑Choice
    list_display = ["question_text", "pub_date", "was_published_recently"]   # 列表页显示列
    list_filter = ["pub_date"]              # 侧边栏过
    search_fields = ["question_text"]       # 搜索功能

# Register your models here.
admin.site.register(Question, QuestionAdmin) # 注册到admin
admin.site.register(Choice)