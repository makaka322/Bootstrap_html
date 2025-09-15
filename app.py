from flask import Flask, Response

app = Flask(__name__)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def contacts(path):
    # Открываем HTML-файл и читаем содержимое
    with open('contacts.html', 'r', encoding='utf-8') as f:
        html_content = f.read()
    # Возвращаем содержимое с заголовком Content-Type: text/html
    return Response(html_content, content_type='text/html; charset=utf-8')

if __name__ == '__main__':
    app.run(debug=True)