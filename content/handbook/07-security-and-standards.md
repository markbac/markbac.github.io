---
title: Security and standards
---

# Security and standards

Nobody would break into a greenhouse alarm to learn the temperature. They might use it to find out when a family is away, or to get onto the home network. They might make ten thousand of them attack somebody else at once.

So "who would want to?" is the wrong question. A better one is **"what could somebody do with it?"** This chapter covers how to ask that early, what to protect against, and what the law in the UK and the EU expects from connected products.

> This is a summary to help you plan, and not legal advice. The rules change, so check the current text before you sell a product.

## The whole job, not only the lock

People think of security as keeping attackers out. The **NIST Cybersecurity Framework** describes six jobs, and keeping them out is only one.

| Job | The question | For the greenhouse alarm |
| :--- | :--- | :--- |
| **Govern** | Who decides, and who answers for it? | One named person owns security |
| **Identify** | What do we have, and what matters? | A list of every device, and every library inside it |
| **Protect** | How do we make trouble less likely? | Unique keys, encrypted messages, signed updates |
| **Detect** | How would we know? | A warning when a device behaves oddly |
| **Respond** | What do we do in the first hour? | A short plan that you have practised |
| **Recover** | How do we get back to normal? | Tested backups, and a way to replace keys |

[[CAPTION:Table]] The six jobs in version 2.0 of the NIST framework.

Most teams do plenty of the third and little of the last three. Try this: ask "how would we know?" about your own system, and see how long the silence lasts.

## Think like a burglar, early

**Threat modelling** is an hour with a drawing of the system and one question: what could go wrong here? Do it while the design is still a drawing. **STRIDE** gives you six kinds of trouble to look for at every arrow and box.

| | The trouble | An example | A common defence |
| :--- | :--- | :--- | :--- |
| **S** | Spoofing: pretending to be someone else | A fake sensor sends readings | Every device proves who it is |
| **T** | Tampering: changing something | Someone alters the software | Signed updates and secure boot |
| **R** | Repudiation: denying it happened | "I never changed that setting" | A log that can't be altered |
| **I** | Information disclosure: seeing too much | Readings show that nobody is at home | Encryption, and collecting less |
| **D** | Denial of service: stopping it working | A flood of messages | Limits on how much anyone can send |
| **E** | Elevation of privilege: getting more power | A guest account changes everyone's settings | Give each part only the access it needs |

[[CAPTION:Table]] STRIDE, one letter at a time.

The whole exercise has four steps.

```mermaid
flowchart LR
    D["Draw it"] --> A["Ask what<br>could go wrong"]
    A --> C["Choose what<br>to do about it"]
    C --> K["Check that<br>it worked"]
    K -.->|"The design<br>changed"| D
```
[[CAPTION:Figure]] Go round again whenever the design changes.

You can accept a risk. Write down that you did, who agreed, and why. The [threat modelling pages](../guides/cybersecurity/index.md) go further.

## The usual mistakes

OWASP, a non-profit group, published a list of the ten most common weaknesses in connected devices in 2018. It still describes most of the trouble.

| | The weakness | What to do |
| :--- | :--- | :--- |
| 1 | Weak or shared passwords | A different one for each device, or none at all |
| 2 | Open network services that nobody needs | Close them |
| 3 | Weak apps, websites and APIs around the device | Protect them as carefully as the device |
| 4 | No safe way to update | Signed updates, with a way back |
| 5 | Old or insecure parts | Keep a list of what is inside, and watch for problems |
| 6 | Not enough privacy | Collect less, and protect what you keep |
| 7 | Data sent or stored without protection | Encrypt both |
| 8 | No way to manage devices | Know which you have, and which version each one runs |
| 9 | Insecure settings from the factory | Make the safe setting the normal one |
| 10 | Nothing to stop physical attack | Turn off test connections, and protect the keys |

[[CAPTION:Table]] The OWASP IoT Top 10, in plain words.

## What the law expects

```mermaid
flowchart TD
    E["ETSI EN 303 645<br>A standard: 13 areas of good practice"]
    U["UK: PSTI Act<br>Consumer products<br>In force since April 2024"]
    C["EU: Cyber Resilience Act<br>Nearly all products with software<br>Main rules from December 2027"]
    E -->|"Its first three areas<br>became law"| U
    E -.->|"A good start, but<br>it does not cover everything"| C
```
[[CAPTION:Figure]] One standard and two laws.

### The standard: ETSI EN 303 645

This European standard covers consumer products that connect to the internet. It has thirteen areas:

1. No shared default passwords.
2. A way for people to report weaknesses.
3. Keep software up to date.
4. Store secrets safely.
5. Communicate securely.
6. Leave as little open to attack as possible.
7. Make sure that software hasn't been altered.
8. Keep personal data safe.
9. Cope with power cuts and lost connections.
10. Look at the data that the system collects for signs of trouble.
11. Make it easy for people to delete their data.
12. Make it easy to install and look after.
13. Check the data that comes in.

If you follow only one document, follow this one. The [primer](../primers/etsi-en-303-645.md) explains each area.

### The UK: the PSTI Act

The Product Security and Telecommunications Infrastructure Act has applied since 29 April 2024. A connectable product sold to UK consumers must have:

- no universal default password
- a published way to report security problems
- a published minimum period in which it will get security updates.

### The EU: the Cyber Resilience Act

The Cyber Resilience Act (Regulation (EU) 2024/2847) covers nearly all hardware and software products that can connect to something. A few, such as medical devices and cars, have rules of their own.

| From | What applies |
| :--- | :--- |
| 11 September 2026 | You must report weaknesses that attackers are using, and severe security incidents. A first warning is due within 24 hours |
| 11 December 2027 | Everything else |

[[CAPTION:Table]] The two dates that matter most to a manufacturer.

By the second date, a product must be designed to be secure and must carry the CE mark. You must also keep a list of the software inside it, called a **software bill of materials** (SBOM), as part of its technical documents. You must fix weaknesses for the whole support period. That is at least five years, unless people are expected to use the product for less time.

**Five years is an architecture decision.** It affects the size of the chip, the way you update it, and who will still be paid to look after it.

## Build it in

```mermaid
flowchart LR
    R["Requirements<br>What could<br>go wrong?"] --> D["Design<br>Review it"]
    D --> C["Code<br>Scan it"]
    C --> T["Test<br>Send it nonsense"]
    T --> L["Release<br>Sign it, and<br>list what's inside"]
    L --> O["In use<br>Watch and fix"]
    O -.-> R
```
[[CAPTION:Figure]] Some security at every stage, instead of all of it at the end.

A machine can do much of the checking on every change:

- **Read your code** for risky patterns. For C on small devices, that includes [MISRA C](../standards/misra-c.md).
- **Check your ingredients.** Compare the list of libraries with the known weaknesses.
- **Send nonsense.** Fuzz testing throws thousands of broken messages at the program, to see what falls over.
- **Look for secrets.** Passwords and keys end up in code surprisingly often.

See the primers on [secure coding](../primers/secure-coding-practices.md) and [cryptography](../primers/cryptography-basics.md). Above all, **never invent your own encryption.**

## In short

- Ask what somebody could do with your system, while it is still a drawing.
- Plan for noticing and recovering, and not only for keeping people out.
- Decide on day one how you will send security updates for years.

[Chapter 8](08-software-development-best-practices.md) covers the daily habits that keep all of this going.
