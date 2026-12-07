import argparse,json,sqlite3
from .store import Store

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--db',default='scope.db')
    s=p.add_subparsers(dest='command',required=True)
    a=s.add_parser('project');a.add_argument('name');a.add_argument('base')
    a=s.add_parser('change');a.add_argument('project',type=int);a.add_argument('description');a.add_argument('hours');a.add_argument('rate')
    a=s.add_parser('decide');a.add_argument('id',type=int);a.add_argument('status',choices=['approved','declined'])
    a=s.add_parser('report');a.add_argument('id',type=int)
    args=p.parse_args();db=Store(args.db)
    try:
        if args.command=='project': print(db.project(args.name,args.base))
        elif args.command=='change': print(db.change(args.project,args.description,args.hours,args.rate))
        elif args.command=='decide': db.decide(args.id,args.status)
        else: print(json.dumps(db.report(args.id),indent=2,ensure_ascii=True))
    except (ValueError,sqlite3.Error) as e: p.exit(1,str(e)+'\n')
    finally: db.db.close()
if __name__=='__main__': main()
