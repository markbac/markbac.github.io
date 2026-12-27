---
title: Designing LwM2M objects and resources
---

# Designing LwM2M objects and resources

LwM2M is a standard way for a server to look after many small devices. The server and the device agree on a list of things that can be read, set or done. This page is about making a good list.

It's worth some care. Once devices are in use, their list is very hard to change.

## How it fits together

- An **object** is one feature, such as "firmware update" or "temperature sensor".
- An **instance** is one copy of it. A device with three temperature sensors has three instances.
- A **resource** is one value or one action inside it.

Together they make an address, with a number for each:

```text
/object/instance/resource

/3/0/9       Device, the only one, battery level
/3/0/4       Device, the only one, restart
/3303/1/5700 Temperature sensor, the second one, its value
```

```mermaid
flowchart LR
    D["Device"] --> O1["Object 3<br/>Device"]
    D --> O2["Object 3303<br/>Temperature"]
    O1 --> I1["Instance 0"]
    O2 --> I2["Instance 0<br/>indoors"]
    O2 --> I3["Instance 1<br/>outdoors"]
    I3 --> R["Resource 5700<br/>the value"]
```

[[CAPTION:Figure]] A server finds any value by following three numbers.

## Look before you make one

Hundreds of objects already exist, for sensors, switches, batteries, updates and more. The [OMA registry](https://technical.openmobilealliance.org/OMNA/LwM2M/LwM2MRegistry.html) lists them. If one fits, use it. Servers may already understand it, and you'll have less to write.

If nothing fits, make your own, and register its number so that it doesn't clash with somebody else's.

## One object, one job

Finish this sentence: "This object is for…"

- "…setting how often the device reports."
- "…reading the temperature."
- "…updating the firmware."

If you need the word "and", you probably have two objects.

## What goes together

Put things in the same object if they change together and belong to the same people. Split them if they don't.

| Question | If yes |
| --- | --- |
| Do these values change at different speeds? | Split them. Settings change once a year, and readings change every minute |
| May different people change them? | Split them. Access is given for each instance, not for each resource |
| Can there be more than one? | Allow several instances |
| Would you ever need one without the other? | Split them, or make one optional |

[[CAPTION:Table]] Questions that decide where a resource goes.

The second one catches people out. If one object holds both a harmless setting and a dangerous command, anybody who may use one may well be able to use the other.

The most common mistake is one big object with settings, readings and commands together. It's easy to start with. Then every change affects everybody who uses any part of it.

## Reading, writing and doing

| Access | Meaning | Use it for |
| --- | --- | --- |
| **R** | The server can read it | Readings, status, serial numbers |
| **RW** | The server can set it and read it back | Settings |
| **W** | The server can set it, but never read it | Passwords and keys |
| **E** | The server can make it happen | Restart, start a test, clear the log |

[[CAPTION:Table]] The four kinds of access.

- **Make settings RW.** The server needs to see what the device is really using. Use W only when reading it back would be a risk.
- **Don't hide an action in a setting.** If writing 1 to "reset" restarts the device, make it an E.
- **Let the device check what it's given.** If a value is out of range, refuse it. Don't quietly use something else.

If an action takes time, add a resource with its status, and another with its result. The firmware update object does this, and it's a good one to copy.

## Describing each resource

| Say | Example |
| --- | --- |
| Number and name | 1, Reporting interval |
| Type | Integer. Others are text, true or false, decimal, time, raw bytes and a link to another object |
| Access | RW |
| Must every device have it? | Yes |
| Unit and range | Seconds, 60 to 86,400 |
| Value at the start | 3,600 |
| What happens when it changes | Applies after the next report |
| Kept after a restart? | Yes |

[[CAPTION:Table]] A complete description. The last four rows are the ones people forget.

Give names that a stranger would understand. "Reporting interval" is better than "RptIntvl". Leave the name of your product out of it, because the next product may use it too.

## One or many

Ask: "Could there ever be two?" If there might be, allow several instances from the start. It costs nothing now, and it's a painful change later.

Be careful with history. An object isn't a good place for thousands of log entries. Send them as they happen, or offer them as a file.

## Changing it later

- **Never change the meaning of a number.** Old devices will still use the old one.
- **Add new things as optional.** Then older devices are still correct.
- **If the change is bigger than that, make a new version of the object.** The standard lets a device say which version it has.

## Before you publish it

1. Can you say what it's for in one sentence, without "and"?
2. Have you looked for an existing one?
3. Are settings, readings and commands apart, wherever different people use them?
4. Does every resource have a unit, a range and a starting value?
5. Can a mistake in one value break the device? What stops that?
6. Has somebody who writes the server read it?

## Further reading

- [OMA Lightweight M2M](https://omaspecworks.org/what-is-oma-specworks/iot/lightweight-m2m-lwm2m/): the standard.
