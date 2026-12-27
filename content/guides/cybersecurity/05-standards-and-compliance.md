---
title: Standards and regulatory compliance
---

# Standards and regulatory compliance

You can't tell by looking whether a plug is safe, so there are rules about how plugs are made and marks to show that they were followed. Connected products now have rules of the same kind. Most of them ask for things that a careful team would do anyway.

This chapter covers the main rules for the UK and the EU, as they stood in December 2026. It is a starting point, not legal advice. Check the current text, and ask a specialist about your own product.

## Which ones apply to you?

```mermaid
flowchart LR
    A{"Where will<br/>you sell it?"} -->|UK| B{"Is it a consumer<br/>product?"}
    A -->|EU| C["Cyber Resilience Act"]
    B -->|Yes| D["PSTI Act"]
    B -->|No| E["No general product law yet.<br/>Customers may ask for a standard"]
    C --> F{"Does it use radio, such as<br/>Wi-Fi or a mobile network?"}
    F -->|Yes| G["Radio equipment<br/>rules as well"]
```

[[CAPTION:Figure]] A first look at which rules matter. Some kinds of product have their own rules instead.

Laws and standards do different jobs. A **law** says what you must achieve. A **standard** describes a good way to do it, and following one is often the easiest way to show that you meet the law.

| Name | Kind | Applies to | Started |
| --- | --- | --- | --- |
| PSTI Act 2022 | UK law | Consumer products that can connect | 29 April 2024 |
| Radio equipment rules on cyber security | EU law | Most radio products that connect to the internet | 1 August 2025, until the Cyber Resilience Act takes over on 11 December 2027 |
| Cyber Resilience Act | EU law | Most hardware and software that can connect | In stages, from 2026 |
| ETSI EN 303 645 | Standard | Consumer connected products | First published in 2020 |
| IEC 62443 | Set of standards | Factories and other industrial sites | |
| NIST IR 8259A | US guidance | Connected devices in general | 2020 |

[[CAPTION:Table]] The main laws and standards for connected products.

## ETSI EN 303 645: a good place to start

Even if no law applies to you, this standard is a useful list. It sets out 13 areas for consumer products, and most of them suit any connected device. The first three matter most:

1. **No shared default passwords.** Give each product its own, or have the user set one.
1. **A way to report problems.** Tell people how to contact you, and act on what they send.
1. **Keep the software updated.** Make updates safe and easy, and say how long they will continue.

Each area contains several requirements. Some are compulsory if you claim to meet the standard, and others are recommended. The [ETSI EN 303 645 primer](../../primers/etsi-en-303-645.md) lists all 13.

## UK: the PSTI Act

The Product Security and Telecommunications Infrastructure Act 2022 covers consumer products that can connect to the internet or to a network. Some products are left out, including electric car charge points, medical devices, and laptop and desktop computers.

It turns those first three areas into law:

| Duty | What it means |
| --- | --- |
| **Passwords** | Each product has its own, or the user chooses one. It must not be easy to guess, or simply made from the serial number |
| **Reporting problems** | Publish at least one contact, and say when people will get a reply and progress updates |
| **Support period** | Publish how long security updates will continue. You can extend the period, but you can't shorten it |

[[CAPTION:Table]] The three security duties for manufacturers under the PSTI Act.

The information must be free, in English and easy to find. If you sell the product on your own website, show the support period as clearly as its main details. The product must also come with a statement that it meets the rules.

Importers and sellers have duties too. The largest fine is £10 million or 4% of worldwide revenue, whichever is greater.

## EU: the Cyber Resilience Act

This law covers most products with software in them that can connect to something, whether they are sold to consumers or businesses. Some products with their own rules, such as cars and medical devices, are left out.

It arrives in stages:

```mermaid
timeline
    title Cyber Resilience Act
    December 2024 : The law comes into force
    11 September 2026 : Reporting duties begin
    11 December 2027 : Most other duties begin
```

[[CAPTION:Figure]] The main dates. Reporting has already started.

### Reporting: already in force

You must report two things: a weakness in your product that someone is **already using**, and a **serious incident** that affects its security. Products that are already on the market count too.

| When | What to send |
| --- | --- |
| Within 24 hours of finding out | An early warning |
| Within 72 hours of finding out | A fuller report |
| Within 14 days of a fix being available, for a weakness | A final report |
| Within a month of the fuller report, for an incident | A final report |

[[CAPTION:Table]] Reporting times under the Cyber Resilience Act.

Reports go through one website run by ENISA, the EU's cyber security agency. Twenty-four hours is not long, and weekends count. Decide now who will notice, who will decide and who will send the report.

### From December 2027

- **Secure by design.** Work out the risks, and deal with them as you design the product.
- **A list of what's inside.** Keep a record of the software parts in a form that a computer can read. This is a **software bill of materials**, and it must cover at least the main parts you use directly.
- **Support for at least five years**, unless people are expected to use the product for less time than that.
- **Evidence and a CE mark.** Show that the product meets the rules before you sell it.

The largest fine is €15 million or 2.5% of worldwide turnover, whichever is higher.

## Let people tell you about problems

Both laws expect you to handle reports from outside, and it is worth doing anyway. The person who finds a weakness may be trying to help you, so make it easy for them.

Put a small text file on your website at `/.well-known/security.txt`. RFC 9116 describes what goes in it:

```text
Contact: mailto:security@example.com
Expires: 2027-12-01T00:00:00Z
Policy: https://example.com/security-policy
Preferred-Languages: en
```

`Contact` and `Expires` are required. Set a reminder to renew the file, because an old one looks abandoned.

Then agree what happens when a message arrives:

```mermaid
flowchart LR
    A["Say thank you,<br/>quickly"] --> B["Check it<br/>is real"]
    B --> C["Fix it and<br/>release the fix"]
    C --> D["Tell customers<br/>and give credit"]
    B -->|"Already being used?"| E["Report it within<br/>24 hours in the EU"]
```

[[CAPTION:Figure]] What to do with a report of a weakness.

Promise only what you can do. A slow promise that you keep is better than a fast one that you break.

## Collect evidence as you go

Trying to prove everything at the end is miserable. If you follow the earlier chapters, you already have most of what you need.

| You may be asked | Where the answer comes from |
| --- | --- |
| How did you decide what to protect? | Your [threat model](01-threat-modeling-foundations.md) and its decisions |
| How do you protect the keys? | Your [hardware](02-hardware-and-silicon-security.md) choices and the factory test records |
| How do you protect the data on its way? | Your [network](03-transport-and-network-security.md) tests, including the false certificate |
| How will you fix problems? | Your [update](04-secure-firmware-updates-ota.md) tests and rollout plans |
| What is inside the product? | The software list made with each release |

[[CAPTION:Table]] Evidence that you can collect while you work.

## Before you sell it

- [ ] We know which laws apply in each country where we sell.
- [ ] Each product has its own password, or the user sets one.
- [ ] Our security contact works, and someone reads the messages.
- [ ] We have published the support period, and we have the money and people to honour it.
- [ ] We can list the software parts in every version we support.
- [ ] We know who would send a report within 24 hours, including at a weekend.

## Read the originals

- [PSTI security requirements](https://www.legislation.gov.uk/uksi/2023/1007/schedule/1) on legislation.gov.uk
- [Cyber Resilience Act](https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng) on EUR-Lex, and the European Commission's page about [reporting](https://digital-strategy.ec.europa.eu/en/policies/cra-reporting)
- [ETSI's page on consumer connected products](https://www.etsi.org/technologies/consumer-iot-security), with the standard as a free download
