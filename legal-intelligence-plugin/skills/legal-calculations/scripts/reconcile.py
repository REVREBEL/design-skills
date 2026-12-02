"""Deterministic arithmetic only; does not calculate legal deadlines or entitlements."""
import argparse
import json
from datetime import date, timedelta
from decimal import Decimal, InvalidOperation


def money(gross, deductions):
    values = [Decimal(x) for x in [gross, *deductions]]
    if any(not x.is_finite() or x < 0 for x in values):
        raise ValueError('Provide finite, nonnegative amounts.')
    total = sum(values[1:], Decimal(0))
    return {'gross': str(values[0]), 'deductions': str(total),
            'net': str(values[0] - total), 'scope': 'arithmetic only; no legal or tax determination'}


def interval(start, end):
    return {'start': start, 'end': end, 'elapsed_days': (date.fromisoformat(end)-date.fromisoformat(start)).days,
            'scope': 'calendar arithmetic only; not a legal deadline'}


def add_days(start, days):
    return {'start': start, 'days': days, 'calendar_date': (date.fromisoformat(start)+timedelta(days=days)).isoformat(),
            'scope': 'calendar arithmetic only; not a legal deadline'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='command', required=True)
    m = sub.add_parser('money'); m.add_argument('gross'); m.add_argument('deductions', nargs='*')
    m = sub.add_parser('interval'); m.add_argument('start'); m.add_argument('end')
    m = sub.add_parser('add-days'); m.add_argument('start'); m.add_argument('days', type=int)
    a = p.parse_args()
    try:
        result = money(a.gross, a.deductions) if a.command == 'money' else interval(a.start, a.end) if a.command == 'interval' else add_days(a.start, a.days)
    except (ValueError, InvalidOperation, OverflowError) as exc:
        p.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == '__main__': main()
