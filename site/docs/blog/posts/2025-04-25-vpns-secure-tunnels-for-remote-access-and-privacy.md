---
date: 2025-04-25T09:16:00
authors:
  - markbac
categories:
  - Networking
slug: vpns-secure-tunnels-for-remote-access-and-privacy
---

# VPNs: Secure Tunnels for Remote Access and Privacy

*Part of the [networking and home lab series](2025-04-25-networking-and-home-lab-series.md).*

Ah, VPNs—those mysterious things that techies rave about and adverts promise will make you invisible online. (They won’t.) But what are they really? Let's dive into the world of Virtual Private Networks (VPNs) and see how they work, why they matter, and how you can use them to boost your security and privacy.

<!-- more -->

## Introduction - What is a VPN?

A Virtual Private Network (VPN) is like a secret tunnel through the chaotic world of the internet. Imagine driving through a city in an armoured van with tinted windows. No one can see inside, but you can travel from point A to B safely. A VPN creates a secure and encrypted connection between your device and a remote server. This protects your data from prying eyes and allows you to surf the web more privately.

## Why Use a VPN?

### Remote Access

- **Working From Home**: In the age of remote work, accessing company networks securely is crucial. A VPN lets employees connect to office resources as if they're physically there.
- **Travel**: Whether you're at a café or on a train, using public Wi-Fi can be risky. A VPN encrypts your data, keeping it safe from snoopers.

### Privacy

- **Hiding From the Local Network and Your ISP**: They see that you’re using a VPN, but not which sites you visit. The VPN company can see that instead, so you’re choosing who to trust.
- **Bypass Geographical Restrictions**: Want to watch content not available in your region? A VPN allows you to appear as if you're browsing from another location.

## VPN Types

### Remote Access VPNs

These are for individuals who need to connect to a private network from a remote location. It's like having a key to enter the office network from wherever you are.

### Site-to-Site VPNs

Used by businesses with multiple branches. It's like connecting different offices with a dedicated, secure line over the internet.

## VPN Technologies

### VPN Protocols

Understanding protocols can be as dry as watching paint dry, but bear with me—they're important.

- **IPsec (Internet Protocol Security)**: Often used in site-to-site VPNs, it provides high security at the network layer.
- **OpenVPN**: An open-source protocol that is highly configurable for both remote access and site-to-site connections.
- **WireGuard**: The new kid on the block—it's faster and simpler than others but still offers robust security.

```mermaid
graph LR
    A[Client] -->|Encrypted Tunnel| B[VPN Server]
    B --> C[Internet]
```

### Encryption and Tunnelling

Encryption is like turning your data into gibberish that only authorised parties can read. Tunnelling encapsulates this data in a secure 'tunnel', protecting it during its journey across the internet.

## VPN Use Cases

### Remote Work and Access to Company Resources

Imagine being able to access files and printers at work while sipping coffee at home. That's remote access via VPN—keeping productivity high without compromising security.

### Protecting Privacy Online

A VPN changes the IP address that websites see. It doesn’t make you anonymous. Websites and advertisers mostly know you from cookies, from your browser, and from the accounts you’re signed in to, and a VPN changes none of those.

### Reaching Home Safely From Outside

This is the best use at home. Run a VPN **server** on your router or NAS, and you can reach your files and cameras from anywhere without opening each of them to the internet.

It doesn’t protect the devices themselves. A smart fridge with a security hole still has it. For that, keep devices updated and put them on [their own network](2025-04-25-virtual-lans-vlans-network-segmentation-101.md).

## Setting up a VPN

### VPN Servers and Clients

Setting up involves configuring both ends—the server (endpoint receiving requests) and clients (devices making requests).

- **VPN Server**: Can be hosted on-premise or in the cloud.
- **Clients**: Laptops, phones, tablets—all need client software for connection.

### Router-based VPNs

Some routers support built-in VPN capabilities. Check which way round it works. A VPN **server** lets you in from outside. A VPN **client** sends everybody’s traffic out through a VPN company.

### VPNs on NAS (e.g., Synology)

Network Attached Storage (NAS) devices like Synology can act as personal cloud servers. Set up a VPN on these for secure file access anywhere.

## VPN Considerations

Like choosing between fish & chips or pie & peas, picking the right VPN requires some thought:

### Performance

- **Speed**: Encryption can slow down connections; choose protocols wisely.
  
### Security

- **Protocol**: Choose WireGuard, OpenVPN or IPsec. All three use strong encryption. Avoid PPTP, which was broken years ago.
  
### Trust and Provider Selection

- **No-log Policies**: Ensure providers don’t log user activities.
  
> **Note:** Free services might sell your data; it's worth investing in reputable ones.

## Conclusion - Benefits and Importance of VPNs in Modern Networking

VPNs have become essential tools in our digital toolkit. Whether it's securing remote work connections or safeguarding personal privacy online, their importance can't be overstated. Just like you'd lock your front door at night, consider using a VPN to lock down your internet traffic securely.

## TL;DR - Key Takeaways

- **What is a VPN?** An encrypted tunnel between your device and a server.
- **Why use one?** Mostly to reach a private network safely, and to protect your traffic on networks you don’t trust.
- **Types:** Remote access and site-to-site.
- **Protocols:** IPsec, OpenVPN, WireGuard offer various features.
- **Use Cases:** Remote work, and reaching your home network from outside.
- **Setup:** Requires server-client configuration; consider router or NAS options.
- **Considerations:** Balance performance with security; choose trusted providers. 

In summary, whether you're navigating corporate networks or just want peace of mind at home, integrating a VPN into your routine could be the best decision since sliced bread.
