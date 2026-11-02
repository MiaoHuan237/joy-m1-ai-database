"""Small explicit CLI; input content is never evaluated."""
import argparse
import json
import sys
from .core import Store, SafetyError


def main():
    parser=argparse.ArgumentParser(prog='joy-m1')
    commands=parser.add_subparsers(dest='command',required=True)
    check=commands.add_parser('check'); check.add_argument('--scope',default='config/intake-scope.json')
    register=commands.add_parser('register'); register.add_argument('file')
    for name in ('validate','accept'):
        p=commands.add_parser(name); p.add_argument('--scope',default='config/intake-scope.json'); p.add_argument('batch'); p.add_argument('--review',required=name=='accept')
    promote=commands.add_parser('promote'); promote.add_argument('proposal'); promote.add_argument('--approval',required=True)
    query=commands.add_parser('query'); query.add_argument('--dataset',choices=('formal','candidate'),default='formal'); query.add_argument('--search')
    export=commands.add_parser('export'); export.add_argument('output'); export.add_argument('--dataset',choices=('formal','candidate'),default='formal')
    web=commands.add_parser('web-export'); web.add_argument('output')
    backup=commands.add_parser('backup'); backup.add_argument('name')
    restore=commands.add_parser('restore'); restore.add_argument('backup'); restore.add_argument('name')
    args=parser.parse_args(); store=Store()
    try:
        if args.command=='check': result=store.check(args.scope)
        elif args.command=='register': result=store.register(args.file)
        elif args.command=='validate': result=store.validate(args.batch,args.review,args.scope)
        elif args.command=='accept': result={'candidate_path':str(store.accept(args.batch,args.review,args.scope))}
        elif args.command=='promote': result=store.promote(args.proposal,args.approval)
        elif args.command=='query': result=store.query(args.dataset,args.search)
        elif args.command=='export': result={'export_path':str(store.export(args.output,args.dataset))}
        elif args.command=='web-export': result={'export_path':str(store.web_export(args.output))}
        elif args.command=='backup': result={'backup_path':str(store.backup(args.name))}
        else: result={'restored_path':str(store.restore(args.backup,args.name))}
        print(json.dumps(result,ensure_ascii=False,indent=2))
        return 2 if args.command=='validate' and not result['can_accept'] else 0
    except (SafetyError,OSError,ValueError,KeyError,TypeError) as exc:
        print(json.dumps({'error':str(exc)},ensure_ascii=False),file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())
