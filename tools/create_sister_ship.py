"""Use a reviewed definition list only. Never read a live sister hull tree."""
import argparse
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
DEFINITIONS = {'folders','reports','milestones','fields','activities','inspection',
               'requirements','workflow','equipment','calendar','codes','modules'}
CANDIDATES = {'milestones','inspection','requirements','workflow','equipment','calendar'}


def identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,63}', value):
        raise ValueError('Expected a simple identifier')
    return value


def standard(data):
    if set(data) != {'name','revision','definitions'} or not isinstance(data['definitions'],dict):
        raise ValueError('Supply a reviewed template, never project records')
    identifier(data['name'])
    if not re.fullmatch(r'[0-9]+(?:\.[0-9]+)*',data['revision']):
        raise ValueError('Invalid template revision')
    for key,values in data['definitions'].items():
        if key not in DEFINITIONS or not isinstance(values,list):
            raise ValueError(key)
        for value in values:
            identifier(value)
        if len(values)!=len(set(values)):
            raise ValueError('Repeated definition')
    return data
