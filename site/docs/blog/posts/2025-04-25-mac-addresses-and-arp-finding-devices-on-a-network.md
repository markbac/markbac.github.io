---
date: 2025-04-25T09:06:00
authors:
  - markbac
categories:
  - Networking
slug: mac-addresses-and-arp-finding-devices-on-a-network
---

# MAC Addresses and ARP: Finding Devices on a Network

*Part of the [networking and home lab series](2025-04-25-networking-and-home-lab-series.md).*

Every device on your network has two addresses. The **IP address** says where it is, and can change. The **MAC address** says which piece of equipment it is. This post explains how the two are matched up, and how that can be abused.

<!-- more -->

## MAC addresses

A MAC (Media Access Control) address belongs to a network connection. A laptop with both a cable socket and Wi-Fi has two.

It's 48 bits long, and usually written as six pairs of characters:

```text
00-14-22-01-23-45
└──┬───┘ └──┬───┘
 maker    this one
```

The first half normally tells you who made it. That's how a network scanner can say "Dell" beside a device.

**Many addresses aren't permanent any more.** Phones, and many laptops, now make up a different MAC address for each Wi-Fi network, so that shops and cafés can't follow them around. If your router shows an unknown device, it may be your own phone. If you've reserved an IP address for a phone, turn off the private address setting for your home network, or the reservation may stop working.

## Why both are needed

IP addresses get traffic across the world to your network. Inside your network, switches deliver by MAC address. So before one device can talk to another nearby, it has to ask: "which MAC address goes with this IP address?"

That question is **ARP**, the Address Resolution Protocol.

```mermaid
sequenceDiagram
    participant A as Laptop
    participant N as Everyone on the network
    participant B as Printer
    A->>N: Who has 192.168.1.20?
    B-->>A: I do. My MAC address is 00-14-22-01-23-45
    A->>B: Here is the page to print
```

The question goes to everybody. Only the owner answers. The laptop then remembers the answer for a while in its **ARP table**. You can look at yours with `arp -a` on Windows, macOS and most Linux systems.

ARP is for IPv4. IPv6 does the same job in a different way, called Neighbour Discovery.

A **switch** keeps a list of its own, showing which MAC address is on which port. It learns this by watching traffic. That's how it sends each frame to the right place and not to everybody.

## ARP spoofing

ARP has a weakness: nobody checks the answer. Any device on the network can say "that's me".

An attacker can tell your laptop that they're the router, and tell the router that they're your laptop. Your traffic then passes through them.

```mermaid
flowchart LR
    V[Your laptop] -->|thinks this is the router| X[Attacker]
    X -->|passes it on| R[Real router]
```

They can block it, or look at anything that isn't encrypted. They need to be on your network already, which is why shared networks are riskier than your own.

**What helps, most useful first:**

1. **Encryption.** Nearly all websites and apps now use it. An attacker in the middle sees who you're talking to, but not what you say. If your browser warns you about a certificate, don't click past it.
2. **A separate guest network**, so that visitors and smart devices aren't on the same network as your computers. See the [VLAN post](2025-04-25-virtual-lans-vlans-network-segmentation-101.md).
3. **Dynamic ARP Inspection**, on managed switches that have it. The switch checks ARP answers against the addresses it knows were given out.
4. **Watching for changes**, with a tool such as `arpwatch`.

You can also fix an ARP entry by hand, so that it can't be changed. It works, but it's hard to keep up for more than a few devices.

## MAC filtering

Many routers let you list the MAC addresses that are allowed on. It sounds like a lock, but it's closer to a name badge.

MAC addresses are sent in the open, even on encrypted Wi-Fi. Anybody nearby can see one that's allowed and copy it in seconds. Meanwhile, phones that change their address will be locked out.

Use a strong Wi-Fi password with WPA2 or WPA3 instead. That's the lock.

## Network fingerprinting

Devices give themselves away by how they behave. From the way a device answers, somebody can often work out which operating system it runs and which services are open. There are two ways to do it:

- **Active:** send it messages and look at the replies. Fast, and easy to notice. `nmap` works this way.
- **Passive:** just listen. Slower, and very hard to notice.

It's useful for you too. Scanning your own network is a good way to find the thing you'd forgotten was plugged in. Only scan networks that are yours, or that you have permission to scan.

There's no point in trying to hide completely. Keep things updated, turn off services you don't use, and a fingerprint won't tell anybody much that helps them.

## In short

- IP addresses say where, and MAC addresses say which.
- ARP matches them up, and trusts every answer.
- Encryption is your best protection.
- A MAC address isn't a password.

*This post now includes an older one about ARP spoofing and fingerprinting.*
