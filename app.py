from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    data = request.json
    present = data.get('present', [])
    absent = data.get('absent', [])
    return jsonify({
        "present": present,
        "absent": absent
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)



