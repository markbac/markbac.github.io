---
title: Connectivity and protocol trade-offs
---

# Connectivity and protocol trade-offs

To tell someone something, you might shout across the room, phone them or send a postcard. Each is right sometimes. Shouting is free, but it doesn't go far. A postcard goes anywhere, but it is slow and holds very little.

Radios are the same. None of them goes a long way, carries a lot, uses little power and costs nothing. You choose what to give up.

## Start with four questions

1. **How far?** Across a room, across a site or across the country?
1. **How much, and how often?** A few numbers an hour, or a constant stream?
1. **What powers it?** Sending is often the most expensive thing a small device does.
1. **Who runs the network?** Using someone else's costs money each month. Running your own costs time.

## Ways to connect

| Choice | Reach | Power use | Good for | The catch |
| --- | --- | --- | --- | --- |
| **Cable** | A building | Can carry power too | Fixed equipment | Someone has to run the cable |
| **Bluetooth Low Energy** | A room or two | Very low | Wearables, setting up a device from a phone | Needs a phone or gateway nearby |
| **Thread or Zigbee** | A building, passed from device to device | Low | Homes and offices with many small devices | Needs a gateway, and enough devices to pass messages on |
| **Wi-Fi** | A building | High | Devices with mains power, large amounts of data | Relies on someone else's password and router |
| **LoRaWAN** | A few kilometres | Low | Many sensors sending a few numbers | Small, infrequent messages, and usually your own gateway |
| **LTE-M or NB-IoT** | Wherever there is coverage | Low to medium | Devices spread over a wide area | A monthly cost, and coverage varies |
| **4G or 5G** | Wherever there is coverage | High | Gateways, vehicles, video | Cost and power |
| **Satellite** | Almost anywhere outdoors | High for each message | Ships, deserts, mountains | Cost, and a clear view of the sky |

[[CAPTION:Table]] Common ways to connect a device, and what you give up with each.

The [mobile networks primer](../../primers/cellular-lpwan.md) compares LTE-M and NB-IoT in detail.

This chart gives a first answer. Treat it as somewhere to start, not a rule.

```mermaid
flowchart LR
    A{"Mains power<br/>or a cable?"} -->|Yes| B["Cable, Wi-Fi<br/>or 4G"]
    A -->|"No, battery"| C{"Is a gateway or<br/>phone close by?"}
    C -->|"In the same building"| D["Bluetooth, Thread<br/>or Zigbee"]
    C -->|"On the same site"| E["LoRaWAN"]
    C -->|No| F["LTE-M<br/>or NB-IoT"]
```

[[CAPTION:Figure]] A first choice of connection.

In the park, the soil sensors use LoRaWAN. They are spread over a wide site, they send very little, and one gateway in the hut can hear them all. The gateway uses 4G, because the hut has mains power but no phone line.

### Rules about using the air

Radio space is shared, so there are rules. In the UK and Europe, the main LoRaWAN channels allow each device to transmit for no more than 1% of the time. For a soil sensor that is plenty. For a camera it is hopeless.

### Networks don't last for ever

A device may outlive its network. In the UK, 3G has already been switched off, and 2G will go by 2033 at the latest. If your product should last 10 years, ask the network operator what it has promised, and don't choose a technology that is on its way out.

## How the messages travel

The radio carries the message. You also need an agreed way to send it, known as a **protocol**. Three are common:

| | MQTT | CoAP | HTTP |
| --- | --- | --- | --- |
| **Like** | A noticeboard with topics | Short notes, each with a reply | A form sent to an office |
| **How it works** | Devices send messages to a central broker, which passes them on | A device asks and another answers, in very small messages | The same as a web page |
| **Good for** | Many devices, and commands sent to them | Small devices on slow networks | Gateways and occasional reports |
| **The catch** | Usually keeps a connection open | Fewer people and tools know it | Larger messages |

[[CAPTION:Table]] Three common ways to send messages.

There is no prize for the cleverest choice. If your service and your team already use MQTT and the device can manage it, that is a good reason to use it. The [MQTT](../../primers/mqtt.md) and [CoAP](../../primers/coap.md) primers go further.

### Send less

The cheapest message is the one you don't send.

- **Send what changed.** If the soil is as damp as it was an hour ago, say so once a day.
- **Send several readings together.** Starting a conversation often costs more than the readings themselves.
- **Use a compact form.** Numbers sent as [CBOR](../../primers/cbor.md) take less room than the same numbers sent as text.
- **Reuse the connection.** Protecting a new connection takes several messages. Pick up an earlier one if you can, as [network security](../cybersecurity/03-transport-and-network-security.md) explains.

### Connections that die quietly

Mobile networks often close a connection that has been silent for a while, and neither end is told. The device thinks it is connected, and so does the service. Nothing arrives.

Send a small "are you there?" message from time to time, and reconnect if there's no answer. How often depends on the network and on your battery, so test it. A device that only sends a few times a day may do better to connect, send and hang up.

## Test it where it will live

Coverage maps show the outdoors. Your device may be in a cellar, a metal cabinet or a flower bed.

1. Take a test device to the worst place, not the best.
1. Leave it for at least a week. Rain, leaves and parked vans all make a difference.
1. Record the signal strength and how many tries each message takes.
1. Then unplug the gateway, and see what everything does.

## Before you choose

- [ ] We know how much data each device sends in a day.
- [ ] We have tested the signal in the worst place that we expect to use.
- [ ] We know what the network costs for the whole life of the product.
- [ ] The network should last as long as the product.
- [ ] A device notices a dead connection and recovers by itself.
