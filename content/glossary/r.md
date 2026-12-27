---
title: R
---

# R

## R Language
A language and free environment for statistical computing and graphics, widely used by statisticians and data scientists.

See also: [Python](p.md#python).

## RACI
**Responsible, Accountable, Consulted, Informed.** A responsibility matrix that sets out, for each task or deliverable, who does the work, who is accountable for it, who is consulted and who is kept informed.

| Task | Office manager | Finance | IT | All staff |
| --- | --- | --- | --- | --- |
| Choose the new printer | A, R | C | C | I |
| Pay for it | A | R | I | |
| Set it up | A | | R | I |

[[CAPTION:Table]] An invented RACI chart. Each task has only one A.

## RAD
**Rapid Application Development.** An approach that develops software quickly through prototypes, workshops, early user testing and component reuse, with less formal documentation.

See also: [Rapid Application Development](#rapid-application-development), [DSDM](d.md#dsdm), [Joint Application Development](j.md#joint-application-development).

## RAD Environment
A development tool that combines a language and an IDE with a toolbox of ready-made user interface components, for building applications quickly.

See also: [IDE](i.md#ide), [RAD](#rad).

## Radius
**RADIUS: Remote Authentication Dial-In User Service.** The protocol (RFC 2865) that network access servers use to authenticate users, authorise their access and record their usage against a central server. It is widely used for broadband, Wi-Fi and VPN access.

![A broadband server asks RADIUS whether to let a user in](images/15008859.png)

[[CAPTION:Figure]] A broadband server asks RADIUS whether to let a user in.

See also: [NAS](n.md#nas), [EAP](e.md#eap), [FNA](f.md#fna).

## RAN
**Radio Access Network.** The part of a mobile network between devices and the core: the base stations and their controllers. GERAN, UTRAN and E-UTRAN are the 2G, 3G and 4G versions.

![The radio access network connects phones to the core network](images/15008865.png)

[[CAPTION:Figure]] The radio access network connects phones to the core network.

See also: [GERAN](g.md#geran), [UTRAN](u.md#utran), [E-UTRAN](e.md#e-utran), [Backhaul](b.md#backhaul).

## RANAP
**Radio Access Network Application Part.** The UMTS signalling protocol on the Iu interface between the radio access network (the RNC) and the core (MSC or SGSN).

See also: [RNC](#rnc), [UTRAN](u.md#utran).

## RANCID
**Really Awesome New Cisco confIg Differ.** An open-source tool that logs in to network devices, collects their configurations, stores them in version control and reports changes.

## Rapid Application Development
See [RAD](#rad).

## RARP
**Reverse Address Resolution Protocol.** An obsolete protocol (RFC 903) with which a device that knows only its MAC address asks a server for its IP address. BOOTP and DHCP replaced it.

See also: [BOOTP](b.md#bootp), [DHCP](d.md#dhcp).

## RAS
**Registration, Admission and Status.** The part of H.323 (in H.225) with which endpoints register with a gatekeeper and ask permission to make calls. RAS also stands for remote access server.

See also: [H.323](h.md#h323).

## RDBMS
**Relational Database Management System.** A database system based on Edgar Codd's relational model, which stores data in tables with rows and columns and is queried with SQL.

![The parts of a database server, in memory and on disk](images/15008871.png)

[[CAPTION:Figure]] The parts of a database server, in memory and on disk.

See also: [SQL](s.md#sql), [NoSQL](n.md#nosql).

## RDP
**Remote Desktop Protocol.** Microsoft's protocol for using another computer's desktop over a network, on TCP and UDP port 3389.

## Reading Inspection
An inspection that follows every step of the full process except the inspection meeting.

See also: [Inspection](i.md#inspection).

## Refactoring
Improving the internal structure of code without changing what it does, in small steps backed by tests.

See also: [Technical Debt](t.md#technical-debt), [TDD](t.md#tdd).

## Regression testing
Re-running tests after a change to check that what worked before still works.

See also: [Automated Testing](a.md#automated-testing).

## Regular expression
A pattern that describes a set of strings, used to search, match, validate and replace text. It is also called a regex.

See also: [Sed](s.md#sed), [Awk](a.md#awk).

## Relative Estimation
Estimating work by comparing items with each other, or grouping items of similar difficulty, rather than estimating each in absolute units.

See also: [Points](p.md#points), [T-Shirt Sizing](t.md#t-shirt-sizing).

## Release
Delivering a deployable version of a system to a customer, such as a test group or end users. The word also means the version delivered.

See also: [Release Management](#release-management), [Product Release](p.md#product-release).

## Release Management
Identifying, packaging and delivering the parts of a product to its customers, internal or external.

See also: [Release](#release), [Semantic Versioning](s.md#semantic-versioning).

## Release Test
A test that checks software is ready for release.

## Requirement
A statement of something a system must do, or a quality it must have.

See also: [Functional Requirement](f.md#functional-requirement), [Non-functional Requirement](n.md#non-functional-requirement).

## Requirements
The work of finding out, recording and managing what a software system should do.

See also: [Requirement](#requirement), [Software Requirements Specification](s.md#software-requirements-specification).

## Requirements Lead
The person responsible for defining, maintaining and tracing a product's requirements, and for the user documentation that follows from them.

## REST
**Representational State Transfer.** An architecture style for web services in which resources are identified by URLs and handled through a uniform set of stateless operations, usually the HTTP methods. `GET` reads, `POST` creates, `PUT` replaces and `DELETE` removes.

| Method | What it does | Example |
| --- | --- | --- |
| `GET` | Reads one item, or a list | `GET /users/1` |
| `POST` | Creates an item | `POST /users` |
| `PUT` | Replaces an item | `PUT /users/1` |
| `PATCH` | Changes part of an item | `PATCH /users/1` |
| `DELETE` | Removes an item | `DELETE /users/1` |
| `HEAD` | Reads the headers only | `HEAD /users/1` |
| `OPTIONS` | Lists the methods allowed | `OPTIONS /users` |

[[CAPTION:Table]] HTTP methods in a REST service. The data to save goes in the body, not in the address.

See also: [HTTP](h.md#http), [SOAP](s.md#soap), [API](a.md#api).

## Review
A defined process in which people other than an artefact's author examine it to find issues. Reviews range from informal desk checks to formal inspections.

See also: [Inspection](i.md#inspection), [Desk Check](d.md#desk-check), [Walkthrough](w.md#walkthrough).

## Reviewer
A person who takes part in a review.

See also: [Review](#review).

## Revision
One recorded version of an artefact, usually as numbered by a version control system.

See also: [Version Control](v.md#version-control).

## Revision Control
See [Version Control](v.md#version-control).

## Rework
Unplanned work needed to bring an artefact into line with the project's needs, such as fixing defects.

See also: [Update](u.md#update).

## RFC
**Request for Comments.** The IETF's numbered document series, which includes the internet's standards and many informational and experimental documents.

See also: [IETF](i.md#ietf).

## RIP
**Routing Information Protocol.** One of the oldest distance-vector routing protocols. It uses hop count as its metric, with a limit of 15 hops, so it suits only small networks.

See also: [OSPF](o.md#ospf), [IGRP](i.md#igrp), [IGP](i.md#igp).

## Risk
A possible future event that would harm a project's features, budget, schedule or quality if it happened.

See also: [Risk Management](#risk-management), [Risk List](#risk-list).

## Risk Analysis
Assessing each risk for its likelihood and impact.

See also: [Risk Management](#risk-management).

## Risk Identification
Finding and recording a project's current risks.

See also: [Risk Management](#risk-management).

## Risk List
A list of a project's current and past risks, with their analysis and mitigation plans.

See also: [Risk Management](#risk-management), [Extrinsic Risk Management](e.md#extrinsic-risk-management).

## Risk Management
Identifying, analysing and controlling a project's risks, either explicitly or as part of how the project is run.

See also: [Risk](#risk), [Extrinsic Risk Management](e.md#extrinsic-risk-management), [Intrinsic Risk Management](i.md#intrinsic-risk-management), [Risk Mitigation](#risk-mitigation).

## Risk Mitigation
Planning and taking action to reduce a risk's likelihood or impact.

See also: [Risk Management](#risk-management).

## Risk Reward Matrix
A two-by-two grid for comparing options, with risk on one axis and reward on the other. High-reward, low-risk options are the best candidates; high-risk, low-reward ones are to be avoided. The size of each marker can show the resources each option needs.

![A risk-reward matrix](images/15008883.png)

[[CAPTION:Figure]] A risk-reward matrix.

![Four choices placed on a risk-reward matrix](images/15008889.png)

[[CAPTION:Figure]] Four choices placed on a risk-reward matrix.

![The same matrix, with circles sized by the resources needed](images/15008895.png)

[[CAPTION:Figure]] The same matrix, with circles sized by the resources needed.

## RNC
**Radio Network Controller.** The UMTS node that controls a group of Node Bs. It manages radio resources and handovers, and ciphers user data. It connects to the circuit-switched core through the Iu-CS interface and to the packet core through Iu-PS.

![RNCs control the base stations of a 3G network](images/15008901.png)

[[CAPTION:Figure]] RNCs control the base stations of a 3G network.

See also: [Node B](n.md#node-b), [UTRAN](u.md#utran), [RANAP](#ranap), [BSC](b.md#bsc).

## RNSAP
**Radio Network Subsystem Application Part.** The UMTS signalling protocol between RNCs, on the Iur interface, used for soft handover and moving a connection from one RNC to another.

See also: [RNC](#rnc), [UTRAN](u.md#utran).

## Role-feature-reason
The usual template for writing user stories: "As a *role*, I want *feature*, so that *reason*."

See also: [User Stories](u.md#user-stories).

## Rolling Wave Planning
Planning the near future in detail and later work only roughly, then adding detail as each period comes closer.

See also: [Project Headlights](p.md#project-headlights), [Progressive Elaboration](p.md#progressive-elaboration).

## Root of Trust
**RoT.** The hardware, firmware and keys that a device trusts without checking, because everything else is checked against them. It anchors secure boot, device identity and key storage, and is usually built into the chip or a secure element.

See also: [RoT](#rot), [Secure Element](s.md#secure-element), [TrustZone](t.md#trustzone).

## RoT
See [Root of Trust](#root-of-trust).

## Round Robin
A scheduling method that gives each task or queue a turn in a fixed circular order, with equal time slices and no priorities. It is simple and no task is starved.

![Each process takes a turn, in order](images/15008907.png)

[[CAPTION:Figure]] Each process takes a turn, in order.

See also: [Scheduler](s.md#scheduler), [Preemption](p.md#preemption).

## Router
A device that forwards packets between networks, choosing the next hop for each from its routing table, which it builds from configuration and routing protocols.

See also: [Switch](s.md#switch), [Control Plane](c.md#control-plane), [BGP](b.md#bgp), [OSPF](o.md#ospf).

## RPC
**Remote Procedure Call.** Calling a procedure that runs in another process or on another machine as if it were a local call, with the messaging hidden by the framework.

See also: [JSON-RPC](j.md#json-rpc), [XML-RPC](x.md#xml-rpc), [SOAP](s.md#soap).

## RRC
**Radio Resource Control.** The 3GPP control protocol between a device and the radio network in UMTS, LTE and 5G. It sets up and releases connections and radio bearers, broadcasts system information and manages mobility. A state machine, with idle and connected states, governs the device.

![The radio network controller between the cells and the core](images/15008913.png)

[[CAPTION:Figure]] The radio network controller between the cells and the core.

![The RRC states of a 3G phone, and what moves it between them](images/15008919.png)

[[CAPTION:Figure]] The RRC states of a 3G phone, and what moves it between them.

See also: [PDCP](p.md#pdcp), [E-UTRAN](e.md#e-utran).

## RSTP
**Rapid Spanning Tree Protocol.** IEEE 802.1w, a faster version of the spanning tree protocol that recovers from a topology change in seconds rather than tens of seconds. It is now part of 802.1D.

See also: [STP](s.md#stp).

## RSVP
**Resource Reservation Protocol.** A protocol (RFC 2205) with which receivers reserve network resources for a flow along its path. Its extension, RSVP-TE, sets up traffic-engineered MPLS paths.

See also: [QoS](q.md#qos), [LSP](l.md#lsp).

## RTCP
**RTP Control Protocol.** The companion to RTP, defined in RFC 3550. It reports statistics on an RTP session, such as packet loss, jitter and round-trip time, and helps synchronise streams.

See also: [RTP](#rtp).

## RTOS
**Real-Time Operating System.** An operating system that guarantees tasks respond within defined time limits, usually by priority-based preemptive scheduling. FreeRTOS, Zephyr and VxWorks are examples.

See also: [Scheduler](s.md#scheduler), [Preemption](p.md#preemption), [MCU](m.md#mcu).

## RTP
**Real-time Transport Protocol.** The protocol (RFC 3550) that carries audio and video over IP, usually on UDP, with sequence numbers and timestamps so receivers can play media out smoothly. SIP or another protocol sets up the session.

See also: [RTCP](#rtcp), [SIP](s.md#sip), [VoIP](v.md#voip).

## RTSP
**Real Time Streaming Protocol.** A protocol for controlling streaming media servers with commands such as play, pause and record. The media itself usually travels over RTP.

See also: [RTP](#rtp).

## Ruby
A dynamic, object-oriented scripting language created by Yukihiro Matsumoto in the mid-1990s, designed to make programmers productive and happy.

See also: [Ruby on Rails](#ruby-on-rails).

## Ruby on Rails
A web application framework written in Ruby, built on the model-view-controller pattern and known for "convention over configuration".

See also: [Ruby](#ruby).

## Rule of Simplicity
Kent Beck's rules, in priority order, for judging whether code is simple enough: it passes the tests, reveals its intent, has no duplication and has the fewest elements.

See also: [Simple Design](s.md#simple-design), [KISS Principle](k.md#kiss-principle).

## RUP
**Rational Unified Process.** An iterative software development process framework from Rational Software (later IBM), with four phases: inception, elaboration, construction and transition.

See also: [UML](u.md#uml), [Iterative Development](i.md#iterative-development).
