---
title: Constrained binary payloads
---

# Constrained binary payloads

JSON is easy to read, and most of the time that's worth more than a few bytes. On a slow or expensive network, it isn't. Every byte keeps the radio on for longer, and the radio is usually what empties the battery.

This page is about sending the same facts in fewer bytes.

## How much does it save?

Here is one reading as JSON. It's 86 bytes:

```json
{"sequence":12345,"time":1767225600,"temperature":21.5,"humidity":55.2,"battery":3.62}
```

| Format | Bytes |
| --- | --- |
| JSON | 86 |
| CBOR, with numbers for names | 23 |
| Protocol Buffers | 18 |

[[CAPTION:Table]] The same five values in three formats.

Most of the saving comes from leaving out the names. The device and the server both know that number 2 is the temperature, so there's no need to say it every time.

Before you start, look at the whole message. If security and network headers take 100 bytes, then going from 86 to 18 saves less than you'd think. Sending five readings together often saves more than any format does.

## When to use it

- **Use JSON** when there's mains power and a good connection. It's easier to work with and to debug.
- **Use a binary format** on satellite and low-power networks, or wherever you pay for each byte.
- **Use what the protocol gives you.** LwM2M, for example, already has compact formats.

## Choosing a format

| | CBOR | Protocol Buffers |
| --- | --- | --- |
| **What it is** | Like JSON, but binary | A format that you describe first, and then generate code for |
| **Do you need the description to read it?** | Not to see its shape, but you do to know what the numbers mean | Yes |
| **Size** | Small | Usually a little smaller |
| **Fits well with** | CoAP, LwM2M and security standards | gRPC, and teams that already use it |
| **On a small processor** | Several small libraries | [nanopb](https://github.com/nanopb/nanopb), which needs no dynamic memory |

[[CAPTION:Table]] Both are good. Pick one for a product and use it everywhere.

## Using CBOR

**Use numbers as names, and write down what they mean.** CDDL is a small language for this:

```cddl
reading = {
    0 => uint,            ; sequence number
    1 => uint,            ; seconds since 1970
    2 => int,             ; temperature, hundredths of a degree (2150 is 21.50 °C)
    3 => uint,            ; humidity, tenths of a percent (552 is 55.2%)
    4 => uint,            ; battery, millivolts
    ? 5 => bstr .size 8,  ; status flags, only sent when something is wrong
}
```

The numbers 0 to 23 take one byte each, so use those for what you send most.

**Send whole numbers, not decimals.** 2150 takes three bytes. The number 21.5 often takes five or nine.

**If you sign messages, use one fixed way to write them.** The same facts can be written as CBOR in several ways, and a signature only matches one. The CBOR standard describes a fixed way, called deterministic encoding: the shortest form of each number, names in order, and lengths given at the start.

## Using Protocol Buffers

```protobuf
syntax = "proto3";

package sensor.v1;

message Reading {
    uint32 sequence = 1;
    uint32 time_unix = 2;
    sint32 temperature_centi_c = 3;
    uint32 humidity_deci_percent = 4;
    uint32 battery_mv = 5;
    bytes status_flags = 6;
}
```

- **Give 1 to 15 to the fields that you send most.** They take one byte. Higher numbers take two or more.
- **Use `sint32` for anything that can be negative.** With `int32`, minus one takes ten bytes.
- **Remember that zero looks the same as missing.** A value of 0 isn't sent at all. If the difference matters, mark the field as `optional`.
- **On a small device, set the greatest size of every text and list.** Then the memory is known when you build it. With nanopb, this goes in a separate file:

```text
sensor.v1.Reading.status_flags max_size:8
```

## Never send a C struct as it is

It's tempting to copy a struct from memory straight to the radio. Don't.

```c
struct reading {
    uint8_t  flag;     /* 1 byte, then usually 3 unused bytes */
    uint32_t time;     /* 4 bytes */
    uint16_t voltage;  /* 2 bytes, then usually 2 unused bytes */
};
```

This holds 7 bytes of facts and usually takes 12. The compiler adds the gaps, and another compiler may add different ones. The order of the bytes within a number can also be different on the other side. It works on your desk, and it breaks with the next chip.

The unused bytes are a security problem too. They contain whatever was in memory before.

Write each value yourself, or let a library do it. If you make your own format, put the biggest byte of each number first, as internet standards do.

## Changing it later

Devices stay in use for many years, so your server will get old and new messages at the same time.

1. **Never use a number again.** If 3 meant temperature once, it means temperature for ever. In Protocol Buffers, write `reserved 3;` so that nobody can.
2. **Only add.** New fields are optional, and nothing that exists changes its meaning or its unit.
3. **Ignore what you don't know.** An old server that gets a new field should skip it and carry on.
4. **Check it automatically.** Keep the descriptions in version control. For Protocol Buffers, `buf breaking` stops a change that old devices couldn't read.
5. **Keep real messages from every version** and test against them.

## Checking what arrives

Don't trust a message because it's binary. Check the length before you read. Check that values make sense, and give up safely if they don't. Send your decoder random bytes for an hour, and see whether it survives.

## Further reading

- [RFC 8949](https://www.rfc-editor.org/rfc/rfc8949): CBOR.
- [RFC 8610](https://www.rfc-editor.org/rfc/rfc8610): CDDL.
- [Protocol Buffers documentation](https://protobuf.dev/).
