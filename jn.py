import os
from flask import Flask, request
import time

app = Flask(__name__)

questions = [
    ("إذا كان f(x)=2x+1 و g(x)=x² ، جد (f∘g)(2)", ["9","7","5","11"], "9"),
    ("أي مما يلي يمثل كثيرة حدود؟", ["1/x + 3","2x² - 5x + 1","√x + 2","x⁻¹ + 4"], "2x² - 5x + 1"),
    ("درجة كثيرة الحدود 4x³ - 2x² + 7 هي:", ["1","2","3","4"], "3"),
    ("إذا كان f(x)=x+2 و g(x)=3x فإن (g∘f)(1) =", ["9","6","3","5"], "9"),
    ("ناتج ضرب (x+1)(x-1) هو:", ["x²-1","x²+1","2x","x²-x"], "x²-1"),
    ("أي مما يلي ليست كثيرة حدود؟", ["x²+3x+1","2x-5","x/2","1/x"], "1/x"),
    ("إذا كان f(x)=x²-1 فإن f(3) =", ["6","8","9","10"], "8"),
    ("إذا f(x)=x+1 و g(x)=2x فإن (f∘g)(x) =", ["2x+1","2x+2","x+2","x+1"], "2x+1"),
    ("المعامل الرئيسي لكثيرة الحدود 5x³+2x هو:", ["2","3","5","x"], "5"),
    ("إذا f(x)=x² و g(x)=x+1 فإن (f∘g)(x) =", ["x²+1","(x+1)²","x²+2","2x+1"], "(x+1)²"),
]

@app.route("/", methods=["GET","POST"])
def exam():
    if request.method == "POST":
        score = 0
        for i in range(len(questions)):
            ans = request.form.get(f"q{i}")
            if ans == questions[i][2]:
                score += 1
        return f"<h1>علامتك: {score} / {len(questions)}</h1>"

    html = """
<!DOCTYPE html>
<html lang="ar">
<head>
<meta charset="UTF-8">
<title>امتحان رياضيات</title>
<style>
body {font-family: Arial; direction: rtl; margin:40px;}
.question {margin-bottom:20px;}
.timer {color:red; font-size:20px;}
</style>
<script>
let timeLeft = 900;
function startTimer(){
  setInterval(function(){
    let m = Math.floor(timeLeft/60);
    let s = timeLeft%60;
    document.getElementById("timer").innerHTML = "الوقت المتبقي: " + m + ":" + (s<10?"0":"") + s;
    timeLeft--;
    if(timeLeft<0){document.getElementById("exam").submit();}
  },1000);
}
</script>
</head>
<body onload="startTimer()">
<h2>امتحان كثيرات الحدود وتركيب الاقترانات</h2>
<div id="timer" class="timer"></div>
<form method="post" id="exam">
"""

    for i,q in enumerate(questions):
        html += f"<div class='question'><p>{i+1}) {q[0]}</p>"
        for c in q[1]:
            html += f"<label><input type='radio' name='q{i}' value='{c}'> {c}</label><br>"
        html += "</div>"

    html += """
<button type="submit">Submit</button>
<p>مع تمنياتي بالتوفيق</p>
</form>
</body>
</html>
"""
    return html

if __name__ == "__main__":

    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
