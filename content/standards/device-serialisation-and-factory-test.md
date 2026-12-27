---
title: Serialisation, provisioning and factory test
---

# Serialisation, provisioning and factory test

This is about the last few minutes that a device spends in the factory. It gets a number, a secret and a test, and then it's locked and packed. If something goes wrong here, you find out from your customers.

```mermaid
flowchart LR
    A["Load the<br/>software"] --> B["Test the<br/>hardware"]
    B --> C["Give it an identity<br/>and a key"]
    C --> D["Lock it"]
    D --> E["Check the<br/>finished product"]
    E --> F["Label<br/>and pack"]
```

[[CAPTION:Figure]] One order that works. Test before you give a device an identity, so that you don't waste them on boards that fail.

## Give every device an identity

A device usually has several numbers, and each has a different job.

| Number | What it's for | Where it's kept |
| --- | --- | --- |
| **Serial number** | People: support, stock, repairs | On the label and in the device |
| **Network address** (MAC) | Wi-Fi, Bluetooth or Ethernet | In the radio chip |
| **IMEI** | The mobile network | In the cellular module |
| **Device certificate** | Proving to your service that it's really this device | In the device. Its private key is in protected storage |

[[CAPTION:Table]] The usual identifiers, and who uses them.

1. **Never use a number twice.** One system hands them out, and it refuses a duplicate.
2. **Never use a serial number as a secret.** It's printed on the outside.
3. **Print it as a code that a phone or scanner can read,** as well as in letters. Scan each label before the device leaves, to prove that it can be read and that it's on the right device.
4. **Leave out letters that look alike,** such as O and 0, if people will have to type it.

If your customers scan your boxes in their own systems, look at the GS1 standards. They say how to put a product number and a serial number into one code.

## Give every device its own key

Each device needs a private key that nobody else has. If all devices share one, somebody only has to take one apart to pretend to be any of them.

The safest way is to let the device make its own key and never let it out:

```mermaid
sequenceDiagram
    participant S as Factory station
    participant D as Device
    participant A as Signing service
    participant C as Your cloud service

    S->>D: Make a key pair
    Note over D: The private key<br/>stays inside
    D-->>S: Here's my public key
    S->>A: Please sign a certificate for it
    A-->>S: Signed certificate
    S->>D: Store the certificate, then lock it
    S->>C: This device exists
    C-->>S: Got it
```

[[CAPTION:Figure]] The private key never leaves the device, so the factory can't lose it.

1. **Use protected storage.** This may be a separate security chip, or part of the main processor.
2. **Never put a key in the firmware file.** Everybody who gets the file gets the key.
3. **Keep your most important signing key away from the factory.** Give the factory a lesser one that you can cancel. Keep the main one offline.
4. **Limit what the factory can sign.** If you ordered 10,000 devices, the 10,001st request should fail.
5. **Plan for the network going down.** Decide whether the line stops, or stores its work and sends it later.

## Test it

A test station holds the board, presses pins against it and runs the same checks each time. Every check should have a limit in numbers, not an opinion.

| Check | What it finds |
| --- | --- |
| Look for short circuits before turning on the power | Bad soldering, before it damages anything |
| Measure the current, both awake and asleep | Wrong or damaged parts, and a battery that would run flat early |
| Load the software, then read it back | A bad copy |
| Try every sensor, button, light and connector | Missing and broken parts |
| Test the radio through a cable or in a shielded box | A weak radio. In the open, you'd hear the other stations |
| Calibrate, if the product needs it | Small differences between parts |

[[CAPTION:Table]] Checks that most connected devices need.

Then test the **finished** product, briefly. A board can pass every check and be damaged when somebody puts it in its case.

Test the station too. Keep a few boards that you know are good and a few that you know are bad, and run them every day. If a bad board passes, stop.

> [!TIP]
> Design the board for this. Ask for test points and a way to start the tests while you're still drawing the circuit. Later, you can't add them cheaply.

## Lock it

During development, engineers connect a debugger to see inside the processor. An attacker can use the same connection to copy the software and the keys. So turn it off before the product leaves.

1. **Lock it last,** after every test that needs it.
2. **Check that it's locked.** Try to connect. If it works, the device fails.
3. **Remove test commands** from the software that you ship.
4. **Decide how you'll look at returned devices.** On many chips, the strongest lock can't be undone, even by you. Some chips have a debug lock that opens with a key. If yours does, you can have both.

## Keep the records

For each device, store its identifiers, the software version, every measurement, which station tested it, and when. Never store private keys.

You'll need this on the day a customer reports a fault. Then the question is "Which other devices were made with that batch of parts?" With records, it takes a minute. Without them, you may have to recall everything.

- **Look at the numbers, not only at pass or fail.** If a current creeps up all week, something is changing, and you can fix it before devices start to fail.
- **Block the devices that fail.** Their identity shouldn't work on your service, even if one leaves the building.
- **Follow the ones you repair.** They go through every check again from the start.
