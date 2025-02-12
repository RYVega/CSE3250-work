import os
import datetime
from distutils.log import debug 
from fileinput import filename 
from flask import * 


app = Flask(__name__)
FOLDER = 'uploads'
app.config['FOLDER'] = FOLDER

@app.route('/')
def main():
    return render_template("Index.html")

@app.route('/success', methods=['POST'])
def success():
    f = request.files['file']
    file_path = os.path.join(app.config['FOLDER'], f.filename)
    f.save(file_path)
    return render_template("Success.html", name=f.filename)

@app.route('/uploads')
def list_uploads():
    files = []
    for filename in os.listdir(app.config['FOLDER']):
        file_path = os.path.join(app.config['FOLDER'], filename)
        file_info = {
            "name": filename,
            "size": os.path.getsize(file_path),
            "modified": datetime.datetime.fromtimestamp(os.path.getmtime(file_path)).strftime('%Y-%m-%d %H:%M:%S')
        }
        files.append(file_info)
    
    return render_template("uploads.html", files=files)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

