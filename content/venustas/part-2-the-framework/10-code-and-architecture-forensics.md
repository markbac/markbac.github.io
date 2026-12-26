---
title: "Chapter 10: Code and Architecture Forensics"
---

# Chapter 10: Code and Architecture Forensics

A council with a thousand potholes and money for fifty does not start with the deepest. It starts with the ones on the busiest roads. A deep hole in a lane that nobody drives down can wait. Old systems are the same: what matters is the mess that people have to drive over every day.

Open any five-year-old repository of two hundred thousand lines and run a static complexity analyser. It will cheerfully flag four hundred functions with high cyclomatic complexity or long parameter lists.

Hand that list to management asking for six months to clean up all four hundred functions, and you will rightly be turned down (`Utilitas`, Chapter 16). Worse, static source snapshots miss the single most important variable in maintenance engineering: **whether anyone ever needs to touch the file.**

An ugly, battle-tested `900`-line legacy calibration routine that has not been modified once in four years and has zero field defects exerts **near-zero friction** on your organisation. Leave it alone behind a clean wrapper test. Meanwhile, a `600`-line `comms_manager.c` edited forty-seven times in the last six months by nine different engineers is bleeding velocity and spawning regressions every fortnight.

Adapted from Adam Tornhill's behavioural code analysis, **architecture forensics** mines the version-control history (`Git`) you already own to locate true maintenance bottlenecks empirically.

---

## 1. Change hotspots: where complexity collides with churn

Extract a twelve-month churn ranking from any Git repository in ten seconds without installing a single commercial tool:

```bash
git log --since="12 months ago" --format=format: --name-only \
  | grep -E '\.(c|h|py|rs|ts)$' \
  | sort | uniq -c | sort -rn | head -n 15
```

Pair that commit count against structural weight (lines of code, `#ifdef` count, defect-fix commits, and active authors) to separate **active hotspots** from **sleeping giants**. Below is the actual forensic triage pattern observed on SignalCore-V3:

| Source File | 12m Commits | LOC | `#ifdef` Flags | Escaped Defects | Temporal Partner (`>= 30%`) | Bus Factor | Forensic Verdict |
| :--- | :---: | :---: | :---: | :---: | :--- | :---: | :--- |
| `fw/motor_sampler.c` | `64` | `940` | `11` | `14` | `cloud/frame_ingest.py` (`79%`) | `1` | **#1 Active Hotspot** — carve seam & extract |
| `fw/heater_ctrl.c` | `51` | `680` | `14` | `9` | `fw/telemetry_pack.c` (`54%`) | `2` | **#2 Active Hotspot** — replace flags with policy data |
| `fw/telemetry_pack.c` | `47` | `720` | `4` | `8` | `cloud/frame_ingest.py` (`71%`) | `1` | **#3 Active Hotspot** — extract shared CBOR schema |
| `cloud/frame_ingest.py` | `44` | `810` | `0` | `11` | `fw/motor_sampler.c` (`79%`) | `2` | **#4 Active Hotspot** — remove version-string filter |
| `fw/crypto_boot.c` | `0` | `1,180` | `0` | `0` | None | `1` | **Sleeping Giant** — ugly 2019 code; leave untouched |
| `fw/crc32_table.c` | `0` | `210` | `0` | `0` | None | `3` | **Settled Utility** — zero action needed |

[[CAPTION:Table]] Twelve-month Git hotspot, temporal-coupling, and bus-factor triage distinguishing active rehabilitation targets from stable legacy code.

Plotting the same files shows where to start.

```plot type=scatter labels=yes title="Churn against size, SignalCore-V3" xtitle="Commits in 12 months" ytitle="Lines of code" width=520 height=300
motor_sampler.c (14) | 64 | 940 | | Active hotspot
heater_ctrl.c (9) | 51 | 680 | | Active hotspot
telemetry_pack.c (8) | 47 | 720 | | Active hotspot
frame_ingest.py (11) | 44 | 810 | | Active hotspot
crypto_boot.c (0) | 0 | 1180 | | Leave alone
crc32_table.c (0) | 0 | 210 | | Leave alone
```
[[CAPTION:Figure]] The table above as a map. The number after each name is its escaped defects. The biggest file is not a hotspot, because nobody has needed to change it.

Defects tend to cluster: **a small share of files usually accounts for most of the faults.** In one study of large industrial systems, the `20%` of files that a prediction model ranked as riskiest contained `83%` of the faults on average (Ostrand, Weyuker and Bell, 2004). The exact share depends on the system and on how defects are counted, so measure your own repository rather than assuming a ratio.

Why does a file become a chronic hotspot? Because it violates single-responsibility and deep-module hiding (`Chapter 6`): every new customer variant, every new telemetry field, and every power-state tweak forces engineers back into the exact same central file (`motor_sampler.c` or `telemetry_pack.c` in the table above), raising merge conflicts and cognitive risk on every release.

Focus refactoring budgets on the **top five verified hotspots** first. That is where each hour of cleanup is most likely to be repaid, and the next twelve months of history will show whether it was.

---

## 2. Temporal coupling: exposing hidden seams across modules and repos

Static dependency graphs only see explicit `#include` or `import` statements. They are completely blind to **implicit coupling** across serial buses, binary protocols, shared databases, or hardware pins.

**Temporal coupling** asks a sharper forensic question of Git history: *When File A changes in a commit or pull request (excluding mechanical repo-wide renames), how often does File B change within the same ticket or within forty-eight hours?*

- When `adc_driver.c` and `adc_driver.h` change together `80%` of the time, that is expected local cohesion inside one module.
- When `firmware/src/motor_sampler.c` and `cloud-ingest/parsers/frame_v3.py` and `factory-rig/cal_test.cs` change together on **eleven out of fourteen tickets**, you have uncovered a **severe architectural leak across three team boundaries**.

Temporal coupling makes Chapter 1's invisible `I2C`/cloud-version-filter tangle show up in hard numbers before an outage occurs. Whenever distant files exhibit >= `30%` co-change coupling across more than ten commits, extract the shared secret into a single versioned schema or deep module.

---

## 3. Knowledge concentration and social bus-factor maps

Your version-control history also records the **human system** maintaining the technical system.

For every critical subsystem (bootloader, safety watchdog, RF power state machine, cryptographic provisioning, cloud billing pipeline), inspect author distribution over the past eighteen months alongside active staff roster:

- **Healthy shared stewardship:** Two or three active team members contribute `30–50%` each, review one another's changes, and keep living docs current.
- **Knowledge monopoly (`Bus Factor = 1`):** One quiet principal (`92%` of commits) owns a `12,000`-line subsystem nobody else has edited in two years.
- **Abandoned orphan (`Bus Factor = 0`):** `85%` of historical lines were written by engineers who left the company last year (`knowledge loss`), leaving current staff applying nervous three-line band-aids around logic nobody fully understands.

Treat any critical-path module with `Bus Factor <= 1` or `> 70%` departed-author ownership as an explicit **architectural and capability risk**. Pair a second engineer onto the next change in that subsystem deliberately, write characterisation tests (`Chapter 11` and `Chapter 17`), and capture the hidden invariants in a concise living model (`Chapter 13`) while your domain expert is still in the building.
