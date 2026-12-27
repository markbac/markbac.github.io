---
date: 2025-04-25T09:15:00
authors:
  - markbac
categories:
  - Networking
slug: virtual-lans-vlans-network-segmentation-101
---

# Virtual LANs (VLANs): Splitting Up Your Network

*Part of the [networking and home lab series](2025-04-25-networking-and-home-lab-series.md).*

On most home networks, everything can talk to everything. The cheap smart plug can reach the laptop with your bank details on it. A **virtual LAN**, or VLAN, lets you split one physical network into several separate ones, without buying a second set of equipment.

<!-- more -->

## What a VLAN does

Imagine an office with one big room. Everybody can hear everybody. VLANs put up walls. People in the same room can still talk freely, but to reach another room they have to go through a door, and you decide who may use it.

The rooms are the VLANs. The door is your router or firewall.

```mermaid
flowchart LR
    R[Router and firewall] --- S[Managed switch]
    S --- A[VLAN 10: computers]
    S --- B[VLAN 20: smart devices]
    S --- C[VLAN 30: guests]
```

There are three reasons to bother:

- **Safety.** If one device is broken into, it's harder to reach the others.
- **Order.** You can see at a glance what a device is, and set rules for a whole group.
- **Less noise.** Some messages go to every device on a network. Smaller networks have fewer of them.

## VLANs and subnets

These get mixed up, because they're nearly always used together.

- A **VLAN** separates devices at the switch. It decides who can hear whom.
- A **subnet** is a range of addresses, such as `192.168.20.0/24`. It decides which addresses belong together.

Give each VLAN its own subnet. A subnet by itself is not a wall. If two groups share a VLAN and only their addresses differ, a device can change its address and join the other group.

| VLAN | What's on it | Subnet |
| --- | --- | --- |
| 10 | Computers and phones | `192.168.10.0/24` |
| 20 | Smart devices | `192.168.20.0/24` |
| 30 | Guests | `192.168.30.0/24` |
| 40 | Cameras | `192.168.40.0/24` |

## How the switch keeps them apart

Each VLAN has a number. When traffic from several VLANs shares one cable, the switch adds that number to each frame as a **tag**, so that the other end knows where it belongs. The standard for this is IEEE 802.1Q.

That gives two kinds of port:

- An **access port** belongs to one VLAN. You plug a computer or printer into it. The device sees ordinary traffic with no tags, and doesn't know that VLANs exist.
- A **trunk port** carries several VLANs, with tags. You use it between switches, or from a switch to the router or a Wi-Fi access point.

An access point can usually give each VLAN its own Wi-Fi name. Joining "Guests" puts you on the guest VLAN.

## What you need

- A **managed switch**. A basic unmanaged one can't do this.
- A **router or firewall** that understands VLANs. Many home routers don't, or allow only a guest network, so check yours first.
- **Access points** that can put each Wi-Fi name on its own VLAN.

If your router has only a "guest network" button, start there. It gives you much of the benefit for a minute's work.

## Setting the rules

VLANs keep groups apart. The firewall decides what may cross. Block everything between them, and then allow the few things that you need:

| From | To | Allow? |
| --- | --- | --- |
| Computers | Smart devices | Yes, so that your phone can control them |
| Smart devices | Computers | No |
| Guests | Anything of yours | No |
| Cameras | The internet | No, unless they stop working without it |
| Cameras | The recorder | Yes, and only on the port it uses |

The firewall needs to remember which side started a conversation. Nearly all of them do. Then a light can answer your phone, but it can't start a conversation with your laptop.

Every VLAN also needs to reach the DHCP and DNS services that give out addresses and look up names. Forgetting that is the most common reason for "nothing works on the new network".

## Doing it without cutting yourself off

1. **Write down** what each device is, and which group it belongs in.
2. **Save a copy** of the current settings.
3. **Keep one port** on the old network, so that you can always get back in.
4. **Make one new VLAN**, and move one device that you won't miss.
5. **Test it.** Can it reach the internet? Can it reach your laptop? It should manage the first and fail at the second.
6. **Move the rest** a few at a time.

## What to expect to go wrong

Smart devices often look for each other by calling out to the whole local network. Those calls don't cross between VLANs, so your phone may stop finding the speaker or the television. Many routers have a setting to pass them on, usually called **mDNS** or **Bonjour** forwarding.

If a device refuses to work any other way, you have a choice: allow a little more, or do without the device. Both are reasonable. Just decide on purpose.

## Is it worth it?

For a small flat with a few devices, a guest network is probably enough. If you have cameras, a lot of smart devices, or services that other people use, VLANs are worth an afternoon. Keep them few. Three groups that you understand are safer than nine that you don't.

*This post now includes an older one about VLANs for smart homes.*
