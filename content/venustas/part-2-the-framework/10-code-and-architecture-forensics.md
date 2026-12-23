---
title: "Chapter 10: Code and Architecture Forensics"
---

# Chapter 10: Code and Architecture Forensics

Open any five-year-old repository of two hundred thousand lines and run a static complexity analyser. It will cheerfully flag four hundred functions with high cyclomatic complexity or long parameter lists.

Hand that list to management asking for six months to clean up all four hundred functions, and you will rightly be turned down (`Utilitas`, Chapter 16). Worse, static source snapshots miss the single most important variable in maintenance engineering: **whether anyone ever needs to touch the file.**

An ugly, battle-tested `900`-line legacy calibration routine that has not been modified once in four years and has zero field defects exerts **near-zero friction** on your organisation. Leave it alone behind a clean wrapper test. Meanwhile, a `600`-line `comms_manager.c` edited forty-seven times in the last six months by nine different engineers is bleeding velocity and spawning regressions every fortnight.

Adapted from Adam Tornhill's behavioural code analysis, **architecture forensics** mines the version-control history (`Git`) you already own to locate true maintenance bottlenecks empirically.

---

## 1. Change hotspots: where complexity collides with churn

Plot every file or module in your system across two simple measurements extracted in thirty seconds from `git log`:

- **Change frequency (`Churn`):** Number of commits modifying the file over the past six to twelve months.
- **Structural weight / complexity:** Lines of code, indentation depth, `#ifdef` count, or defect-fix commit share.

```mermaid
flowchart TD
    Q1["Low Churn + High Complexity<br>Stable Legacy ('Sleeping Giant')<br>-> Leave alone; wrap seam only if touched"]
    Q2["High Churn + High Complexity<br>ACTIVE HOTSPOT (2-5% of files)<br>-> Primary Refactoring Target!"]
    Q3["Low Churn + Low Complexity<br>Clean, Settled Utility<br>-> Zero action needed"]
    Q4["High Churn + Low Complexity<br>Active Config / Policy Table<br>-> Normal healthy evolution"]

    style Q2 fill:#FCEBEB,stroke:#A32D2D,color:#791F1F
    style Q1 fill:#FAEEDA,stroke:#854F0B,color:#633806
    style Q3 fill:#E1F5EE,stroke:#0F6E56,color:#085041
    style Q4 fill:#E6F1FB,stroke:#185FA5,color:#0C447C
```

Across almost every industrial, embedded, and cloud codebase ever studied, change hotspots follow a steep power law: **between `2%` and `6%` of files absorb `40%` to `70%` of all engineering churn and production bug fixes.**

Why does a file become a chronic hotspot? Because it violates single-responsibility and deep-module hiding (`Chapter 6`): every new customer variant, every new telemetry field, and every power-state tweak forces engineers back into the exact same central file (`telemetry_task.c` or `device_controller.py`), raising merge conflicts and cognitive risk on every release.

Focusing refactoring budgets strictly onto the **top five verified hotspots** delivers eighty percent of the velocity and quality gain for ten percent of the cost of an unfocused cleanup!

---

## 2. Temporal coupling: exposing hidden seams across modules and repos

Static dependency graphs only see explicit `#include` or `import` statements. They are completely blind to **implicit coupling** across serial buses, binary protocols, shared databases, or hardware pins.

**Temporal coupling** asks a sharper forensic question of Git history: *When File A changes in a commit or pull request (excluding mechanical repo-wide renames), how often does File B change within the same ticket or within forty-eight hours?*

- When `adc_driver.c` and `adc_driver.h` change together `80%` of the time, that is expected local cohesion inside one module.
- When `firmware/src/motor_sampler.c` and `cloud-ingest/parsers/frame_v3.py` and `factory-rig/cal_test.cs` change together on **eleven out of fourteen tickets**, you have uncovered a **severe architectural leak across three team boundaries**!

Temporal coupling makes Chapter 1's invisible `I2C`/cloud-version-filter tangle show up in hard numbers before an outage occurs. Whenever distant files exhibit >= `30%` co-change coupling across more than ten commits, extract the shared secret into a single versioned schema or deep module.

---

## 3. Knowledge concentration and social bus-factor maps

Your version-control history also records the **human system** maintaining the technical system.

For every critical subsystem (bootloader, safety watchdog, RF power state machine, cryptographic provisioning, cloud billing pipeline), inspect author distribution over the past eighteen months alongside active staff roster:

- **Healthy shared stewardship:** Two or three active team members contribute `30–50%` each, review one another's changes, and keep living docs current.
- **Knowledge monopoly (`Bus Factor = 1`):** One quiet principal (`92%` of commits) owns a `12,000`-line subsystem nobody else has edited in two years.
- **Abandoned orphan (`Bus Factor = 0`):** `85%` of historical lines were written by engineers who left the company last year (`knowledge loss`), leaving current staff applying nervous three-line band-aids around logic nobody fully understands.

Treat any critical-path module with `Bus Factor <= 1` or `> 70%` departed-author ownership as an explicit **architectural and capability risk**. Pair a second engineer onto the next change in that subsystem deliberately, write characterisation tests (`Chapter 11` and `Chapter 17`), and capture the hidden invariants in a concise living model (`Chapter 13`) while your domain expert is still in the building!

Forensics tells you *where* to improve structure; fast, multi-tier verification gives engineers the safety net to *make* those improvements fearlessly - Chapter 11.
