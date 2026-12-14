import copy

history = {}
version = 1

def commit(store, patch):
    global version

    for key, value in patch.items():
        if value is None:
            store.pop(key, None)
        else:
            store[key]=value

    vid = version
    history[vid] = copy.deepcopy(store)
    version += 1 
    return vid

def get(store, version_id):
    return copy.deepcopy(history[version_id])

def diff(v_a, v_b):
    a = history[v_a]
    b = history[v_b]

    added = {}
    removed = {}
    changed = {}

    for key in b:
        if key not in a:
            added[key] = b[key]
        elif a[key] != b[key]:
            changed[key] = (a[key], b[key])

    for key in a:
        if key not in b:
            removed[key] = a[key]

    return {'added': added, 'removed': removed, 'changed': changed}

def rollback(store, version_id):
    snapshot = copy.deepcopy(history[version_id])
    store.clear()
    store.update(snapshot)

store = {}

v1 = commit(store, {"a": 1, "b": 2})
# store теперь {'a': 1, 'b': 2}, history[1] = копия

v2 = commit(store, {"b": 3, "c": 4})
# store теперь {'a': 1, 'b': 3, 'c': 4}, history[2] = копия

v3 = commit(store, {"a": 10})
# store теперь {'a': 10, 'b': 3, 'c': 4}, history[3] = копия

print(get(store, v1))  # {'a': 1, 'b': 2}
print(get(store, v2))  # {'a': 1, 'b': 3, 'c': 4}
print(get(store, v3))  # {'a': 10, 'b': 3, 'c': 4}

print(diff(v1, v2))
# {'added': {'c': 4}, 'removed': {}, 'changed': {'b': (2, 3)}}

print(diff(v2, v3))
# {'added': {}, 'removed': {}, 'changed': {'a': (1, 10)}}

rollback(store, v1)
print(store)  # {'a': 1, 'b': 2}
