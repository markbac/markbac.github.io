---
date: 2025-04-25T09:19:00
authors:
  - markbac
categories:
  - Home lab
slug: home-network-design-tips-from-a-real-setup
---

# Home Network Design: A Worked Example

*Part of the [networking and home lab series](2025-04-25-networking-and-home-lab-series.md).*

Most home networks aren't designed. They grow. A router arrives in the post, then a doorbell, then a box of smart bulbs, and one day the video call freezes and nobody knows why. An hour with a pencil avoids most of that.

<!-- more -->

This post plans a network for an imaginary house. Two adults work from home, and there are two teenagers. There are a dozen smart devices, a shared box of files, and visitors who want the Wi-Fi.

## 1. List what you have

Write down every device, and give each one a group:

| Group | Examples | What it needs |
| --- | --- | --- |
| **Fixed and busy** | Desktop, television, games console | Speed, all the time |
| **Moving about** | Phones, laptops, tablets | Good Wi-Fi everywhere |
| **Smart devices** | Bulbs, plugs, thermostat, doorbell | Very little speed, and a short leash |
| **Services** | File storage, home automation, ad blocker | To be always on, at an address that doesn't change |
| **Visitors** | Friends' phones | The internet, and nothing else |

## 2. Draw it

```mermaid
flowchart LR
    I[Internet] --> R[Router and firewall]
    R --> S[Switch]
    S --> D[Fixed devices, by cable]
    S --> V[Services, by cable]
    S --> W[Wi-Fi access points]
    W --> P[Phones and laptops]
    W --> H[Smart devices]
    W --> G[Visitors]
```

Three rules cover most of it:

- **Use a cable for anything that doesn't move.** It's faster, steadier, and leaves more Wi-Fi for everything else.
- **Put Wi-Fi where the people are**, not where the phone line comes in. In a larger house, two access points joined by cable beat one powerful router.
- **Connect the access points by cable** if you can. A mesh system that uses only Wi-Fi spends some of its speed talking to itself.

## 3. Decide what to keep apart

Visitors and smart devices don't need to see your computers. The simplest way is the **guest network** that most routers have. For more control, use [VLANs](2025-04-25-virtual-lans-vlans-network-segmentation-101.md), if your equipment supports them.

In our example, there are three networks:

| Network | Who's on it | What it can reach |
| --- | --- | --- |
| Home | Computers, phones, services | Everything |
| Smart devices | Bulbs, plugs, doorbell | The internet, and the home automation service |
| Visitors | Friends | The internet only |

## 4. Plan the addresses

Leave space, and be consistent. For the home network, that might be:

| Addresses | For |
| --- | --- |
| `192.168.10.1` | The router |
| `192.168.10.2` to `.49` | Services, which keep the same address |
| `192.168.10.100` to `.250` | Everything else, given out automatically |

Set fixed addresses on the router, as DHCP reservations. Then they're all in one place. The [DHCP post](2025-04-25-how-devices-join-the-network-dhcp-explained.md) explains how.

## 5. Add services slowly

You don't need any of these for a good network. If you'd like some, a sensible order is:

1. **Backups** of the files that you'd hate to lose.
2. **Shared storage**, such as a [NAS](2025-04-25-nas-what-it-is-and-why-you-might-want-one.md).
3. **An ad blocker**, such as Pi-hole, which also gives your own services names.
4. **Home automation**, such as Home Assistant.

If the ad blocker answers all your DNS requests, the internet will seem broken whenever it's off. Know how to switch the router back before you depend on it.

## 6. Make it safe

- **Change the router's admin password**, and turn on automatic updates.
- **Use WPA3**, or WPA2 if something old can't manage it.
- **Don't open ports to reach things from outside.** Use a [VPN](2025-04-25-vpns-secure-tunnels-for-remote-access-and-privacy.md).
- **Turn off UPnP** unless something you need stops working. It lets devices open ports without asking.
- **Replace things that no longer get updates**, starting with the router.

## 7. Write it down

One page is enough: the drawing, the address table, where the passwords are kept, and how to put things back to normal. Print it. You'll need it on the day the network isn't working.

It's also for whoever is at home when you aren't.

## If you only do three things

1. Put a cable to anything that doesn't move.
2. Put visitors and smart devices on a separate network.
3. Write it down.
