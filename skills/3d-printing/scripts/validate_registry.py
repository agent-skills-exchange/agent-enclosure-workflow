"""Validate explicitly supplied inventory data; no implicit host path or writes."""
import argparse
import json
from pathlib import Path
import sys

STATUSES = {'boxed', 'open', 'loaded', 'empty'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def obj(value):
    require(isinstance(value, dict), 'Expected an object')
    return value


def items(value):
    require(isinstance(value, list), 'Expected a list')
    return value


def label(value):
    require(isinstance(value, str) and bool(value.strip()), 'Expected a nonempty label')
    return value


def validate(data, loaded_key):
    obj(data)
    label(loaded_key)
    require(type(data.get('version')) is int and data['version'] >= 2, 'Expected version >=2')
    label(data.get('updated'))
    owned = items(data.get('owned'))
    require(bool(owned), 'Owned inventory cannot be empty')
    by_name = {}
    count = 0
    for item in owned:
        obj(item)
        name = label(item.get('name'))
        require(name not in by_name, 'Duplicate owned name')
        require(item.get('status') in STATUSES, 'Invalid stock status')
        require(type(item.get('available')) is bool, 'Availability must be boolean')
        quantity = item.get('quantity', 1)
        require(type(quantity) is int and quantity > 0, 'Quantity must be a positive integer')
        require(item['status'] != 'empty' or not item['available'], 'Empty stock cannot be available')
        by_name[name] = item
        count += quantity
    summary = obj(data.get('inventorySummary'))
    for key, expected in [('uniqueSkus', len(owned)), ('spoolCountKnown', count)]:
        require(type(summary.get(key)) is int and summary[key] == expected, 'Inventory total mismatch')
    require(loaded_key in summary, 'Selected loaded-state key is missing')
    loaded = obj(summary[loaded_key])
    slots = list(items(loaded.get('ams', [])))
    external = obj(loaded.get('external', {}))
    if external:
        slots.append(external)
    for slot in slots:
        obj(slot)
        name = label(slot.get('name'))
        require(name in by_name, 'Loaded state refers to unknown stock')
        require(by_name[name]['status'] == 'loaded' and by_name[name]['available'],
                'Loaded stock must be marked loaded and available')
    seen = set()
    for project in items(data.get('projectColourMaps', [])):
        obj(project)
        identity = label(project.get('id'))
        require(identity not in seen, 'Duplicate project id')
        seen.add(identity)
        for colour in items(project.get('colours', [])):
            obj(colour)
            best = colour.get('ownedBest')
            if best is not None:
                require(isinstance(best, str) and best in by_name, 'Project refers to unknown stock')
    return {'unique_skus': len(owned), 'spools': count}


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, 'Duplicate JSON field')
        result[key] = value
    return result


def constant(_value):
    raise ValueError('Nonfinite JSON constant')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--loaded-key', required=True)
    args = parser.parse_args(argv)
    try:
        with args.input.open(encoding='utf-8') as stream:
            data = json.load(stream, object_pairs_hook=unique, parse_constant=constant)
        result = validate(data, args.loaded_key)
    except (OSError, ValueError, TypeError, UnicodeError):
        print(json.dumps({'valid': False, 'error': 'Invalid or unreadable inventory'}))
        return 1
    print(json.dumps(dict(valid=True, **result)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
