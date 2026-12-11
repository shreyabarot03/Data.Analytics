# What Is a Protocol? Common Types of Network Protocols

## What is a protocol?

A **protocol** is an agreed set of rules that devices or software follow to communicate. It defines things such as how a message is formatted, how it is sent, how the receiver responds, and what happens when something goes wrong.

For example, when you open a website, your browser and the website's server use protocols to find the server, establish a connection, protect the exchange, and transfer the page.

Protocols are not limited to computers. People also follow protocols in everyday communication, such as taking turns in a conversation. In computing, protocols make it possible for different devices and programs to work together.

## Why are protocols important?

Protocols help systems:

- Exchange data in a consistent format.
- Identify devices, services, and destinations.
- Detect errors and, where required, recover or resend data.
- Control the order and rate of communication.
- Protect data with authentication or encryption when supported.

Different protocols handle different jobs. A web page request, for example, may use several protocols together rather than relying on just one.

## Common types of network protocols

There are many thousands of protocols, so it is not practical to list every protocol. The following are common examples, grouped by the main job they perform. These groups are a useful guide, not a strict classification: some protocols support more than one function.

### 1. Application-layer protocols

Application-layer protocols define how applications exchange information, such as web pages, email, files, or name lookups.

| Protocol | Main purpose |
|---|---|
| **HTTP** (Hypertext Transfer Protocol) | Transfers web requests and responses. |
| **HTTPS** | HTTP protected with TLS encryption and server authentication. |
| **DNS** (Domain Name System) | Looks up information such as the IP address associated with a domain name. |
| **SMTP** (Simple Mail Transfer Protocol) | Sends and relays email. |
| **IMAP** (Internet Message Access Protocol) | Lets an email app access and manage messages stored on a mail server. |
| **POP3** (Post Office Protocol version 3) | Retrieves email from a mail server, often by downloading it to a device. |
| **FTP** (File Transfer Protocol) | Transfers files; basic FTP does not encrypt the connection. |
| **SFTP** (SSH File Transfer Protocol) | Transfers and manages files over an SSH connection. It is different from FTPS. |
| **SSH** (Secure Shell) | Provides secure remote access to a computer and can tunnel other network traffic. |
| **DHCP** (Dynamic Host Configuration Protocol) | Automatically provides devices with network settings, such as an IP address. |
| **SNMP** (Simple Network Management Protocol) | Monitors and manages network equipment. |
| **WebSocket** | Provides a persistent, two-way communication channel between a client and server, often used for live updates. |
| **NTP** (Network Time Protocol) | Synchronizes clocks on computers and network devices. |

### 2. Transport-layer protocols

Transport protocols carry data between applications on different devices. They can provide different trade-offs for reliability, speed, and connection setup.

- **TCP (Transmission Control Protocol):** Establishes a connection and delivers data reliably and in order. It is commonly used for web pages, email, and file transfers.
- **UDP (User Datagram Protocol):** Sends independent packets without guaranteeing delivery or order. Its lower overhead can suit voice, video, games, and other real-time traffic that can handle some loss.
- **QUIC:** A transport protocol built over UDP that provides encrypted connections and features such as stream multiplexing. HTTP/3 uses QUIC.

TCP and UDP are not interchangeable in every situation: applications choose a transport based on the behavior they need.

### 3. Internet and network-layer protocols

These protocols help data travel between networks and identify where it should go.

- **IP (Internet Protocol):** Addresses and routes packets between devices. IPv4 and IPv6 are the two widely used versions.
- **ICMP (Internet Control Message Protocol):** Carries network status and error messages. Tools such as `ping` commonly use ICMP.
- **ARP (Address Resolution Protocol):** On IPv4 local networks, helps find the hardware address associated with a local IP address.
- **NDP (Neighbor Discovery Protocol):** Performs neighbor and router discovery functions for IPv6 networks.

### 4. Link and local-network protocols

Link-layer protocols move data across a local connection, such as a cable or wireless network.

- **Ethernet:** A common standard for wired local-area networks.
- **Wi-Fi (IEEE 802.11):** A family of standards for wireless local-area networking.
- **Bluetooth:** A set of wireless technologies commonly used for short-range connections between devices and accessories.

### 5. Routing protocols

Routers use routing protocols to share information and choose paths for traffic between networks.

- **OSPF (Open Shortest Path First):** Commonly used to exchange routes within an organization or other single routing domain.
- **BGP (Border Gateway Protocol):** Used to exchange routing information between autonomous systems, including across the global internet.

### 6. Security protocols

Security protocols help protect communication through encryption, authentication, or integrity checks.

- **TLS (Transport Layer Security):** Protects connections used by HTTPS and many other services.
- **IPsec (Internet Protocol Security):** Protects IP traffic and is often used for virtual private networks (VPNs).
- **SSH:** Protects remote terminal access and supports secure tunneling and file-transfer tools such as SFTP.

Security depends on correct configuration and use; simply knowing a protocol's name does not guarantee that a connection is secure.

## How protocols work together

When a browser opens a secure website, a simplified exchange may look like this:

1. **DNS** finds the IP address for the website's domain.
2. **IP** helps route packets toward the server.
3. **TCP** or **QUIC** carries the application data between the devices.
4. **TLS** protects the connection.
5. **HTTP** carries the web request and response; when protected by TLS, it is called **HTTPS**.
6. **Ethernet** or **Wi-Fi** carries data over the local connection.

The exact combination depends on the network, browser, server, and protocol versions in use.

## Protocols and network layers

Protocols are often described using layers. Each layer has a particular role and uses the services of the layer below it. A common teaching model is the **TCP/IP model**, which groups protocols into application, transport, internet, and link layers. The **OSI model** is another reference model with seven layers.

These models are ways to understand networking; protocols do not always fit neatly into only one layer.

## Quick summary

| What needs to happen? | Example protocol |
|---|---|
| Open a website | HTTP or HTTPS |
| Find a domain's network address | DNS |
| Deliver data reliably and in order | TCP |
| Send data with low overhead | UDP |
| Route packets between networks | IP |
| Send a message to an email server | SMTP |
| Retrieve or manage email | IMAP or POP3 |
| Securely access a remote computer | SSH |
| Automatically configure a device's network | DHCP |
| Transfer files securely over SSH | SFTP |

In short, a protocol is a communication rulebook. Networks combine multiple protocols so devices can identify each other, exchange data, and, when needed, protect that exchange.