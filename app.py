from flask import Flask ,render_template,request,redirect,url_for,jsonify
import database
import tts
from datetime import datetime
app= Flask(__name__)
database.create_table()
database.create_cache_table()
@app.route('/')
def index():
    entries=database.get_all_entries()
    last_text = request.args.get('last_text', '')
    return render_template('index.html',entries=entries,last_text=last_text)
@app.route('/history')
def history():
    entries = database.get_all_entries()
    return jsonify({'entries': [{'id': e[0], 'text': e[1], 'language': e[2], 'timestamp': e[3]} for e in entries]})
@app.route('/speak',methods=['POST'])
def speak():
    text=request.form.get('text')
    lang_code=request.form.get('lang')
    lang_name=request.form.get('languages')
    tts.speak(text,lang_code)
    timestamp=datetime.now().strftime("%Y-%m-%d %H %M %S")
    database.insert_entry(text,lang_name,timestamp)
    return jsonify({'status': 'success', 'text': text})
@app.route('/delete/<int:id>', methods=['POST'])
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    database.delete_entry(id)
    return jsonify({'status': 'success'})
if __name__=='__main__':
    app.run(debug=True)
