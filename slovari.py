import copy

DELETE = object()         
_snapshots = {}            
_current = {}              
_next_id = 1


def _ensure(store):
    global _next_id
    key = id(store)
    if key not in _current:
        vid = _next_id
        _next_id += 1
        _snapshots[vid] = copy.deepcopy(store)
        _current[key] = vid
    return _current[key]


def commit(store, patch):
    """Применяет patch к store, создаёт новую версию. Возвращает version_id."""
    global _next_id
    cur = _ensure(store)

    changed = False
    for k, v in patch.items():
        if v is DELETE:
            if k in store:
                del store[k]
                changed = True
        else:
            if k not in store or store[k] != v:
                store[k] = v
                changed = True

    if not changed:
        return cur

    vid = _next_id
    _next_id += 1
    _snapshots[vid] = copy.deepcopy(store)
    _current[id(store)] = vid
    return vid


def get(store, version_id):
    """Возвращает независимый глубокий снимок версии."""
    if version_id not in _snapshots:
        raise KeyError(f"version {version_id} does not exist")
    return copy.deepcopy(_snapshots[version_id])


def diff(v_a, v_b):
    """Разница между двумя версиями."""
    if v_a not in _snapshots or v_b not in _snapshots:
        raise KeyError("unknown version")
    a, b = _snapshots[v_a], _snapshots[v_b]

    added   = {k: b[k] for k in b if k not in a}
    removed = {k: a[k] for k in a if k not in b}
    changed = {k: (a[k], b[k]) for k in a if k in b and a[k] != b[k]}
    return {"added": added, "removed": removed, "changed": changed}


def rollback(store, version_id):
    """Откат = новая версия с содержимым version_id. История сохраняется."""
    global _next_id
    if version_id not in _snapshots:
        raise KeyError(f"version {version_id} does not exist")

    snap = copy.deepcopy(_snapshots[version_id])
    store.clear()
    store.update(snap)

    vid = _next_id
    _next_id += 1
    _snapshots[vid] = copy.deepcopy(store)
    _current[id(store)] = vid
    return vid


if __name__ == "__main__":
    store = {}
    v1 = commit(store, {"a": 1, "b": 2})
    v2 = commit(store, {"b": 3, "c": 4})
    v3 = commit(store, {"a": 10})

    print(get(store, v1))  
    print(get(store, v2))  
    print(get(store, v3))  

    print(diff(v1, v2))
    print(diff(v2, v3))

    rollback(store, v1)
    print(store)        

    v4 = commit(store, {"b": DELETE, "d": 5})
    print(get(store, v4))  
    print(diff(v1, v4))
