"""Check class metadata without importing TensorFlow or loading weights."""

import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace

from model.labels import (
    class_names_from_indices,
    read_class_names,
    validate_model_class_count,
    write_class_names,
)


ROOT = Path(__file__).resolve().parents[1]


class ClassLabelsTests(unittest.TestCase):
    def test_checked_in_names_match_dataset_directory_order(self):
        names = read_class_names(ROOT / 'model' / 'class_names.json')
        directories = sorted(
            path.name for path in (ROOT / 'Datasets' / 'Images').iterdir()
            if path.is_dir()
        )
        self.assertEqual(names, directories)

    def test_generator_indices_determine_order(self):
        indices = {'sushi': 1, 'apple_pie': 0}
        self.assertEqual(class_names_from_indices(indices), ['apple_pie', 'sushi'])
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / 'class_names.json'
            write_class_names(path, indices)
            self.assertEqual(read_class_names(path), ['apple_pie', 'sushi'])

    def test_invalid_indices_are_rejected(self):
        for indices in ({}, {'a': 1}, {'a': 0, 'b': 0}, {'a': True}):
            with self.subTest(indices=indices), self.assertRaises(ValueError):
                class_names_from_indices(indices)

    def test_output_count_must_match(self):
        model = SimpleNamespace(output_shape=(None, 2))
        validate_model_class_count(model, ['a', 'b'])
        with self.assertRaises(ValueError):
            validate_model_class_count(model, ['a'])


if __name__ == '__main__':
    unittest.main()
