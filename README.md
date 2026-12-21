# AI-Food-Classifier

This Flask project uses a TensorFlow/Keras convolutional network to classify
food photos across 101 categories. The upload form sends one image to
`POST /predict`. The package returns a class index such as
`{"predicted_class": 0}`. The browser displays the JSON directly.

**A fresh checkout needs trained weights.** The repository includes the
training images and script. Supply a trusted compatible model at
`model/food_classification_model.h5` or follow the
[training instructions](docs/development.md#train-a-model).

## Run locally

From the repository root, create a Python environment compatible with the
pins in [requirements.txt](requirements.txt).

```sh
python -m venv .venv
```

Activate it with `.\.venv\Scripts\Activate.ps1` in PowerShell or
`source .venv/bin/activate` in Bash. Install Pillow for image loading alongside
the pinned dependencies. Once the weights are in place, start the package app.

```sh
python -m pip install -r requirements.txt Pillow
python -c "from pathlib import Path; Path('uploads').mkdir(exist_ok=True)"
python -c "from app import app; app.template_folder='../templates'; app.run()"
```

Open [the upload form](http://127.0.0.1:5000/) and select a local JPEG or PNG.
The launch command points Flask at the shared template directory.
`python app.py` runs a separate prototype whose routes differ from the form.

Use trusted local files only. Both apps save uploads under client-supplied
names and leave them on disk. Reusing a name can overwrite a file.

See the [developer guide](docs/development.md) for the model pipeline,
HTTP examples and troubleshooting. Coding assistants should start with
[AGENTS.md](AGENTS.md).

## Support
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-Donate-orange?style=for-the-badge&logo=buy-me-a-coffee)](https://www.buymeacoffee.com/withinjoel)

Made with 💖 by Joel Jolly.
