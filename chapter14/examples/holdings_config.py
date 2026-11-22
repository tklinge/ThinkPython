"""Holdings config: reading the archive's own settings file.

Chapter 14 worked example. The archive's programs do not hard-code where
the collection lives; they read it from a YAML file the archivist can
edit. Which directory holds the digitised photographs, where the derived
data goes, which filename extensions count as an image. Two lessons live
here, and they are the uncomfortable half of working with configuration:

- a file you read can be **missing keys** -- so every lookup either
  supplies a documented default or says out loud that it is using one;
- a file you read can be **missing entirely** -- which is what
  `try`/`except` is for, and what this chapter adds.

Run from the chapter14 folder so the config path resolves:

    python3 examples/holdings_config.py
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
    """Read a YAML file and return its contents as a dictionary.

    `yaml.safe_load` rather than `yaml.load`: a settings file is data, and
    safe_load will not let it turn into objects.
    """
    reader = open(filename, 'r')
    config = yaml.safe_load(reader)
    reader.close()
    return config


def missing_keys(config: dict, required: list[str]) -> list[str]:
    """Return the required keys that config does not have, in the order asked.

    Checking before using is the same habit as `get` with a default; it is
    just worth doing in one place so the report names every gap at once.

    >>> missing_keys({'photo_dir': 'photos'}, ['photo_dir', 'data_dir'])
    ['data_dir']
    >>> missing_keys({'a': 1, 'b': 2}, ['a', 'b'])
    []
    """
    absent: list[str] = []
    for key in required:
        if key not in config:
            absent.append(key)
    return absent


def get_setting(config: dict, key: str) -> object:
    """Return config[key] if it exists, otherwise the default for key.

    A default that arrives silently is worse than no default, so the
    fallback prints which key was missing.
    """
    if key in config:
        return config[key]
    print(f'Warning: {key!r} is missing from the config; using {DEFAULTS[key]!r}')
    return DEFAULTS[key]


def report(config: dict) -> None:
    """Print the loaded settings and a check of the configured photo directory."""
    gaps = missing_keys(config, list(DEFAULTS))
    if gaps:
        print(f'Config is missing {len(gaps)} key(s): {gaps}')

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
        print('Archive settings')
        report(config)
