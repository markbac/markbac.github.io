---
title: Platforms and operations
---

# Platforms and operations

What the software runs on, and how its parts send messages to each other. The [Tech Radar](index.md) page says what the rings mean.

## Adopt

| Entry | What it's for | Topics |
| --- | --- | --- |
| Docker | Packing a program with everything it needs, so that it runs the same on your computer and on the server. | cloud, delivery |
| [FreeRTOS](../primers/rtos-and-freertos.md) | Small devices that do several things at once. It decides which task runs next. If your device does one thing, a simple loop may be enough. | embedded |
| [Google Cloud Platform](../primers/iot-on-google-cloud.md) | Running services and storing data without your own servers. Know what each part costs before you depend on it. | cloud |
| [MQTT](../primers/mqtt.md) | Messages to and from devices on slow or unreliable networks. A device sends to a broker, and the broker passes it on. | iot |
| [Serverless](../primers/serverless-computing.md) | Work that comes in bursts. You pay when it runs, and nothing when it doesn't. For steady, heavy work, a server is often cheaper. | cloud |
| Yocto Project | Building your own Linux for a device, with only the parts you need. It's powerful and slow to learn. | embedded |

[[CAPTION:Table]] Platforms that I'd use.

## Assess

| Entry | What it's for | Topics |
| --- | --- | --- |
| CloudEvents | One agreed way to label an event: where it came from, what kind it is and when it happened. Useful when events cross between systems. | cloud, data |

[[CAPTION:Table]] Platforms to look into.
