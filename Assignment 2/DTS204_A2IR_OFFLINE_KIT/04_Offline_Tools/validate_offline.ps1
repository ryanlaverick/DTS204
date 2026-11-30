<#[.SYNOPSIS] Offline NBLD validation using built-in Windows PowerShell; no external packages/network.
.EXAMPLE
powershell -File .\04_Offline_Tools\validate_offline.ps1 -Control protect -Stage before
#>
param([ValidateSet('protect','detect')][string]$Control='protect', [ValidateSet('before','after')][string]$Stage='before')
$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$out=Join-Path $root 'student_outputs'; New-Item -ItemType Directory -Path $out -Force | Out-Null
function M($policy,$test) {
 foreach($k in @('account_kind','role','resource','action')) {if($policy.$k -ne 'ANY' -and $policy.$k -ne $test.$k){return $false}}
 return ($policy.mfa_required -eq 'ANY' -or $policy.mfa_required -eq $test.mfa_observed)
}
if($Control -eq 'protect') {
 $name=if($Stage -eq 'before'){'prevent_policy_before.csv'}else{'prevent_policy_after_EDIT_ME.csv'}
 $pol=Import-Csv (Join-Path $root ('03_Editable_Controls/'+$name)) | Sort-Object -Property @{Expression={[int]$_.priority}} -Descending
 $tests=Import-Csv (Join-Path $root '02_Validation_Data/prevent_access_test_cases.csv')
 $results=foreach($t in $tests){
  $rule=$pol | Where-Object {M $_ $t} | Select-Object -First 1
  $obs=if($null -ne $rule){$rule.decision}else{'DENY'}
  [pscustomobject]@{test_id=$t.test_id; observed_decision=$obs; business_expected=$t.business_expected; pass_or_fail=if($obs -eq $t.business_expected){'PASS'}else{'FAIL'}; matched_rule=if($null -ne $rule){$rule.rule_id}else{'DEFAULT_DENY'}}
 }
 $path=Join-Path $out ('PROTECT_'+$Stage+'_PS.csv')
} else {
 $name=if($Stage -eq 'before'){'detect_rule_before.json'}else{'detect_rule_after_EDIT_ME.json'}
 $config=Get-Content (Join-Path $root ('03_Editable_Controls/'+$name)) -Raw | ConvertFrom-Json
 $tests=Import-Csv (Join-Path $root '02_Validation_Data/detect_signin_test_cases.csv')
 $labels=Import-Csv (Join-Path $root '02_Validation_Data/detect_alert_expectations.csv')
 $results=foreach($lab in $labels) {
  $case=@($tests | Where-Object test_id -eq $lab.test_id)
  $hit=$false
  foreach($s in $case | Where-Object result -eq 'SUCCESS'){
   if($config.require_no_mfa -and $s.mfa_observed -ne 'no'){continue}
   $ts=[datetimeoffset]::Parse($s.timestamp_utc)
   $fails=@($case | Where-Object {
    $_.result -eq 'FAILURE' -and $_.account -eq $s.account -and $_.source_ip -eq $s.source_ip -and
    ((($ts-[datetimeoffset]::Parse($_.timestamp_utc)).TotalMinutes) -ge 0) -and
    ((($ts-[datetimeoffset]::Parse($_.timestamp_utc)).TotalMinutes) -le [int]$config.lookback_minutes)
   })
   if($fails.Count -ge [int]$config.min_failures){$hit=$true;break}
  }
  $observed=if($hit){'ALERT'}else{'NO_ALERT'}
  [pscustomobject]@{test_id=$lab.test_id;rule_result=$observed;desired_rule_result=$lab.desired_rule_result;pass_or_fail=if($observed -eq $lab.desired_rule_result){'PASS'}else{'FAIL'}}
 }
 $path=Join-Path $out ('DETECT_'+$Stage+'_PS.csv')
}
$results | Export-Csv $path -NoTypeInformation -Encoding UTF8
$pass=@($results | Where-Object pass_or_fail -eq 'PASS').Count
Write-Output "$($Control.ToUpper())/$Stage: $pass/$($results.Count) tests passed. Output: $path"
