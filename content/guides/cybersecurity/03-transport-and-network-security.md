---
title: Transport and network security
---

# Transport and network security

When a stranger phones and says they're from your bank, you shouldn't tell them your password. You don't know who they are. The bank has the same problem when you ring them, which is why they ask you security questions. Trust has to work in both directions.

A connected device and its service are always strangers on the phone. Their messages cross networks that you don't own and can't see. So each side has to prove who it is, every time.

## Three things to protect

| Promise | What it prevents | In the park |
| --- | --- | --- |
| **Nobody can read it** | Eavesdropping | A stranger learns when the gates are unattended |
| **Nobody can change it** | Tampering on the way | "Water for 5 minutes" becomes "500 minutes" |
| **Both ends are who they say they are** | Pretending | A laptop tells the boxes to open their valves |

[[CAPTION:Table]] What a protected connection promises.

People often think of the first and forget the third. But a perfectly private conversation with the wrong person is still a disaster.

## Use TLS, and check both ends

You don't need to design any of this. **TLS** is the protection behind the padlock in a web browser, and it makes all three promises. Its close relative, **DTLS**, does the same for networks that send separate messages instead of a steady stream.

A web browser normally checks only the website. For devices, check both ends. This is called **mutual TLS**.

```mermaid
sequenceDiagram
    participant D as Watering controller
    participant S as Web service
    D->>S: Hello, I'd like to connect
    S->>D: Here is my certificate. Please send yours
    Note over D: Checks that it is the real service
    D->>S: Here is mine, with proof that I hold its key
    Note over S: Checks that it is one of our boxes
    D->>S: Protected readings
    S->>D: Protected settings
```

[[CAPTION:Figure]] Mutual TLS in outline. Both sides prove who they are before anything useful is sent.

Choose TLS 1.3 for new products. It is simpler than earlier versions, starts faster and leaves out the old methods known to be weak. TLS 1.2 is still acceptable if it is set up well. Turn off anything older.

Use a well-known library, and keep it up to date. The [TLS and DTLS primer](../../primers/tls-and-dtls.md) covers the detail.

### The mistake to look for

During testing, somebody turns off the certificate check because the test service doesn't have a proper certificate. Then the product ships that way. Everything still works, and the traffic still looks scrambled, but the device will talk to anyone.

Add a test that offers the device a false certificate, and make sure that it hangs up.

## Give each device an identity

A **certificate** is like a passport. It says who the holder is, and it is signed by someone that others trust. The signer is called a **certificate authority**.

Don't use one signing key for everything. Keep the most important key offline and locked away, and use it only to approve others for daily work.

```mermaid
flowchart TD
    Root["Main key<br/>Kept offline, rarely used"] --> Dev["Signing key for devices"]
    Root --> Srv["Signing key for services"]
    Dev --> D1["Box 001"]
    Dev --> D2["Box 002"]
    Srv --> S1["Web service"]
```

[[CAPTION:Figure]] If a daily signing key is stolen, you can replace it without starting again.

The [PKI and certificates primer](../../primers/pki-and-certificates.md) explains certificates in more depth. For running them across a fleet, see [zero-touch onboarding](../iot-fleet-operations/01-zero-touch-device-onboarding.md).

### Plan for certificates to run out

Certificates have an end date. Many outages have the same dull cause: one ran out and nobody noticed. Answer these questions before you launch:

- **How does a device get a new certificate?** It should ask by itself, well before the old one ends.
- **What if it was switched off at the time?** A box stored for two years still needs a safe way back in.
- **How does it know the date?** A device whose clock resets to 1970 will think every certificate is wrong.
- **How do you block one device?** You need to be able to refuse a stolen box without affecting the others.
- **What if the main key has to change?** Devices need a way to learn about its replacement.

## Limit what each device may do

Proving who you are doesn't mean that you can do anything. A hotel key opens your room, not everyone's.

Many devices use **MQTT**, a messaging system in which messages are sent to named topics. It is easy to let every device use every topic, and then one stolen box can listen to all of them and send orders in their place. Set the rules on the service:

| Box 001 | May send | May receive |
| --- | --- | --- |
| Its own readings | Yes | No |
| Its own settings | No | Yes |
| Anything for box 002 | No | No |

[[CAPTION:Table]] Simple rules for one device. The service applies them, so a stolen box can't change them.

The service should take the device's name from its certificate, not from the message. Anyone can write "box 002" in a message.

## Leave fewer ways in

- **Let the device make the call.** If it always connects outwards, it doesn't need to accept calls from strangers.
- **Turn off what you don't use.** Test pages, old services and spare sockets are all ways in.
- **Keep networks apart.** If a device joins two networks, it shouldn't pass traffic between them unless that is its job.
- **Check what arrives.** Even a trusted service can send something wrong. "Water for minus five minutes" should be refused.

## Very small devices

Some devices have so little power or memory that a full TLS connection with certificates costs too much. You still have good choices:

| Choice | What it saves | What to watch |
| --- | --- | --- |
| Resume an earlier connection | Most of the opening conversation | Decide how long an old connection stays valid |
| Shared secret instead of a certificate | A lot of data | Each device needs a different one, and the service must guard them all |
| Bare public key instead of a certificate | The bulk of the certificate | Both sides must know the other's key in advance |
| Protect each message, not the connection (OSCORE) | Setting up a connection | Fewer libraries and people know it |

[[CAPTION:Table]] Lighter ways to protect a small device's messages.

Measure before you decide. A full connection once a day may cost less than you fear.

## Before you launch

- [ ] The device hangs up on a service with a false certificate.
- [ ] The service refuses a device it doesn't know.
- [ ] A device can't read or send another device's messages.
- [ ] Certificates renew by themselves, and someone is warned if they don't.
- [ ] We can block one device, and we have tried it.
- [ ] Nothing is listening on the network that we can't explain.
