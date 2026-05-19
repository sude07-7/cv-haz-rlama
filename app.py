from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    # Ana sayfayı yükler
    return render_template('index.html')

@app.route('/generate-cv', methods=['POST'])
def generate_cv():
    # Formdan gelen verileri alır
    data = request.json
    
    # Gelen verileri kontrol edip eksik yerleri boş string yaparız
    cv_data = {
        "name": data.get("name", ""),
        "title": data.get("title", ""),
        "email": data.get("email", ""),
        "phone": data.get("phone", ""),
        "github": data.get("github", ""),
        "linkedin": data.get("linkedin", ""),
        "summary": data.get("summary", ""),
        "skills": [s.strip() for s in data.get("skills", "").split(",") if s.strip()],
        "experience": data.get("experience", []),
        "education": data.get("education", [])
    }
    
    # Verileri JSON formatında frontend'e geri göndeririz
    return jsonify(cv_data)

if __name__ == '__main__':
    # Uygulamayı lokalde başlatır
    app.run(debug=True)