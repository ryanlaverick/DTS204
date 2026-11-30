"""Offline deterministic NBLD-A2-IR control validation; standard library only, no network or admin rights."""
import argparse,csv,json, pathlib,datetime,collections
ROOT=pathlib.Path(__file__).resolve().parent.parent

def readcsv(p):
 with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def savecsv(path,headers,rows):
 path.parent.mkdir(parents=True,exist_ok=True)
 with path.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=headers);w.writeheader();w.writerows(rows)
def evaluate_access(req,rules):
 for r in sorted(rules,key=lambda x:int(x['priority']),reverse=True):
  if all(r[key] in ('ANY',req[lookup]) for key,lookup in [('account_kind','account_kind'),('role','role'),('resource','resource'),('action','action')]) and r['mfa_required'] in ('ANY',req['mfa_observed']):
   return r['decision'],r['rule_id']
 return 'DENY','DEFAULT_DENY'
def validate_prevent(stage,output):
 file='prevent_policy_before.csv' if stage=='before' else 'prevent_policy_after_EDIT_ME.csv'
 rules=readcsv(ROOT/'03_Editable_Controls'/file)
 tests=readcsv(ROOT/'02_Validation_Data/prevent_access_test_cases.csv')
 decisions=[]
 for r in tests:
  observed,rule=evaluate_access(r,rules)
  decisions.append({'test_id':r['test_id'],'account':r['account'],'role':r['role'],'resource':r['resource'],'action':r['action'],'mfa_observed':r['mfa_observed'],'observed_decision':observed,'business_expected':r['business_expected'],'pass_or_fail':'PASS' if observed==r['business_expected'] else 'FAIL','matched_rule':rule})
 dest=output/f'PROTECT_{stage}.csv'
 savecsv(dest,list(decisions[0]),decisions)
 passes=sum(r['pass_or_fail']=='PASS' for r in decisions)
 print(f'PROTECT/{stage}: {passes}/{len(decisions)} tests meet stated business requirements; results: {dest}')
 return passes,len(decisions)
def parse_utc(s):return datetime.datetime.fromisoformat(s.replace('Z','+00:00'))
def detect_case(rows, config):
 mfa_required=config['require_no_mfa'];need_success=config['require_success'];n=int(config['min_failures']);window=int(config['lookback_minutes'])
 rows=sorted(rows,key=lambda r:r['timestamp_utc'])
 for success in rows:
  if success['result']!='SUCCESS':continue
  if mfa_required and success['mfa_observed']!='no':continue
  t=parse_utc(success['timestamp_utc'])
  failures=[r for r in rows if r['result']=='FAILURE' and 0 <= (t-parse_utc(r['timestamp_utc'])).total_seconds() <= window*60 and all(r[k]==success[k] for k in config.get('group_by',['account','source_ip']))]
  if len(failures)>=n:return 'ALERT',f'{len(failures)} prior failure(s) within {window} min; followed by no-MFA success'
 return 'NO_ALERT',f'No sequence meets threshold={n}, window={window}, require_no_mfa={mfa_required}'
def validate_detect(stage,output):
 file='detect_rule_before.json' if stage=='before' else 'detect_rule_after_EDIT_ME.json'
 config=json.loads((ROOT/'03_Editable_Controls'/file).read_text(encoding='utf-8'))
 if int(config['min_failures'])<1 or int(config['lookback_minutes'])<1:raise ValueError('Threshold and lookback must be positive')
 tests=readcsv(ROOT/'02_Validation_Data/detect_signin_test_cases.csv'); labels=readcsv(ROOT/'02_Validation_Data/detect_alert_expectations.csv')
 bycase=collections.defaultdict(list)
 for r in tests:bycase[r['test_id']].append(r)
 decisions=[]
 for lab in labels:
  observed,explanation=detect_case(bycase[lab['test_id']],config)
  decisions.append({'test_id':lab['test_id'],'rule_result':observed,'desired_rule_result':lab['desired_rule_result'],'pass_or_fail':'PASS' if observed==lab['desired_rule_result'] else 'FAIL','explanation':explanation,'case_reason':lab['rationale']})
 dest=output/f'DETECT_{stage}.csv';savecsv(dest,list(decisions[0]),decisions)
 passes=sum(r['pass_or_fail']=='PASS' for r in decisions)
 print(f'DETECT/{stage}: {passes}/{len(decisions)} scenarios meet detection-rule acceptance targets; results: {dest}')
 return passes,len(decisions)
def main():
 p=argparse.ArgumentParser(description='Local deterministic CSV-based security-control test, no live lab')
 p.add_argument('--control',required=True,choices=['protect','detect'])
 p.add_argument('--stage',required=True,choices=['before','after'])
 p.add_argument('--output',default='student_outputs')
 a=p.parse_args();dest=ROOT/a.output
 if a.control=='protect':validate_prevent(a.stage,dest)
 else:validate_detect(a.stage,dest)
if __name__=='__main__':main()
