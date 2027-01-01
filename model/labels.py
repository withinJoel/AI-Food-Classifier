"""Read and write the class order associated with a trained model."""

import json
from pathlib import Path


def _validate_names(names):
    if (not isinstance(names, list) or not names
            or any(not isinstance(name, str) or not name for name in names)
            or len(set(names)) != len(names)):
        raise ValueError('Class names must be a nonempty list of unique strings')
    return names


def class_names_from_indices(class_indices):
    """Convert a Keras directory generator mapping into output-index order."""
    indices = list(class_indices.values())
    if (not indices or any(type(index) is not int for index in indices)
            or sorted(indices) != list(range(len(indices)))):
        raise ValueError('Class indices must be unique and contiguous from zero')
    return _validate_names(sorted(class_indices, key=class_indices.get))


def read_class_names(path):
    return _validate_names(json.loads(Path(path).read_text(encoding='utf-8')))


def write_class_names(path, class_indices):
    names = class_names_from_indices(class_indices)
    Path(path).write_text(json.dumps(names, indent=2) + '\n', encoding='utf-8')


def validate_model_class_count(model, class_names):
    """Fail at startup if the model output cannot match the label file."""
    if model.output_shape[-1] != len(class_names):
        raise ValueError(
            f'Model has {model.output_shape[-1]} outputs but '
            f'{len(class_names)} class names were provided'
        )
