# Developer guide

## Request flow

The [README launch command](../README.md#run-locally) imports the
[`app` package](../app/__init__.py). Flask normally looks for templates in
`app/templates/`. Setting `template_folder` before the first request lets
Flask find [the form](../templates/index.html) one directory higher.

1. `GET /` renders the form. The browser sends a multipart POST with field
   `file` to `/predict`.
2. [The route](../app/routes.py) checks the filename extension through
   [allowed_file](../app/utils.py). It accepts PNG, JPG, JPEG and GIF
   case-insensitively. It saves the file under `uploads/` before decoding.
3. `predict_food` loads an RGB image, resizes it to 150 × 150, adds a batch
   dimension and divides by 255. The input shape is `(1, 150, 150, 3)`.
4. The helper selects the highest-scoring class along axis 1. The route
   returns its index as JSON. A filename extension alone cannot guarantee a
   decodable image. Decode and prediction exceptions can result in HTTP 500.

The separate [app.py](../app.py) serves the same HTML but handles uploads at
`POST /`. It returns plain text and has just two food names and an ellipsis
in its label list. Higher indices can raise `IndexError`. Submitting the
shared form to this server gives a 404 at `/predict`.

## Train a model

Install the [README dependencies](../README.md#run-locally) first. Training
uses one subdirectory per category in `Datasets/Images/`. The checkout has
101 categories, matching the fixed 101-unit softmax output.

[train.py](../model/train.py) resolves both paths from the working directory.
Run these commands from the repository root in a fresh checkout. The nested
directory handles the script's relative save path. Back up any existing
weights at either location before rerunning.

```sh
cd model
python -c "from pathlib import Path; Path('model').mkdir(exist_ok=True)"
python train.py
cd ..
python -c "from shutil import copyfile; copyfile('model/model/food_classification_model.h5', 'model/food_classification_model.h5')"
```

Only copy after training completes successfully. Running from inside
`model/` lets the script find `../Datasets/Images`. Both servers load the
copied H5 file at import time from the repository root. Restart after changing
weights.

The generator splits off 20% for validation and uses batches of 32. Both
subsets share the same rescaling, shear, zoom and horizontal flip settings.
Three convolution and pooling stages feed a 512-unit dense layer, dropout
and the softmax classifier. Training uses Adam and categorical cross-entropy
for 25 epochs. The final printed accuracy uses the augmented validation
subset. There is no separate test evaluation in the script.

To retain human-readable labels, capture `train_generator.class_indices`
when training. It maps directory names to indices. Invert that mapping for
display and keep it with the matching weights. The script currently saves
only the model.

## HTTP checks

Start the package server as described in the README. Run each command in a
second terminal at the repository root. Use `curl.exe` in Windows PowerShell
if `curl` resolves to a PowerShell alias.

```sh
curl -i http://127.0.0.1:5000/
curl -i -X POST http://127.0.0.1:5000/predict
curl -i -F "file=@README.md" http://127.0.0.1:5000/predict
curl -i -F "file=@Datasets/Images/apple_pie/1005649.jpg" http://127.0.0.1:5000/predict
```

| Request | Expected response |
| --- | --- |
| Form | 200 with an HTML file input |
| Missing field | 400 with `{"error":"No file uploaded"}` |
| Unsupported extension | 400 with `{"error":"Invalid file"}` |
| Sample JPEG | 200 with an integer `predicted_class` from 0 through 100 for the 101-class model |

The JPEG check exercises the pipeline. Assess accuracy separately using
labeled evaluation data. If a valid upload fails, check that `uploads/` is
writable and Pillow is installed. If integer conversion fails, inspect
`int(predicted_class)` in `app/utils.py`. The argmax result is a one-element
array, and some NumPy versions require explicit scalar extraction.
