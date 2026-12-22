"""Small pure checks on authorized, sanitized inputs only."""


def compare(reference, candidate):
    result = {}
    for key in sorted(reference.keys() | candidate.keys()):
        old, new = reference.get(key), candidate.get(key)
        if old in (None, '', 'TBD') or new in (None, '', 'TBD'):
            result[key] = 'verify'
        elif old != new:
            result[key] = 'changed'
    return result
