#!/usr/bin/env python3
"""Local, read-only SQLite evidence collection. Not a full compliance audit."""
import argparse
import datetime
import json
import re
import sqlite3
from pathlib import Path
from contextlib import closing


def connect(path):
    path = Path(path).resolve(strict=True)
    if not path.is_file():
        raise ValueError('Expected an existing database file')
    db = sqlite3.connect(path.as_uri() + '?mode=ro', uri=True, timeout=2)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA query_only=ON')
    db.execute('PRAGMA trusted_schema=OFF')
    # Limit expensive diagnostics. Only fixed queries constructed here are executed.
    budget = [0]
    def stop():
        budget[0] += 1000
        return int(budget[0] > 20_000_000)
    db.set_progress_handler(stop, 1000)
    return db


def ident(name):
    if '\x00' in name:
        raise ValueError('NUL in identifier')
    return '"' + name.replace('"', '""') + '"'


def rows(db, sql, params=()):
    return [dict(r) for r in db.execute(sql, params)]


def collect(db):
    result = {'engine': sqlite3.sqlite_version, 'objects': [], 'tables': [], 'limitations': []}
    result['objects'] = rows(db, 'SELECT type,name,tbl_name,sql FROM main.sqlite_schema ORDER BY type,name')
    for setting in ('schema_version','journal_mode','page_count','page_size','freelist_count','foreign_keys'):
        try: result[setting] = db.execute('PRAGMA main.'+setting).fetchone()[0]
        except (sqlite3.Error, TypeError, IndexError) as e: result['limitations'].append(f'{setting}: {e}')
    result['limitations'].append('foreign_keys is the inspection connection setting, not proof of application enforcement')
    for obj in result['objects']:
        if obj['type'] != 'table' or obj['name'].startswith('sqlite_'): continue
        name = obj['name']; table = {'name':name,'columns':[],'foreign_keys':[],'indexes':[]}
        try:
            table['columns'] = rows(db, 'PRAGMA main.table_xinfo('+ident(name)+')')
            table['foreign_keys'] = rows(db,'PRAGMA main.foreign_key_list('+ident(name)+')')
            table['indexes'] = rows(db,'PRAGMA main.index_list('+ident(name)+')')
            for idx in table['indexes']:
                idx['keys'] = rows(db,'PRAGMA main.index_xinfo('+ident(idx['name'])+')')
        except sqlite3.Error as e: result['limitations'].append(f'{name}: {e}')
        result['tables'].append(table)
    return result


def findings(inv):
    out = []
    def add(control, obj, evidence, recommendation):
        out.append({'control':control,'object':obj,'status':'WARNING','severity':'P2','evidence':evidence,'recommendation':recommendation,'acceptance':'Verify approved semantic name, dependencies and equivalent definitions on an isolated copy.'})
    for t in inv['tables']:
        n=t['name']
        if not re.fullmatch(r'[a-z][a-z0-9]*(?:_[a-z0-9]+)*',n):
            add('DB-NAM-01',n,'Name does not match lower snake_case convention','Confirm canonical vocabulary and approved exceptions before proposing a rename.')
        for idx in t['indexes']:
            if idx.get('origin') != 'c': continue
            if not idx['name'].startswith('idx_'+n+'_'):
                add('DB-NAM-03',idx['name'],f'Catalog owner is {n}; index prefix does not preserve owner','If policy applies, choose idx_'+n+'_<approved_suffix>; preserve uniqueness, key order, expressions, predicates and collation.')
    return out


def profile(db, table):
    catalog = db.execute('SELECT type,sql FROM main.sqlite_schema WHERE name=?',(table,)).fetchone()
    if not catalog or catalog['type']!='table' or table.startswith('sqlite_') or (catalog['sql'] or '').upper().startswith('CREATE VIRTUAL TABLE'):
        raise ValueError('Profile requires a catalog-confirmed ordinary user table')
    cols=rows(db,'PRAGMA main.table_xinfo('+ident(table)+')')
    total=db.execute('SELECT COUNT(*) FROM main.'+ident(table)).fetchone()[0]
    out=[]
    for c in cols:
        if c.get('hidden',0): continue
        field=ident(c['name']); row=db.execute('SELECT COUNT(*)-COUNT('+field+'), COUNT(DISTINCT '+field+'), COALESCE(SUM(CASE WHEN typeof('+field+')=\'text\' AND trim('+field+')=\'\' THEN 1 ELSE 0 END),0) FROM main.'+ident(table)).fetchone()
        out.append({'column':c['name'],'nulls':row[0],'distinct_nonnull':row[1],'blank_text':row[2]})
    return {'table':table,'rows':total,'columns':out,'limitations':['Aggregate-only profile; semantic rules and freshness require separate validation.']}


def signature(inv):
    return {(o['type'],o['name']):(o['tbl_name'],o['sql']) for o in inv['objects']}


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('command', choices=['inventory','audit','profile','compare','integrity'])
    p.add_argument('database'); p.add_argument('--other'); p.add_argument('--table')
    p.add_argument('--allow-scan',action='store_true',help='Authorize potentially expensive read-only checks')
    args=p.parse_args()
    try:
        with closing(connect(args.database)) as db:
            db.execute('BEGIN')
            inv=collect(db)
            if args.command=='inventory': result=inv
            elif args.command=='audit':
                result={'inventory':inv,'findings':findings(inv),'status':'WARNING' if findings(inv) else 'NOT TESTED','limitations':['Only explicit index ownership and basic naming heuristics are automated; all other controls require evidence.']}
            elif args.command=='profile':
                if not args.table or not args.allow_scan: raise ValueError('profile requires --table and --allow-scan')
                result=profile(db,args.table)
            elif args.command=='integrity':
                if not args.allow_scan: raise ValueError('integrity requires --allow-scan')
                check=rows(db,'PRAGMA main.quick_check'); fk=rows(db,'PRAGMA main.foreign_key_check')
                # Avoid returning raw record IDs or individual violation details.
                result={'quick_check':check,'foreign_key_violation_count':len(fk),'status':'PASS' if len(check)==1 and list(check[0].values())==['ok'] and not fk else 'FAIL','limitations':['quick_check is not full integrity_check; application connection enforcement not verified.']}
            else:
                if not args.other: raise ValueError('compare requires --other')
                with closing(connect(args.other)) as other:
                    other.execute('BEGIN'); a,b=signature(inv),signature(collect(other))
                result={'only_first':[list(k) for k in sorted(a.keys()-b.keys())],'only_second':[list(k) for k in sorted(b.keys()-a.keys())],'changed':[list(k) for k in sorted(a.keys()&b.keys()) if a[k]!=b[k]],'limitations':['Exact DDL comparison; formatting changes can appear as drift. Confirm semantic equivalence separately.']}
        result['captured_at']=datetime.datetime.now(datetime.timezone.utc).isoformat()
        print(json.dumps(result,indent=2,ensure_ascii=False)); return 1 if result.get('status')=='FAIL' else 0
    except (OSError,ValueError,sqlite3.Error) as e:
        print(json.dumps({'status':'NOT TESTED','error':str(e)})); return 2


if __name__=='__main__':
    raise SystemExit(main())
