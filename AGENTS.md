# Working on AI-Food-Classifier

Use this file as the shared guide for coding agents. Keep tool-specific files as
pointers here. Start with [the README](README.md) for setup and
[the developer guide](docs/development.md) for training and verification.

## Choose the right code path

- For the upload form, follow `templates/index.html` → `app/routes.py` →
  `app/utils.py`. The package initializes Flask in `app/__init__.py`.
  Keep the multipart field `file`, the form action `/predict` and the JSON
  response in sync. The success value is an integer class index.
- `python app.py` runs a separate Flask app. It accepts POST at `/` and
  uses a placeholder label list. Changes to one app do not update the other.
  State which entry point you changed and check both when editing the template.
- For model changes, inspect `model/train.py` and both inference paths.
  Preserve RGB input at 150 × 150 and scale pixels by 1/255 exactly once.
  Check the output width against the training folders and use the trained
  generator's class mapping for labels.

## Work and verification

- Limit searches to source and docs unless you need the images. Avoid bulk
  changes to `Datasets/Images/`. Keep local uploads, virtual environments and
  generated weights out of commits unless explicitly requested.
- Importing either Flask app loads the H5 file. Running or importing
  `model/train.py` starts a 25-epoch training job. Use the syntax check below
  for lightweight verification. Run training only when the task calls for it.
- Run from the repository root with the project environment active.

  ```sh
  python -m compileall -q app.py app model/train.py
  git diff --check
  ```

- For route changes, run the [HTTP checks](docs/development.md#http-checks)
  with a trusted model. For training changes, check input and output shapes,
  class order and where the artifact is written. Report what ran and any
  missing prerequisites. Syntax checks alone do not verify predictions.
- Update the developer guide when paths, commands or response formats change.
