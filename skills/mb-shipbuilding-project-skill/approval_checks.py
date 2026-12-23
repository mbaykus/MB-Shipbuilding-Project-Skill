"""Read-only evidence checks / Salt okunur kanıt kontrolleri.

Inputs are pre-verified, same-hull facts for one subject and revision.
Girdiler aynı tekne, konu ve revizyon için önceden doğrulanmış bilgilerdir.
"""
from datetime import date
from graphlib import TopologicalSorter


def known(value):
    return isinstance(value,str) and value.strip().casefold().replace('i\u0307','i') not in (
        '', 'tbd', 'unknown', 'n/a', '-', '—', '–', 'bilinmiyor', 'pending', 'bekleniyor',
        'onay bekliyor', 'beklemede', 'awaiting approval', 'not provided', 'yok',
        'bekliyor', 'none', '?', 'yapılacak')


def hold_point(row):
    return ' '.join((row.get('Point type') or '').casefold().replace('ı','i').replace('i\u0307','i').split()) in {
        'h','hp','hold','hold point','bekleme noktasi'}


def age(cutoff, started=None, due=None):
    """Elapsed and late calendar days for one open attempt / Bekleme ve gecikme."""
    if started and started > cutoff:
        raise ValueError("future start")
    return ((cutoff - started).days if started else None,
            max(0, (cutoff - due).days) if due else None)


def valid_delegate(step, decision):
    grant = step.get("delegation") or {}
    when = decision.get("date")
    return bool(known(grant.get("reference")) and grant.get("revoked") is False
                and grant.get("principal") == step["party"]
                and grant.get("step") == step["id"]
                and grant.get("delegate") == decision.get("signer")
                and isinstance(when, date)
                and grant.get("start") and grant.get("end")
                and grant["start"] <= when <= grant["end"])


def assess(steps):
    """Summarize evidence only. No operational release or write capability."""
    index = {}
    for step in steps:
        key = step["id"]
        if not known(key) or key in index:
            raise ValueError("missing or duplicate step")
        index[key] = step
    graph = {key: tuple(step.get("after", ())) for key, step in index.items()}
    if any(parent not in index for parents in graph.values() for parent in parents):
        raise ValueError("unknown predecessor")
    result = {}
    latest = {}
    cleared = {}
    for key in TopologicalSorter(graph).static_order():
        step = index[key]
        hold = hold_point({'Point type':step.get('point')})
        decision = step.get("decision") or {}
        parents = graph[key]
        prior = max((latest[p] for p in parents), default=date.min)
        latest[key] = prior
        parents_ready = all(cleared[p] for p in parents)
        if step.get("applies") is False and known(step.get("exclusion_ref")):
            status = "excluded"
        elif step.get("applies") is not True or not known(step.get("authority_ref")):
            status = "unverified"
        elif not parents_ready:
            status = "predecessor pending"
        elif not all(known(step.get(k)) for k in ("party", "revision", "action")):
            status = "unverified"
        elif not decision:
            status = "awaiting release" if hold else "pending"
        elif (not known(decision.get("reference")) or not known(decision.get("signer"))
              or not isinstance(decision.get("date"), date)
              or decision["date"] < prior
              or decision.get("revision") != step["revision"]
              or decision.get("step") != key
              or (decision["signer"] != step["party"] and not valid_delegate(step, decision))):
            status = "unverified"
        elif decision.get("outcome") in ("rejected", "failed"):
            status = "blocked"
        elif (decision.get("outcome") != "accepted" or decision.get("conditions_open") is not False
              or decision.get("action") != step["action"]
              or (hold and step["action"] != "release")):
            status = "pending"
        else:
            latest[key] = decision["date"]
            status = "documented"
        # An exclusion covers only this step. Earlier holds remain effective.
        cleared[key] = parents_ready and status in ("documented", "excluded")
        result[key] = status
    return result
