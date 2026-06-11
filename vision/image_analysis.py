def analyze_image(path):

    uploaded = genai.upload_file(path)

    prompt = """
حلل هذه الصورة الطبية.

إذا كانت:
- أشعة
- صورة جلدية
- تقرير طبي
- تحليل دم
- روشتة

اذكر:

1- ما الموجود بالصورة.
2- الملاحظات المهمة.
3- الأمراض المحتملة.
4- هل الحالة تستدعي مراجعة طبيب.

لا تعط تشخيصاً نهائياً.
"""

    response = gemini.generate_content(
        [prompt, uploaded]
    )

    return response.text