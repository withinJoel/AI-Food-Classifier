from flask import Flask, request, render_template
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.image import load_img, img_to_array
import numpy as np
import os
from pathlib import Path
from model.labels import read_class_names, validate_model_class_count

app = Flask(__name__)
model_dir = Path(__file__).resolve().parent / 'model'
classes = read_class_names(model_dir / 'class_names.json')
model = load_model(str(model_dir / 'food_classification_model.h5'))
validate_model_class_count(model, classes)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' not in request.files:
            return 'No file part'
        file = request.files['file']
        if file.filename == '':
            return 'No selected file'
        if file:
            filepath = os.path.join('uploads', file.filename)
            file.save(filepath)
            img = load_img(filepath, target_size=(150, 150))
            x = img_to_array(img)
            x = np.expand_dims(x, axis=0)
            x = x / 255.0
            prediction = model.predict(x)
            predicted_class = classes[int(np.argmax(prediction, axis=1)[0])]
            return f'Predicted class: {predicted_class}'
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
