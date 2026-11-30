DTS204: CYBER SECURITY IN BUSINESS | NBLD-A2-IR OFFLINE INCIDENT EVIDENCE AND CONTROL VALIDATION
STUDENT PACK | NO VM, SIEM, LAB OR INTERNET CONNECTION REQUIRED

This is a synthetic, common-case learning resource for Assignment 2. No content records an
actual attack. The pack is independently sufficient: do not re-use Assignment 1 lab findings.

FOLDERS
01_Case_Evidence       CSV logs, management/business context, status since A1
02_Validation_Data     fixed test fixtures for BOTH security control validations
03_Editable_Controls   policy and detection rules: BEFORE read-only reference; AFTER edit
04_Offline_Tools       Python (standard library) and Windows PowerShell validators, CSV filter
05_Student_Templates  blank, individually completed evidence matrices and report tables
06_Documentation      step-by-step student guide and Excel/CLI quick reference

CONTROL VALIDATIONS (BOTH REQUIRED; NOT EITHER/OR)
A. PROTECT/PREVENT: test a model access policy using access requests and business rules.
B. DETECT/RESPOND: test a model detection-and-triage rule against sign-in sequences.
For each: run BEFORE -> edit AFTER policy/rule -> run AFTER -> compare preserved outputs.

This is controlled OFFLINE POLICY/RULE VALIDATION. It is NOT evidence that a production
security control was deployed to NBLD. Explain this limitation and propose live verification.
Use only synthetic files; never scan a network or execute offensive tools for this assessment.

COMMANDS from the ZIP extraction folder (Python 3 if installed):
  python 04_Offline_Tools/validate_offline.py --control protect --stage before
  python 04_Offline_Tools/validate_offline.py --control protect --stage after
  python 04_Offline_Tools/validate_offline.py --control detect --stage before
  python 04_Offline_Tools/validate_offline.py --control detect --stage after

Windows PowerShell alternative (where local script execution is permitted):
  powershell -File 04_Offline_Tools/validate_offline.ps1 -Control protect -Stage before
  powershell -File 04_Offline_Tools/validate_offline.ps1 -Control protect -Stage after
  powershell -File 04_Offline_Tools/validate_offline.ps1 -Control detect -Stage before
  powershell -File 04_Offline_Tools/validate_offline.ps1 -Control detect -Stage after

The 3 investigations can use Excel filters, Windows PowerShell Import-Csv, Linux grep, or
Python filter_records.py. No SIEM or installation is assumed.

STUDENT RELEASE NOTE
Read this guide and the Student Offline Guide first. Analyse the incident data in 01;
use 02 and 03 ONLY for separate control-validation tests. Choose Excel, PowerShell
or Python for the three investigations. Complete BOTH control tests using either an
automated validator (Python OR PowerShell) or the no-code manual Excel worksheets.
Do not treat synthetic test labels as evidence that the NBLD incident was malicious.

HASH FILE
SHA256_INPUTS.txt verifies only the unmodified supplied case evidence, fixed test
fixtures and original BEFORE configurations. It deliberately excludes the editable
AFTER configurations and student templates; those are expected to change.
