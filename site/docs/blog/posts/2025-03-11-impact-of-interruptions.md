---
date: 2025-03-11T10:19:00
authors:
  - markbac
categories:
  - Engineering practice
slug: impact-of-interruptions
---

# The Impact of Interruptions on Developer Productivity: Evidence and Real-World Data

In the world of software development, **interruptions**—both planned (like meetings) and unplanned (like Slack messages, calls, or ad-hoc requests)—are productivity killers. Anyone who's spent time coding knows the frustration of losing their train of thought due to an ill-timed question or a looming meeting. But beyond the anecdotal frustrations, **how much do interruptions actually cost in terms of productivity?**

<!-- more -->

Let’s dig into the evidence, the numbers, and the practical implications for how we work.

***

## The True Cost of Interruptions: Evidence and Data

### 1. Recovery Time: It Takes Longer Than You Think

You may have read that it takes **23 minutes and 15 seconds** to refocus after an interruption. The number comes from **Gloria Mark**, who studied people at work and gave it in a [2006 interview](https://news.gallup.com/businessjournal/23146/too-many-interruptions-work.aspx). But she was describing how long it took people to **go back to the interrupted task**, not how long they needed to concentrate again. Most of them did go back to it the same day.

Her later study, **Mark et al. (2008)**, found something more surprising. People who were interrupted finished their work **faster**, and just as well. They paid for it with **more stress, frustration and effort**.

For developers, this is particularly problematic because writing software isn’t just typing—it requires building and maintaining a **mental model** of the system. Once that model is broken by an interruption, it takes time to rebuild.

### 2. Frequency of Interruptions: The Death by a Thousand Cuts

Developers don't work alone. **Perry, Staudenmayer, & Votta (1994)** followed developers at Bell Labs, and [a later study](https://faculty.washington.edu/ajko/papers/Ko2007InformationNeeds.pdf) sums up their result: over **half of their time** went on dealing with colleagues. Much of that is useful. It still breaks up the day, and it comes from several places:

* Meetings (planned)
* Emails and Slack messages (semi-planned)
* Colleague questions and “quick syncs” (unplanned)
* Task-switching between different projects (context switching)

### 3. "Attention Residue": The Last Task Comes With You

Research by **Sophie Leroy (2009)** introduced the concept of **"attention residue"**. When you switch tasks, part of your mind stays on the **previous** one, above all if you didn't finish it. You do worse at the new task as a result.

A meeting that's coming up can get in the way as well. That's a common experience, rather than a finding from her study. Developers often don’t start deep work in the hour before one because:

* They know they won’t have enough time to make meaningful progress.
* They unconsciously anticipate the disruption, making it harder to focus.

### 4. How Much Time is Lost?

I can't give you one honest number. It depends on the work, the person and the interruption.

You can find out for your own team. For two weeks, ask each person to note how many times a day they were pulled away, and how long their longest quiet stretch was. That will tell you more than somebody else's average.

***

## How to Minimise Interruptions and Regain Productivity

### 1. Rethink Meetings: The Biggest Planned Interruption

* **Batch meetings together** (e.g., only in the mornings or afternoons) to allow large uninterrupted coding blocks.
* **Use async communication** whenever possible (PR comments, Slack threads instead of calls).
* **Set "no-meeting days"** to protect deep work time.

### 2. Control Unplanned Interruptions

* Use **Slack "Do Not Disturb"** during deep work sessions.
* Block out deep work time on calendars to signal focus periods.
* Set clear **guidelines for when a question should be an email vs. a real-time message**.

### 3. Manage Attention Residue

* Avoid scheduling meetings **right before deep work periods**.
* Use **pre-meeting buffers** (e.g., 15 minutes of low-cognitive work like documentation or email) to transition smoothly.
* Train teams to respect **flow time** by avoiding last-minute calendar invites or "quick questions" that break focus.

***

## Final Thoughts: Protecting Developer Productivity

Interruptions are **costly**, in stress as well as time, and even planned meetings can have a **hidden productivity tax**. The best teams understand this and take active steps to **create an environment where developers can do deep, meaningful work** without constant distractions.

The challenge isn’t just reducing interruptions—it’s **redesigning how we work** to allow more uninterrupted focus time. Whether it’s batching meetings, using async communication, or simply respecting deep work hours, the goal should be clear: **let developers focus, and the quality of work will improve.**

***

### References & Further Reading

<!-- vale PyDoc.Spelling = NO -->

* Mark, G., Gudith, D., & Klocke, U. (2008). *The Cost of Interrupted Work: More Speed and Stress.* ACM CHI.
* Leroy, S. (2009). *Why is it so hard to do my work? The challenge of attention residue when switching between work tasks.* Organizational Behavior and Human Decision Processes.
* Perry, D.E., Staudenmayer, N.A., & Votta, L.G. (1994). *People, Organizations, and Process Improvement.* IEEE Software.

An earlier version of this post took figures from the reports below. I haven't been able to confirm those figures, so I've taken the claims out:

* GitHub (2021). *State of the Octoverse Report.*
* RescueTime (2019). *The State of Work Report.*
* Deloitte (2022). *The Impact of Meetings on Knowledge Workers.*

<!-- vale PyDoc.Spelling = YES -->

***

This is the kind of thing I try to embed in my teams—**more deep work, fewer interruptions, better results**. If you’re in an environment where context switching is killing productivity, it’s worth having the conversation: **How can we work smarter, not just busier?**
