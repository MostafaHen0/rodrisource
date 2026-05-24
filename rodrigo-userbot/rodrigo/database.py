import json
import os

DB_PATH = "rodrigo_db.json"

def _load():
    if not os.path.exists(DB_PATH):
        return {}
    with open(DB_PATH, "r") as f:
        return json.load(f)

def _save(data):
    with open(DB_PATH, "w") as f:
        json.dump(data, f, indent=2)

class Database:
    @staticmethod
    def get(key, default=None):
        data = _load()
        return data.get(key, default)

    @staticmethod
    def set(key, value):
        data = _load()
        data[key] = value
        _save(data)

    @staticmethod
    def delete(key):
        data = _load()
        data.pop(key, None)
        _save(data)

    @staticmethod
    def get_all():
        return _load()

    @staticmethod
    def get_note(chat_id, name):
        data = _load()
        notes = data.get(f"notes_{chat_id}", {})
        return notes.get(name)

    @staticmethod
    def save_note(chat_id, name, content):
        data = _load()
        key = f"notes_{chat_id}"
        if key not in data:
            data[key] = {}
        data[key][name] = content
        _save(data)

    @staticmethod
    def del_note(chat_id, name):
        data = _load()
        key = f"notes_{chat_id}"
        if key in data:
            data[key].pop(name, None)
        _save(data)

    @staticmethod
    def get_notes(chat_id):
        data = _load()
        return data.get(f"notes_{chat_id}", {})

    @staticmethod
    def get_warns(chat_id, user_id):
        data = _load()
        return data.get(f"warns_{chat_id}_{user_id}", 0)

    @staticmethod
    def add_warn(chat_id, user_id):
        data = _load()
        key = f"warns_{chat_id}_{user_id}"
        data[key] = data.get(key, 0) + 1
        _save(data)
        return data[key]

    @staticmethod
    def reset_warns(chat_id, user_id):
        data = _load()
        data[f"warns_{chat_id}_{user_id}"] = 0
        _save(data)

    @staticmethod
    def get_welcome(chat_id):
        data = _load()
        return data.get(f"welcome_{chat_id}")

    @staticmethod
    def set_welcome(chat_id, text):
        data = _load()
        data[f"welcome_{chat_id}"] = text
        _save(data)

    @staticmethod
    def get_goodbye(chat_id):
        data = _load()
        return data.get(f"goodbye_{chat_id}")

    @staticmethod
    def set_goodbye(chat_id, text):
        data = _load()
        data[f"goodbye_{chat_id}"] = text
        _save(data)

    @staticmethod
    def get_rules(chat_id):
        data = _load()
        return data.get(f"rules_{chat_id}")

    @staticmethod
    def set_rules(chat_id, text):
        data = _load()
        data[f"rules_{chat_id}"] = text
        _save(data)

    @staticmethod
    def get_filters(chat_id):
        data = _load()
        return data.get(f"filters_{chat_id}", {})

    @staticmethod
    def add_filter(chat_id, keyword, response):
        data = _load()
        key = f"filters_{chat_id}"
        if key not in data:
            data[key] = {}
        data[key][keyword.lower()] = response
        _save(data)

    @staticmethod
    def del_filter(chat_id, keyword):
        data = _load()
        key = f"filters_{chat_id}"
        if key in data:
            data[key].pop(keyword.lower(), None)
        _save(data)

    @staticmethod
    def get_gban(user_id):
        data = _load()
        return data.get(f"gban_{user_id}", False)

    @staticmethod
    def set_gban(user_id, reason=""):
        data = _load()
        data[f"gban_{user_id}"] = reason or True
        _save(data)

    @staticmethod
    def del_gban(user_id):
        data = _load()
        data.pop(f"gban_{user_id}", None)
        _save(data)

    @staticmethod
    def get_all_gbans():
        data = _load()
        return {k: v for k, v in data.items() if k.startswith("gban_")}

    @staticmethod
    def get_afk(user_id):
        data = _load()
        return data.get(f"afk_{user_id}")

    @staticmethod
    def set_afk(user_id, reason=""):
        data = _load()
        data[f"afk_{user_id}"] = reason or "غايب"
        _save(data)

    @staticmethod
    def del_afk(user_id):
        data = _load()
        data.pop(f"afk_{user_id}", None)
        _save(data)

    @staticmethod
    def get_blacklist(chat_id):
        data = _load()
        return data.get(f"blacklist_{chat_id}", [])

    @staticmethod
    def add_blacklist(chat_id, word):
        data = _load()
        key = f"blacklist_{chat_id}"
        if key not in data:
            data[key] = []
        if word not in data[key]:
            data[key].append(word)
        _save(data)

    @staticmethod
    def del_blacklist(chat_id, word):
        data = _load()
        key = f"blacklist_{chat_id}"
        if key in data and word in data[key]:
            data[key].remove(word)
        _save(data)

    @staticmethod
    def get_sudo_users():
        data = _load()
        return data.get("sudo_users", [])

    @staticmethod
    def add_sudo(user_id):
        data = _load()
        sudos = data.get("sudo_users", [])
        if user_id not in sudos:
            sudos.append(user_id)
        data["sudo_users"] = sudos
        _save(data)

    @staticmethod
    def del_sudo(user_id):
        data = _load()
        sudos = data.get("sudo_users", [])
        if user_id in sudos:
            sudos.remove(user_id)
        data["sudo_users"] = sudos
        _save(data)
