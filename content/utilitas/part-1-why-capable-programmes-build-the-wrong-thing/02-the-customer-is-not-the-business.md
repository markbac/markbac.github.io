---
title: "Chapter 2: The Customer Is Not the Business"
---

# Chapter 2: The Customer Is Not the Business

The most expensive misunderstanding in product and programme engineering fits into six words: **the customer is not the business.**

The business commissions the programme, negotiates the contract, allocates the budget, and chairs the steering committee. In many organisations - especially business-to-business equipment suppliers, defence and infrastructure contractors, and internal enterprise platform groups - the business is the only voice engineering teams ever hear. Requirements arrive from commercial or product intermediaries. Trade-offs are adjudicated by internal sponsors. Acceptance is signed off against a contractual checklist.

The customer is someone else entirely. The customer is the organisation and the human beings whose real-world operation the product enters: the depot technician bolting hardware onto cold steel at two in the morning, the control-room operator deciding whether to trust an alarm enough to stop a train, the maintenance planner paying for false call-outs, and the fleet engineer keeping the system alive in year six.

Even when an internal team builds tooling for its own company, the executive sponsor funding the project and the operational staff living inside the tool every day rarely share identical incentives. Whenever an engineering organisation confuses satisfying internal commercial intermediaries with solving the customer's operational problem, it builds specifications that pass factory acceptance and fail in the field.

---

## Commercial mediation and signal loss

Information degrades every time it crosses an organisational boundary with different incentives.

1. **The operational user** experiences concrete physical and workflow friction: glare on a screen, intermittent cellular coverage in a valley, twenty false alarms per shift, or a calibration routine that requires two pairs of hands on a ladder.
2. **The customer's procurement team** translates those operational needs into tender clauses optimised for contractual leverage, vendor comparison, and fixed-price risk transfer.
3. **The supplier's sales and bid team** interprets those tender clauses through the lens of winning the deal at an acceptable headline price before quarter-end.
4. **Internal product or programme management** distils the won contract into feature backlogs and milestone gates.
5. **Engineers and architects** receive the resulting backlog items stripped of physical context, operational consequences, and economic weight.

```bpmnt
pool Customer organisation
  lanes Operational user, Procurement
  lane Operational user
  start Field problem
  task Describe friction on site
  lane Procurement
  task Rewrite needs as tender clauses
  send Issue tender ~> Receive tender
  end Tender issued

pool Supplier organisation
  lanes Sales and bid, Product or programme management, Engineering
  lane Sales and bid
  receive Receive tender
  task Interpret clauses to win the deal
  lane Product or programme management
  task Slice contract into feature tickets
  lane Engineering
  task Design from the ticket alone
  end Product built
```
[[CAPTION:Figure]] Commercial mediation as a process. The user's need changes hands four times before engineering sees it, and no step leads back to the user.

Nothing in that chain requires bad faith. Every link performs the job its incentives reward. Yet by the time a requirement reaches the engineer choosing a connector, timeout strategy, or user-interface flow, ninety percent of the operational signal has been filtered out.

Insulating engineers from customers is often defended as "protecting engineering focus" or "keeping a single commercial voice". In practice, it deprives the people making hundreds of micro-decisions every week of the exact context required to make those trade-offs sensibly.

---

## The asymmetric ambiguity gap

High-level requirements always contain gaps and unstated assumptions. No specification short of finished code and manufacturing drawings specifies every behaviour under every edge condition. What wrecks commercial value is not that gaps exist, but **the systematically opposite directions in which different parties fill them**.

Consider any high-level statement in a commercial agreement or product charter: *"System shall support remote fleet firmware updates"*, *"Device shall operate across standard UK industrial environments"*, or *"Platform shall integrate with customer asset management workflows."*

The moment ink dries on that sentence without explicit operational bounds, an **asymmetric ambiguity gap** opens:

- **The customer silently fills the gap upward toward maximum functionality.** To the customer's engineering and operations teams, *"remote fleet firmware updates"* naturally implies staged canary rollouts, automatic cryptographic rollback on brown-out, zero downtime during operational shifts, delta compression over weak 2G/LTE-M coverage, and audit logs per asset. Why would anyone buy a fleet system without those?
- **The business silently fills the exact same gap downward toward minimum cost and time.** To the bid manager and finance sponsor pricing the work, *"remote fleet firmware updates"* means a single binary download endpoint over clean lab Wi-Fi or strong cellular signal, because pricing delta-compressed dual-bank atomic updates might push the bid above the target price ceiling.

For months during development, this divergence remains invisible. Both sides read the same high-level status report - *"Remote update feature: Green, 85% complete"* - and feel reassured, because each side pictures a completely different product behind the words. The collision waits until customer acceptance testing or live rollout, where it explodes into unbudgeted emergency engineering, commercial penalties, or damaged trust.

---

## The forgotten country: day-two operational reality

Even wider than the gap between customer expectations and commercial pricing is a third blind spot shared by both procurement buyers and bid teams: **day-two operational reality**.

Commercial negotiations obsess over **day-one functional capability** - what the product does during a clean twenty-minute demonstration when brand new, properly configured, fully charged, and sitting on a bench with strong network signal. Almost nobody in a bid workshop asks:

- How are four hundred units commissioned in snow or darkness when barcodes are mud-splattered and cellular backhaul has not yet been provisioned?
- How does a technician diagnose whether a silent unit has a dead battery, a sheared cable, a revoked certificate, or a mast outage without unbolting it and shipping it back to the factory ("No Fault Found" returns routinely exceed forty percent of industrial hardware warranty volume)?
- What happens when sensor drift, firmware certificate expiry, or mobile network sunsetting (`2G/3G` switch-off) hits fifty thousand deployed units in year five?
- How is a faulty unit swapped in ten minutes so the underlying asset returns to service without re-keying historical calibration records?

Day-two operational friction rarely appears in tender documents because procurement staff do not climb masts or service bogies. If engineers never observe the operational environment directly, day-two costs go unaddressed during design - only to surface after launch as crippling support overhead, truck-rolls, and operator abandonment.

---

## Direct line of sight is an informational control, not a perk

Letting engineers watch real users install, operate, maintain, and curse at systems in the field is sometimes treated as a morale exercise. Morale often improves, but that is a side effect. The primary effect is **informational accuracy at the point of technical trade-off**.

An embedded engineer who has spent a single wet Tuesday night in a rail depot or water treatment works never designs a six-screen touchscreen pairing ritual or buries diagnostic LEDs on the underside of a bulkhead bracket. An architect who has watched field support spend three hours chasing a silent modem builds compact local fault counters and last-gasp brown-out frames into version one without needing a fifty-page specification clause.

When inevitable schedule or BOM trade-offs arise mid-programme, engineers with direct customer line of sight cut ornament that users never touch while fiercely protecting the diagnostic, reliability, and workflow properties on which operational life actually depends. Without that line of sight, trade-offs are made blind - optimising local development convenience while quietly bankrupting field usefulness.
