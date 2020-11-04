import json
import os

DEFAULTS = {
    'prefix': '!',
    'owner_ids': [],
    'log_channel_name': 'mod-logs',
    'warn_limit': 3,
    'welcome_channel_name': 'general'
}


def load_config(path='config.json'):
    config = dict(DEFAULTS)

    if os.path.exists(path):
        with open(path, 'r') as config_file:
            data = json.load(config_file)
            config.update(data)

    return config

# polish
