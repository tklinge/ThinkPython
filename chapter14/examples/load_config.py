"""Load and sanity-check a YAML configuration file.

Chapter 14 worked example: read the chapter's configuration file with
`yaml.safe_load` (the "YAML" section), then check that the keys a
program depends on are present, falling back to defaults for any that
are missing — the same "check before using" pattern the chapter uses
with dictionaries and shelves. Error handling with try/except keeps a
missing config file from crashing the program.

Run from the chapter14 folder so the config path resolves:

    python3 examples/load_config.py
"""

import os

import yaml

CONFIG_FILENAME = os.path.join('examples', 'photo_report_config.yaml')

DEFAULTS: dict = {
    'photo_dir': 'photos',
    'data_dir': 'photo_info',
    'extensions': ['jpg', 'jpeg'],
}


def load_config(filename: str) -> dict:
    """Read a YAML file and return its contents as a dictionary."""
    reader = open(filename, 'r')
    config = yaml.safe_load(reader)
    reader.close()
    return config


def get_setting(config: dict, key: str) -> object:
    """Return config[key] if it exists, otherwise the default for key."""
    if key in config:
        return config[key]
    print(f'Warning: {key!r} is missing from the config; using {DEFAULTS[key]!r}')
    return DEFAULTS[key]


def report(config: dict) -> None:
    """Print the loaded settings and a check of the configured photo directory."""
    photo_dir = get_setting(config, 'photo_dir')
    data_dir = get_setting(config, 'data_dir')
    extensions = get_setting(config, 'extensions')

    print(f'photo_dir:  {photo_dir}')
    print(f'data_dir:   {data_dir}')
    print(f'extensions: {extensions}')

    if os.path.isdir(photo_dir):
        print(f'OK: {photo_dir!r} exists and is a directory.')
    else:
        print(f'Note: {photo_dir!r} does not exist (run from the chapter14 folder).')


if __name__ == '__main__':
    try:
        config = load_config(CONFIG_FILENAME)
    except FileNotFoundError:
        print(f'Error: {CONFIG_FILENAME!r} not found. '
              'Run this from the chapter14 folder.')
    else:
        report(config)
