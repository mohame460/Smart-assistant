from flask import Flask, render_template_string, request
import openai

app = Flask(__name__)

openai.api_key = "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"

TEMPLATE = """
<!doctype html>
<html lang="ar" dir="rtl">
  <head>
    <meta charset="utf-8" />
    <title>المساعد الذكي للطلاب - نسخة مطورة</title>
    <style>
      body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; max-width: 720px; margin: 20px auto; background: #f9f9f9; }
      h1 { color: #333; }
      textarea { width: 100%; height: 120px; font-size: 1.1rem; padding: 10px; }
      select, button { font-size: 1rem; padding: 8px 16px; margin-top: 10px; }
      .answer-box { background: #fff; padding: 15px; border-radius: 8px; margin-top: 20px; box-shadow: 0 0 8px rgba(0,0,0,0.1); }
      .error { color: red; margin-top: 10px; }
      .form-row { margin-bottom: 12px; }
      button.clear-btn { background: #ccc; border: none; cursor: pointer; margin-left: 10px; }
      button.submit-btn { background: #4CAF50; border: none; color: white; cursor: pointer; }
    </style>
  </head>
  <body>
    <h1>المساعد الذكي للطلاب - نسخة مطورة</h1>
    <form method="post" id="askForm">
      <div class="form-row">
        <label for="question">أدخل سؤالك أو طلبك:</label><br>
        <textarea name="question" id="question" placeholder="اكتب سؤالك هنا...">{{ question or '' }}</textarea>
      </div>
      <div class="form-row">
        <label for="qtype">نوع السؤال:</label><br>
        <select name="qtype" id="qtype">
          <option value="general" {% if qtype=='general' %}selected{% endif %}>معلومات عامة وشرح مفاهيم</option>
          <option value="math" {% if qtype=='math' %}selected{% endif %}>حل مسائل رياضية</option>
          <option value="science" {% if qtype=='science' %}selected{% endif %}>شرح مفاهيم علمية</option>
        </select>
      </div>
      <button type="submit" class="submit-btn">اسأل</button>
      <button type="button" onclick="clearForm()" class="clear-btn">مسح</button>
    </form>

    {% if error %}
      <div class="error">{{ error }}</div>
    {% endif %}

    {% if answer %}
    <div class="answer-box">
      <h2>الإجابة:</h2>
      <p>{{ answer }}</p>
    </div>
    {% endif %}

    <script>
      function clearForm() {
        document.getElementById('question').value = '';
        document.getElementById('qtype').selectedIndex = 0;
        const answerBox = document.querySelector('.answer-box');
        if (answerBox) answerBox.remove();
        const errorBox = document.querySelector('.error');
        if (errorBox) errorBox.remove();
      }
    </script>
  </body>
</html>
"""

def build_prompt(question, qtype):
    system_msg = "أنت مساعد ذكي للطلاب، تشرح المفاهيم بشكل مبسط وواضح."
    if qtype == "math":
        system_msg += " حل المسائل الرياضية خطوة بخطوة."
    elif qtype == "science":
        system_msg += " اشرح المفاهيم العلمية بأسلوب بسيط وسهل."
    else:
        system_msg += " أجب على الأسئلة العامة وقدم شروحات بسيطة."

    return [
        {"role": "system", "content": system_msg},
        {"role": "user", "content": question}
    ]

@app.route("/", methods=["GET", "POST"])
def index():
    answer = None
    question = None
    qtype = "general"
    error = None

    if request.method == "POST":
        question = request.form.get("question", "").strip()
        qtype = request.form.get("qtype", "general")

        if not question:
            error = "الرجاء إدخال السؤال أو الطلب."
        else:
            try:
                response = openai.ChatCompletion.create(
                    model="gpt-4o-mini",
                    messages=build_prompt(question, qtype),
                    max_tokens=400,
                    temperature=0.7,
                )
                answer = response.choices[0].message.content.strip()
            except Exception as e:
                error = "حدث خطأ في الاتصال بخدمة الذكاء الاصطناعي: " + str(e)

    return render_template_string(TEMPLATE, answer=answer, question=question, qtype=qtype, error=error)

if __name__ == "__main__":
    app.run(debug=True, port=5000)