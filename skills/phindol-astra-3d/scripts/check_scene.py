"""Check unique node names reachable from the default glTF scene."""
import argparse, collections, json, pathlib, struct, sys

def inspect_scene(path, required):
    with path.open('rb') as f:
        if f.read(4) == b'glTF':
            version, size, length, tag = struct.unpack('<III4s', f.read(16))
            if version != 2 or size != path.stat().st_size or tag != b'JSON' or length > size-20:
                raise ValueError('invalid GLB header')
            doc = json.loads(f.read(length))
        else:
            f.seek(0)
            doc = json.load(f)
    def item(items, i):
        if type(i) is not int or not 0 <= i < len(items):
            raise ValueError(f'invalid index {i}')
        return items[i]
    stack = list(item(doc['scenes'], doc.get('scene', 0)).get('nodes', []))
    seen, names = set(), collections.Counter()
    while stack:
        i = stack.pop()
        node = item(doc['nodes'], i)
        if i in seen:
            raise ValueError(f'repeated node index {i}')
        seen.add(i)
        names[node.get('name', '')] += 1
        stack.extend(node.get('children', []))
    failures = {k:names[k] for k in required if names[k] != 1}
    print(json.dumps(dict(nodes=len(seen), unexpected_counts=failures), ensure_ascii=False))
    return int(bool(failures))

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=pathlib.Path)
    parser.add_argument('names', nargs='+')
    args = parser.parse_args()
    try:
        sys.exit(inspect_scene(args.model, args.names))
    except (ValueError, KeyError, TypeError, AttributeError, struct.error, OSError) as exc:
        parser.error(str(exc))
