"""Offline CSV query: python filter_records.py source.csv field=value [field=value...] --output result.csv"""
import csv,sys,pathlib

def main():
 args=sys.argv[1:]
 if not args or '--output' not in args:
  print('Usage: python filter_records.py <input.csv> field=value [field=value ...] --output <output.csv>')
  sys.exit(2)
 idx=args.index('--output')
 if idx+1>=len(args):sys.exit('Missing output path')
 source=pathlib.Path(args[0]); terms=args[1:idx];dest=pathlib.Path(args[idx+1])
 if not terms:sys.exit('Provide at least one field=value condition')
 conditions=[]
 for t in terms:
  if '=' not in t:sys.exit('Invalid condition: '+t)
  k,v=t.split('=',1);conditions.append((k,v))
 with source.open(encoding='utf-8-sig',newline='') as f:
  rdr=csv.DictReader(f)
  for k,v in conditions:
   if k not in rdr.fieldnames:sys.exit(f'Unknown field {k}. Fields: {rdr.fieldnames}')
  hits=[row for row in rdr if all(row[k].casefold()==v.casefold() for k,v in conditions)]
 dest.parent.mkdir(parents=True,exist_ok=True)
 with dest.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=rdr.fieldnames);w.writeheader();w.writerows(hits)
 print(f'{len(hits)} matching records saved to {dest}')

if __name__=='__main__':main()
