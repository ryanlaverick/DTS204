Why networks matter to businesses:
- Critical systems depend on network connectivity (email, payroll, CRM, web portals)
- Network outages often turn into business issues:
    - Lost productivity
    - Service outage
    - Data exposure
    - Customer impact
- Security decisions require understanding of where traffic flows, and who/what can reach critical services

Networks allow devices, users, applications and services to exchange data
Can be local, enterprise-wide, cloud based, mobile, wireless, or hybrid
Security question should be "Is it reachable, trusted and monitored?"

Terminology:
- Endpoint - user device, server, or VM that sends & receives traffic
- Switch - connects devices in a LAN
- Router - moves traffic between networks
- Firewall - controlls flow of traffic based on policies
- Wireless AP - provides wireless access
- Cloud/SaaS - extends network boundary into provider environments
Secure networks designed around business need, not just connectivity

Small Networks vs Enterprise Networks
Dimension                     Small Network                       Enterprise Network
Scale                         Few users/devices                   Many users, sites, systems, suppliers + cloud services
Management                    Often informal                      Policies, change control, monitoring + ownership
Risk                          Local disruption                    Operational, regulatory, customer and reputational impact
Securiy                       Basic router/WIFI control           Segmentation, IAM, logging, firewall policies + assurance

Larger & more connected the organisation/network, the more important solid design, ownership and monitoring become

Addressing:
- IP address: numerical address used to route traffic to a device or service
- MAC address: local network interface identifier used at data-link layer
- DNS name: human-readable name mapped to an IP address
- Business risk: incorrect records, unmanaged addresses can send users to the wrong service or hide what is exposed

Names + addresses are operational assets, if they are incorrect, unavailable, or hijacked, services fail

OSI Model:
Layer                          Example                               Security Question
7 Application                  HTTP, DNS, SMTP                       What service is being used and secure?
4 Transport                    TCP/UDP, ports                         What port/protocol is communicating?
3 Network                      IP routing                            Where is traffic going? Can it be routed?
2 Data Link                    MAC, switching, Wi-Fi                 Who is on local network?
1 Physical                     Cables/radio                          Can the link be disrupted or intercepted?   

1. Application - Web, email, DNS, file services
2. Transport - TCP/UDP and ports
3. Internet - IP addressing + routing
4. Link - LAN access
5. Physical - Cables, radio, media

Application Layer Services
DNS: Turns names into addresses, small failure can break many critical services (see AWS outage in 2025 due to DNS misconfiguration)
HTTP/HTTPS: Web traffic; HTTPS protects integrity during transit
Email: High-value route for phishing attacks, malware and business communication
File services: Important for shared work, risky if permissions are broad
Remote access: Useful for support but high risk if exposed or permissions are weak
SaaS APIs: Cloud services communicate through managed interfaces and identities

Transport Layer (TCP & UDP):
Feature                         TCP                                 UDP
Connection                      Connection-oriented                 Connectionless
Reliability                     Acknowledges/resends data           Faster, no built-in delivery guarantee
Common uses                     Web sessions, SSH, email            DNS, VOIP, streaming, DHCP
Security angle                  Ports reveal reachable services     Often used where speed/latency matters

TCP and UDP are not strictly secure or insecure by themselves, risk depends on service, exposure, and control

TCP Handshake:
#[TCP Handshake](TCP-Handshake.png)
Understanding TCP connection helps to interpret scans, firewall logs for DDoS behaviour/flags

Network Layer: IP + Routing
Routers decide where packets go
Routing tables define reachable networks and next hops
Business risk arises when critical traffic is misrouted, unfiltered or dependent on a single weak path
Do not confuse IP with a routing protocol; IP carries traffic, while routing protocols help discover paths
Secure route is not only a path that works, it is a path than is intended, controlled and monitored

Data link and physical layers
Switches and WiFi operate close to the local LAN AP
Physical and wireless media can be disrupted, intercepted and misconfigured
Cabling, switch ports, AP and radio coverage all influence availability and exposure
Network diagram should show both logical trust and physical/wireless APs

DNS: Small service, big dependency
DNS translates names such as `portal.company.ac.uk` into a numeric IP address
If DNS fails, users may experience "the internet is down" even when the network path still exists
If DNS is poisoned (misconfiguration or hi-jacking) users may be sent to the wrong service or website
Secure operations depend on accurate DNS records, monitoring and change control
DNS is a business dependency, not merely a technical background service

DHCP and Address Management
DHCP automatically assigns IP settings such as addresses, gateway, and DNS server
Reduces manual work, but uncontrolled DHCP can create visibility and rogue-device issues (such as assigning reserved IPs to clients causing packets to end up at the wrong location)
Asset inventory and DHCP records can help incident response by linking devices to addresses over time

Segmentation Preview
Flat Network - Many devices can reach eachother, compromise can spread easily
Segmented Network - Traffic between areas is controlled and monitored
Business Logic - Finance, HR, student/customer systems and guests do not need identical access
Security Value - Limits blast radius and supports least privilege for networks
Operational Value - Improves clarity of ownership, monitoring, and change
Risk - Poor segmentation rules can block business or create false confidence

Remote Work + Hybrid Networks
Business networks can now include office, home, cloud, SaaS, mobile and supplier connections
Identity, device health ahd application access are often as important as physical location
Remote access should be authorised, logged, monitored, and protected by strong authentication

Mobile Network Architecture: Simple View
Roaming - Device connects through another operator or country; cost, policy and data-routing questions arise
Location Privacy - Mobile services can reveal or infer device/user location
Inference - Wireless/free-space signals are affected by coverage, distance, obstacles, and congestion
Bring Your Own Device - Personal devices blur ownership, patching, data separation and support responsibilities
Lost/stolen device - Identity, tokens and cached values become high-value targets
Endpoint Posture - MDM/MAM, encryption, screen lock and updates

Mobile risk is not only signal strength, it is identity, device control, data access and business policy

Network performance and QoS
QoS (Quality of Service) is the practice of managing traffic so important applications perform acceptable when capacity is limited
Useful terms:
    - Bandwidth
    - Throughput
    - Latency
    - Jitter
    - Packet loss
    - Availability
Business example: VoIP and video calls are sensitive to delay/jitter; backups can run at lower priority
Performance is a security issue when poor service disrupts critical business operations

QoS Mechanisms
Mechanism               Purpose                                         Business/security question
Traffic shaping         Smooth or limit traffic to a planned rate       Which applications receive capacity first?
Policing                Drop/mark traffic that exceeds a rule           What happens to non-compliant traffic?
Queueing                Decide which packets wait and which move first  Should voice/video outrank backups?
DPI/Inspection          Inspect traffic content or metadata             Does inspection improve security but add latency

Good design balances security inspection, performance, usability, and business priority

From Diagram to Risk
Network diagrams should show systems, trust boundaries, data paths and key dependencies
Risk analysis asks: which assets are exposed? who can reach them? what controls exist, and what would fail first?
Technically small misconfiguration may create a major business exposure
Diagrams become useful when they support decisions

Network Configuration
Unneeded open ports - Services exposed without business requirement
Flat network - little sepration between users, servers, and guests
Weak wifi - Poor passphrases, shared, access, unmanaged guests
Old protocols - Legacy or plaintext protocols still in use
Poor DNS/DHCP - incorrect records or missing asset traceability
No monitoring - incidents only noticed after users complain

Network Evidence
Useful evidence includes firewall logs, DNS queries, DHCP leases, connection logs, packet captures and auth records
Evidence must be interpreted in context
Network evidence can answer: what communicated, with whom, when, and why?

"Secure Enough"
Depends on business context, legal responsibilities, threat exposure, and risk appetite
Small business may not need enterprise complexity but still needs proportionate control
Aim is not perfect security, it is justified, monitored, and improvable security
