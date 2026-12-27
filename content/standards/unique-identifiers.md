---
title: Unique identifiers
---

# Unique identifiers

Every order, device and message needs a name that nothing else has. It sounds simple, and changing it later is very hard, because the identifier ends up in every database, log and link.

**If you have no special needs, use UUID version 7.** The rest of this page explains why, and when to choose something else.

## Three kinds

```mermaid
flowchart LR
    Q{"What makes<br/>it unique?"} --> A["One database counts<br/>1, 2, 3 ..."]
    Q --> B["Random<br/>UUID v4, NanoID"]
    Q --> C["The time, plus random<br/>UUID v7, ULID"]
```

[[CAPTION:Figure]] Three ways to make an identifier.

**Counting** is small, fast and easy to read. But one database has to hand out every number. A device without a connection can't make one. People can also learn from the numbers: if today's order is 5,000 and yesterday's was 4,900, everybody knows how your day went. They can try 5,001 too, and if your access checks are weak, they'll see it.

**Random** identifiers can be made anywhere, and give nothing away. The price is that they arrive in no order, and that's hard work for a database.

**Time, then random** gives you most of both. You can make them anywhere, and new ones come after old ones. They do tell people when they were made.

## Comparing them

| Identifier | Size | In order? | Good for | Take care |
| --- | --- | --- | --- | --- |
| **Database counter** | 8 bytes | Yes | One database, internal use | Easy to guess, and can't be made elsewhere |
| **UUID v7** | 16 bytes | Yes, by time | Most things | Shows when it was made |
| **UUID v4** | 16 bytes | No | Hiding the time | Slows down big, busy tables |
| **ULID** | 16 bytes, 26 letters as text | Yes, by time | Shorter text | Fewer databases know it |
| **Snowflake** | 8 bytes | Yes, by time | Very high volumes in little space | Every machine needs its own number |
| **NanoID** | 21 letters as text, by default | No | Short links | It's text, so it takes more space |
| **UUID v1** | 16 bytes | Partly | Nothing new | Can show a machine's network address |

[[CAPTION:Table]] Common identifiers. The time inside a v7 UUID and a ULID is in milliseconds.

## Why the order matters

Databases usually keep keys sorted, in blocks called pages. New keys that are in order all go at the end. Random ones go anywhere. When a page is full, the database has to split it in two and move half of the keys.

```mermaid
flowchart LR
    subgraph V7["In order (v7)"]
        A["Page 1<br/>full"] --> B["Page 2<br/>full"] --> C["Page 3<br/>new keys go here"]
    end
    subgraph V4["Random (v4)"]
        D["Page 1<br/>half full"] --> E["Page 2<br/>splitting"] --> F["Page 3<br/>half full"]
    end
```

[[CAPTION:Figure]] New keys at the end keep the pages full. Random keys leave gaps.

Gaps make the index bigger, so less of it fits in memory, and everything slows down. With a few thousand rows you'll never notice. With hundreds of millions, you might. Measure it with your own data before you change anything.

## Rules

1. **Store a UUID as a UUID.** As 16 bytes it takes less than half the space of its 36 letters. PostgreSQL has a `uuid` type. In MySQL, use `BINARY(16)`.
2. **Don't write your own generator** if your language or database has one. Python has `uuid.uuid7()` from version 3.14, and PostgreSQL has `uuidv7()` from version 18.
3. **An identifier isn't a password.** Always check that the person may see the thing. Make reset links and access keys with a generator meant for secrets.
4. **Don't put meaning in it.** If the identifier contains a country or a product type, one day the thing will move, and the identifier will be wrong.
5. **Think before you show one to people.** If somebody has to read it over the phone, give them a short reference as well.
6. **If the time is private, don't use v7 in public.** Use v4 or NanoID there.

## Small devices

A device needs two things to make a UUID v7: the time and good random numbers.

- **Random numbers** must come from the chip's hardware generator. If you use an ordinary `rand()` with the same starting value, every device makes the same identifiers.
- **The time** is a problem after a power cut, when many devices don't know it yet. Give each record a simple counter that never goes backwards, together with the device's own identifier. The server can add a UUID when the record arrives.

This makes one in C, if you have both:

```c
#include <stdbool.h>
#include <stddef.h>
#include <stdint.h>

/* Fills buffer with random bytes. Returns true if it worked. */
typedef bool (*RandomFn_t)(uint8_t *buffer, size_t length);

/* Makes a version 7 UUID. Returns true if it worked. */
bool UUID7_Make(uint8_t out[16], uint64_t unixMs, RandomFn_t getRandom)
{
    bool isMade = false;

    /* Bytes 6 to 15 are random. */
    if ((out != NULL) && (getRandom != NULL) && getRandom(&out[6], 10U))
    {
        /* Bytes 0 to 5 are the time, biggest part first. */
        for (size_t i = 0U; i < 6U; i++)
        {
            out[i] = (uint8_t) (unixMs >> (40U - (8U * i)));
        }

        /* Mark it as version 7, and as the standard kind of UUID. */
        out[6] = (uint8_t) (0x70U | (out[6] & 0x0FU));
        out[8] = (uint8_t) (0x80U | (out[8] & 0x3FU));
        isMade = true;
    }

    return isMade;
}
```

## Further reading

- [RFC 9562](https://www.rfc-editor.org/rfc/rfc9562): the standard for UUIDs, including version 7.
