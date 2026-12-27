---
date: 2025-04-25T09:00:00
authors:
  - markbac
categories:
  - Networking
  - Home lab
slug: networking-and-home-lab-series
---

# Networking and Home Lab: the Series

A series on how networks work, from the basics to running a home lab on a NAS with Docker. The early posts explain the building blocks; the later ones apply them to a real home network.

<!-- more -->

| Post | What it covers | Part of |
| --- | --- | --- |
| [What Is a Network? (LAN, WAN, PAN Explained Simply)](2025-04-25-what-is-a-network-lan-wan-pan-explained-simply.md) | This post introduces the basic concept of networks using relatable scenarios. It explains the differences between LAN, WAN, and PAN, with real-world use cases like home internet, office networks, and Bluetooth devices. The goal is to ground the reader in what networks are and why they matter. | Networking |
| [Network Topologies: Star, Bus, Mesh and More](2025-04-25-network-topologies-star-bus-mesh-and-more.md) | This article explores different network topologies, such as star, bus, and mesh. It breaks down the pros and cons of each, where they're commonly used, and their impact on reliability and performance. A great primer before diving into how data actually moves through these structures. | Networking |
| [Switches and Routers: What’s the Difference and Why It Matters](2025-04-25-switches-and-routers-whats-the-difference-and-why-it-matters.md) | Here we define what switches and routers are, how they differ, and why they matter in your home or enterprise network. We explore how switches use MAC addresses to forward data and how routers manage traffic between networks using IPs. NAT and basic routing are introduced. | Networking |
| [Wired vs Wireless: Ethernet and Wi-Fi Compared](2025-04-25-wired-vs-wireless-ethernet-and-wi-fi-compared.md) | A comparison of Ethernet and Wi-Fi, including use-cases, pros and cons, and when to choose one over the other. It covers cabling standards, signal interference, and introduces concepts like Wi-Fi mesh networking. Ideal for home users deciding how to set up their networks. | Networking |
| [IP Addresses and Subnetting Demystified](2025-04-25-ip-addresses-and-subnetting-demystified.md) | This article breaks down the often-intimidating subject of IP addresses and subnetting. It uses analogies and diagrams to explain how IPs are structured, how subnets work, and why they matter in network planning. Includes simple CIDR examples for clarity. | Networking |
| [MAC Addresses and ARP: Finding Devices on a Network](2025-04-25-mac-addresses-and-arp-finding-devices-on-a-network.md) | How devices find each other on a local network, how that can be abused by ARP spoofing, and why MAC filtering isn't a lock. | Networking |
| [How Devices Join the Network: DHCP Explained](2025-04-25-how-devices-join-the-network-dhcp-explained.md) | A detailed look at how DHCP works to assign IP addresses. Explains what leases are, how reservations function, and how static IPs differ. This is foundational for understanding network configuration. | Networking |
| [NAT and Port Forwarding: Talking to the Outside World](2025-04-25-nat-and-port-forwarding-talking-to-the-outside-world.md) | Explains the concepts of Network Address Translation (NAT) and port forwarding using real-world home networking setups. It clarifies how internal devices access the internet and how incoming traffic is routed correctly. Covers issues like double NAT and gaming/router compatibility. | Networking |
| [TCP vs UDP: Choosing the Right Transport Protocol](2025-04-25-tcp-vs-udp-choosing-the-right-transport-protocol.md) | Compares TCP and UDP, detailing how each protocol handles data transmission. Describes scenarios where each is preferable, such as TCP for file transfers and UDP for streaming or gaming. Includes packet structure and connection flow visuals. | Networking |
| [DNS: The Internet's Directory Service](2025-04-25-dns-the-internets-directory-service.md) | Provides a comprehensive look at how DNS works, including query resolution, caching, and modern security enhancements like DNSSEC and DoH. Practical uses like ad-blocking via Pi-hole are included to anchor theory in reality. | Networking |
| [Common Application Protocols: HTTP, HTTPS, FTP, SMTP, IMAP](2025-04-25-common-application-protocols.md) | Overviews popular application-layer protocols, explaining what they do and where they are used. The post touches on security considerations and includes a summary table of default ports and functions. | Networking |
| [Firewalls: What They Are and Why You Need One](2025-04-25-firewalls-what-they-are-and-why-you-need-one.md) | Explains how firewalls protect networks by filtering traffic. Covers basic concepts like packet filtering, stateful inspection, and application-aware firewalls. Real examples from home and enterprise use cases provided. | Networking |
| [Authentication, Authorisation, Accounting (AAA)](2025-04-25-authentication-authorisation-accounting-aaa.md) | Clarifies the distinct but related concepts of AAA. Shows how they're implemented in enterprise and home environments, particularly with Wi-Fi networks, VPNs, and logging systems. | Networking |
| [Encryption Basics: Protecting Data in Transit and at Rest](2025-04-25-encryption-basics-protecting-data-in-transit-and-at-rest.md) | Introduces the core principles of encryption, from symmetric key methods to public key infrastructure. Includes examples of when and where different types are used — from HTTPS to full-disk encryption. | Networking |
| [Virtual LANs (VLANs): Splitting Up Your Network](2025-04-25-virtual-lans-vlans-network-segmentation-101.md) | How to keep guests, cameras and smart devices apart from your computers. Covers VLANs, subnets, tags, firewall rules, and how to do it without locking yourself out. | Networking |
| [VPNs: Secure Tunnels for Remote Access and Privacy](2025-04-25-vpns-secure-tunnels-for-remote-access-and-privacy.md) | Details how VPNs work and the differences between types. Practical uses in remote work, privacy, and reaching home from outside. Discusses key protocols like IPsec and OpenVPN. | Networking |
| [How the Internet Actually Works (ISPs, IXPs, Routing)](2025-04-25-how-the-internet-actually-works-isps-ixps-routing.md) | Describes the global architecture of the internet, including ISPs, peering points, and routing protocols like BGP. Explains how data traverses networks and what happens when it goes wrong. | Networking |
| [QoS: Prioritising Traffic for Smooth Performance](2025-04-25-qos-prioritising-traffic-for-smooth-performance.md) | Explains how Quality of Service works to prioritise critical network traffic. Covers DSCP tags, traffic shaping, and where it's useful (like VoIP or streaming). | Networking |
| [Home Network Design: A Worked Example](2025-04-25-home-network-design-tips-from-a-real-setup.md) | Plans a home network step by step: what goes where, which devices to keep apart, and what to set up first. | Home lab |
| [NAS: What It Is and Why You Might Want One](2025-04-25-nas-what-it-is-and-why-you-might-want-one.md) | Describes what a NAS does and how it's useful in homes and small offices. Looks at common protocols, media streaming, and backup setups. Includes real deployment options and pitfalls. | Home lab |
| [IoT Networking: Smart Devices and Their Challenges](2025-04-25-iot-networking-smart-devices-and-their-challenges.md) | Looks at how IoT devices connect to networks and the challenges they pose. Covers constrained protocols like MQTT and CoAP, IPv6 implications, and best practices for securing IoT environments. | Home lab |
| [Running a Local DNS and DHCP Server for Your Home Lab](2025-04-25-running-a-local-dns-and-dhcp-server-for-your-home-lab.md) | Shows how and why to run your own DNS/DHCP for a home lab or advanced home setup. Explains the tools, benefits like faster lookups, and additional features like conditional forwarding. | Home lab |
| [Powering a Home Lab with Docker](2025-04-25-powering-a-home-lab-with-docker-and-synology-nas.md) | How Docker works, what's worth running at home, and how to monitor it, update it and back it up. | Home lab |
