def analyze_pdf(pdf_path):

    text = ""

    pdf = fitz.open(pdf_path)

    for page in pdf:
        text += page.get_text()

    prompt = f"""
حلل التقرير الطبي التالي:

{text}

اذكر:

1- ملخص التقرير.
2- النتائج غير الطبيعية.
3- الأمراض المحتملة.
4- نصائح أولية.

باللغة العربية.
"""

    response = gemini.generate_content(prompt)

    return response.text