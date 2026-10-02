Connectivity -> Security
Connectivity asks: can systems communicate?
Security asks: should they communicate? under what conditions? how is this monitored?
Aim is not to block all traffic, but to permit justified business flows safely

Network CIA
Confidentiality: prevent unauthorised disclosure of traffic, credentials, or data
Integrity: Protect traffic, routing, records and systems from unauthorised alteration
Availability - Keep authorised services reachable when needed

Modern Attack Surface
Internet-facing Services - Web, VPN, remote admin, portals
Cloud/SaaS - Identity, API, configuration risks
Wireless and mobile - Guests, BYOD, roaming, endpoints
Suppliers - Third-party access and shared responsibilities
Legacy protocols - Old or plaintext services still in use
Human behaviour - Phishing, workarounds, insecure sharing

Defence in depth
Prevent - reduce obvious exposure
Control - permit only justified access
Detect - notice suspicious behaviour
Repond - contain and recover
Improve - upate policy and design

Segmentation and blast radius
Segmentation separated systems by business role, sensitivity, access need
Aim to reduce blast radius if one account, device, or service is compromised
Examples: guest wifi separate from finance; admin networks separate from user networks, servers separated by function

Firewalls and policy
Firewall is not just a device, it enforces policy about allowed and denied communication
Good firewall rules are specific, source destination, service, purpose, owner and review date
Risky rule is broad, permanent, and undocumented

Firewall Rule Lifecycle
1. Need - what business service requires access?
2. Policy - what should be allowed/denied?
3. Rule - translate into source/destination/port
4. Log - record permit/deny and anomalies
5. Review - retire or adjust when need changes

Rule Quality            -           Weak Rule           -           Stronger Rule
Source                              Any                             HR Subnet only
Destination                         Any                             Payroll application server
Service                             Any                             TCP 443 only
Purpose                             Not recorded                    HR payroll access
Review                              Never                           Quarterly/owner approval

Logging and firewall review
Firewall logs can show allowed traffic, blocked attempts, policy violations and abnormal connection patterns
Rule reviews ask: is this rule still required? is it too broad? does it match documented business need?
Monitoring turns firewall policy from a one-time configuration into an assurance process

Secure Protocol Choices
Use Case            -           Avoid/Legacy            -           Preferred Direction
Web Access                      HTTP                                HTTPS/TLS
File Transfer                   FTP                                 SFTP/FTPS/cloud manged secure sharing
Remote Admin                    Telnet/open RDP                     SSH/VPN/privileged access management
Email                           Unprotected authentication          Modern auth, MFA, secure mail controls

Wireless and Guest Networks
Wi-Fi expands the network beyond cables and rooms, so access design matters
Guest networks should be separated from internal services unless there is a clear controlled need
Wireless security includes authentication, encryption, device onboarding, monitoring and policy

Remote Access + Zero Trust
Remote access should not rely only on inside vs outside the network
Zero Trust asks: who is the user? what is the device? what is being accessed? what risk signals exist?
MFA, device posture, conditional access, and least privilege support safer remote working

Network access control
Network access control (NAC) helps decide which devices can connect and what access they receive
It can support onboarding, segmentation, guest access, and device compliance checks
NAC does not replace asset managemnet or identity governance, it enforces part of the access decision

Secure Configuration + Change Management
Secure configuration removes unnecessary services, default settings and avoidable exposure
Change management ensures network changes are authorised, documented, tested, and reversible
Security incidents ofen begin with undocumented exceptions and forgotten changes

Vulnerability Management Lifecycle
Continuous process of identifying, reducing, and checking cyber exposure
1. Discover - find assets and exposures
2. Asess - risk-rate in business context
3. Prioritise - address critical exposures first
4. Remediate - patch, harden, remove or restrict
5. Verify - re-test, validate, and close

Monitoring and Detection
Monitoring aims to identify security-relevant events early enough to act
Network monitoring includes firewall logs, DNS activity, authentication logs, flow records, and alerts
Detection must connect to response: if nobody review the alert, it is only stored noise

IDS, IPS and NDR
Term        -       What it does                                -           Pratical note
IDS                 Detects suspicious traffic and alerts                   Does not normally block by itself
IPS                 Can detect and block/prevent traffic                    Needs careful tuning to avoid business disruption
NPR                 Analyses network behaviour over time                    Useful for anomaly detection and investigation

Availability, DOS and Resilience
Availability is a security objective; authorised users need access when the business requires it
Denial-of-service (DOS) attacks can target bandwidth, services, DNS, authentication or cloud dependencies
Resilience includes redundancy, capacity, filtering, recovery plans and supplier escalation routes

Security Architecture Pattern
Users and devices should not directly reach every application or server
Traffic should pass through controlled points: identity, firewall, segmentation, inspection and monitoring
Architecture decisions should be documented so the organisation can explain and maintain them

Mapping controls to NIST CSF 2.0
1. Govern - ownership, policy and risk appetite
2. Identify - assets, services and dependencies
3. Protect - firewall, segmentation, MFA
4. Detect - logs, IDS/IPS, NDR
5. Respond/Recover - contain, restore and learn

Cyber Essentials Preview
Provides UK baseline for technical controls
Week 3 links especially to: firewalls, secure config, security update management and user access control
Does not replace broader risk management, provides useful minimum control foundation

Legal and Ethical boundary
Network security tools are dual-use; the same scanner can support authorised assessment or unauthorised probing
Always work within permission, scope, purpose and data-protection rules
Document what you did - avoid disruption beyond the approved exercise


