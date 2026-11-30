# Reading Log Captures
Enter each filter in the display-filter bar and press Enter. Record the exact filter and a relevant packet
number. Clear the filter between investigations. If HTTP is not decoded, select a port 8000 packet,
choose Analyze > Decode As and select HTTP for TCP port 8000. Try http.request again.

Question                            Display Filter
All training TCP traffic            tcp.port == 8000
Initial connection requests         tcp.flags.syn == 1 and tcp.flags.ack == 0
Web requests                        http.request
Successful web replies              http.response.code == 200
Missing file replies                http.response.code == 404

All training TCP traffic            tcp.port == 8000
Packet: 8
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: HTTP
Length: 87
Info: HTTP/1.0 200 OK (text/html)

Initial connection requests         tcp.flags.syn == 1 and tcp.flags.ack == 0
Packet: 26
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: TCP
Length: 74
Info: 39350 -> 8000 [SYN] Seq=0 Win=65495 Len=0 MSS=65495 SACK_PERM TSval-1362365277 TSecr=0 WS=128


Web requests                        http.request
Packet: 41
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: HTTP
Length: 154
Info: GET /missing.txt HTTP/1.1

Successful web replies              http.response.code == 200
Packet: 45
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: HTTP
Length: 87
Info: HTTP/1.0 200 OK (text/html)

Missing file replies                http.response.code == 404
Packet: 57
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: HTTP
Info: HTTP/1.0 404 File not found (text/html)

# Investigating one connection
Filter http.request and select the /orders.txt request. Right-click it and choose Follow > TCP Stream.
Read the GET request and HTTP response. Record the stream number shown by Wireshark. Close the
window, use tcp.stream == N with your actual stream number, and find SYN, SYN-ACK and ACK at the
start.

[SYN]
Packet: 14
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: TCP
Length: 74
Info: 39342 -> 8000 [SYN] Seq=0 Win=65495 Len=0 MSS=65495 SACK_PERM TSval=1362363241 TSecr=0 WS=128

[SYN-ACK]
Packet: 15
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: TCP
Length: 74
Info: 8000 -> 39342 [SYN, ACK] Seq=0 Ack=1 Win=65483 Len=0 MSS=65495 SACK_PERM TSval=136263241 TSecr=1362363241

[ACK]
Packet: 16
Source: 127.0.0.1
Destination: 127.0.0.1
Protocol: TCP
LengthL 66
Info: 39342 -> 8000 [ACK] Seq=1 Ack=1 Win=65536 Len=0 TSval=1362363241 TSecr=1362363241

Statistics -> Endpoints
Address: 127.0.0.1
Packets: 24
Bytes: 2 kB
Total Packets: 122
Percent Filtered: 19.67%
Tx Packets: 12
Tx Bytes: 1 kB
Rx Packets: 12
Rx Bytes: 1 kB

Statistics -> Conversations
Address A: 127.0.0.1
Address B: 127.0.0.1
Packets: 12
Bytes: 1 kB
Total Packets: 61
Percent Filtered: 19.67%
Packets A -> B: 12
Bytes A -> B: 1 kB
Packets B -> A: 0 bytes
Rel Start: 0.000000
Duration: 4.0710
Bits/s A -> B: 2,177 bits/s
Bits/s B -> A: 0 bits/s

# Investigating Test Credentials
Enter `http.authorization` as a filter within Wireshark, hit enter
Double click packet and look for `Authorization` header
-> Header is readable in HTTP, server has not authenticated the user itself however.

Real services need protected transport to ensure packets cannot be intercepted and decrypted, potentially putting sensitive customer, user, or login information at risk.

Authentication is required to ensure traffic is coming from a trusted (or reliable) source, that is not intended to maliciously effect the target service.

# Connecting Packets and Logs
Request             Packet Reference                        Client and server references
/first request      4 (10:06:49.6546), 8 (10:06:49.6581)    Client: 2026-10-09T10:06:49Z http://127.0.0.1:8000/ status=200, Server: 127.0.0.1 - - [09/Oct/2026 10:06:49] "GET / HTTP /1.1" 200 -
/orders.txt         17 (10:06:50.6738), 21 (10:06:50.6741)   Client: 2026-10-09T10:06:50Z http://127.0.0.1:8000/orders.txt status=200, Server: 127.0.0.1 - - [09/Oct/2026 10:06:50] "GET /orders.txt HTTP/1.1" 200 -
/missing.txt        29 (10:06:51.6951), 33 (10:06:51.6958)   Client: 2026-10-09T10:06:51Z http://127.0.0.1:8000/missing.txt status=404, Server: 127.0.0.1 - - [09/Oct/2026 10:06:51] code 404, message File not found - 127.0.0.1 - - [09/Oct/2026 10:06:50] "GET /missing.txt HTTP/1.1" 404
/with fake header   41 (10:06:52.7097), 45 (10:06:52.7103)   Client: 2026-10-09T10:06:52Z http://127.0.0.1:8000/ status=200, Server: 127.0.0.1 - - [09/Oct/2026 10:06:52] "GET / HTTP/1.1" 200
/missing-again.txt  53 (10:06:53.7244), 57 (10:06:53.7250)   Client: 2026-10-09T10:06:53Z http://127.0.0.1:8000/missing-again.txt status=404, Server: 127.0.0.1 - - [09/Oct/2026 10:06:53] code 404, message File not found - 127.0.0.1 - - [09/Oct/2026 10:06:53] "GET /missing-again.txt HTTP/1.1" 404