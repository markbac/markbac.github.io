---
title: Software architecture principles
---

# Software architecture principles

These are 23 well-known ideas about arranging software. Nearly all of them have the same aim: when something changes, you should have to change as little as possible, and nothing should surprise you.

They aren't laws. Each has a point where it starts to do harm, so each one here says when to be careful. Use them to explain a choice, not to win an argument.

| Group | Principles | The question they answer |
| --- | --- | --- |
| [Keeping parts separate](#keeping-parts-separate) | 1 to 6 | Can I change one part and leave the others alone? |
| [Shaping one part](#shaping-one-part-solid) | 7 to 10 | Does this part have a clear job? |
| [Grouping parts](#grouping-parts-into-packages) | 11 to 16 | What belongs together in one package? |
| [Everyday habits](#everyday-habits) | 17 to 23 | Is it simple, and does it fail well? |

[[CAPTION:Table]] The 23 principles in four groups.

If you only remember three, choose separation of concerns, keep it simple and fail fast.

## Keeping parts separate

### 1. Separation of concerns

Keep different jobs in different places. The rules of the business shouldn't know how data is stored, or what the screen looks like. Then you can change the database without touching the rules.

**Careful:** every separation adds a border that people have to cross. Three clear parts are better than twelve tiny ones.

### 2. Encapsulation

Hide how a part works, and offer a few things that others can ask it to do. If nobody can see inside, you're free to change the inside.

In C, the header can say that a type exists without showing what's in it:

```c
/* sensor.h: other files can hold a sensor, but can't look inside. */
typedef struct Sensor Sensor_t;

bool SENSOR_Read(Sensor_t *sensor, float *celsius);
```

### 3. Dependency inversion

The important part shouldn't depend on the detail. Both should depend on an agreement between them.

```mermaid
flowchart LR
    A["Reporting<br/>(important)"] --> B["What a sensor<br/>can do<br/>(the agreement)"]
    C["Sensor from<br/>maker A"] --> B
    D["Sensor from<br/>maker B"] --> B
```

[[CAPTION:Figure]] The reporting code doesn't know which sensor is there. You can swap it.

In C, the agreement can be a set of function pointers:

```c
typedef struct
{
    bool (*read)(void *context, float *celsius);
} SensorApi_t;
```

**Careful:** do this where things really change, such as hardware, databases and other people's services. If there will only ever be one, the extra step only makes it harder to follow.

### 4. Dependency injection

Give a part what it needs. Don't let it go and find it. Then in a test you can give it something else.

```python
class DeviceMonitor:
    def __init__(self, publisher):
        self._publisher = publisher  # given from outside

    def report(self, device_id: str, battery_mv: int) -> None:
        self._publisher.publish(f"devices/{device_id}/battery", str(battery_mv))
```

A test can pass in a pretend publisher that remembers what was sent. No network is needed.

### 5. Inversion of control

Let a framework run the show, and call your code when something happens. Web frameworks, operating systems and screens all work like this. You write what to do. They decide when.

**Careful:** it's harder to see what happens in which order. Keep your own rules out of the framework's code, so that you could move them.

### 6. Law of Demeter

Only talk to your neighbours. `order.customer.address.country` needs to know how three other things are built. If any of them changes, this breaks. Ask for what you want: `order.destination_country()`.

**Careful:** this is about objects that do things. Reading values out of plain data is fine.

## Shaping one part (SOLID)

Four of the five SOLID principles are here. The fifth is dependency inversion, above.

### 7. Single responsibility

A part should have one reason to change. If one file changes when the message format changes, when the flash chip changes and when the network changes, it's three parts in one file.

**Careful:** one responsibility doesn't mean one function. Split by reason to change, not by size.

### 8. Open for extension, closed for change

If you often add things of the same kind, such as message formats or sensors, make it possible to add one without editing code that already works.

**Careful:** wait until you've seen two or three. If you guess earlier, you'll usually prepare for the wrong change.

### 9. Liskov substitution

If something claims to be a kind of sensor, it must behave like a sensor. When other sensors answer at once and yours waits ten seconds for the network, it fits the type and still breaks the program.

Ask: would code that knows nothing about this version still work?

### 10. Interface segregation

Don't make people depend on things that they don't use. A part that only reads a temperature shouldn't have to know about calibration and switching off. Offer several small sets of functions, not one big one.

## Grouping parts into packages

A package is anything that you release or share as one thing: a library, a module or a service.

### 11. No circles

If A needs B, B needs C and C needs A, then they're really one package. You can't test, release or understand one alone.

```mermaid
flowchart LR
    subgraph Before
        A1["Sensors"] --> B1["Network"] --> C1["Diagnostics"] --> A1
    end
    subgraph After
        A2["Sensors"] --> B2["Network"] --> I["Status<br/>interface"]
        A2 --> I
        C2["Diagnostics"] --> I
    end
```

[[CAPTION:Figure]] Breaking a circle. They all depend on something small, and it depends on nothing.

This is easy to check automatically, so let the build do it. It's called the acyclic dependencies principle.

### 12. Depend on what changes less

If something changes every week, few things should depend on it. If many things depend on something, it ought to change rarely. So point your arrows from the restless parts to the calm ones. (Stable dependencies.)

### 13. Calm things should be general

A package that everybody depends on is hard to change. So it should mostly say **what** can be done, and leave the **how** to others. (Stable abstractions.)

### 14. What changes together stays together

If one change always touches four packages, the borders are in the wrong place. (Common closure.)

### 15. What isn't used together should be apart

If I want your file system, I shouldn't also get your Bluetooth code, its size and its security problems. (Common reuse.)

This pulls against the one before. Early in a project, favour ease of change. When others start to use your package, favour theirs.

### 16. If you share it, release it

Don't let people copy a folder. Give shared code a version number and release notes, so that everybody knows which one they have and what changed. (Reuse and release equivalence.)

## Everyday habits

### 17. Don't repeat yourself (DRY)

Each fact or rule should live in one place. If a price is worked out in three places, one day two of them will be wrong.

**Careful:** this is about knowledge, not about lines that look alike. Two rules that happen to look the same today may change for different reasons. Joining them is worse than repeating a few lines.

### 18. Keep it simple (KISS)

Choose the simplest thing that does the job. You'll understand it at three in the morning, and so will the next person.

### 19. You aren't gonna need it (YAGNI)

Don't build for a future that you're guessing at. Most guesses are wrong, and you'll look after the code all the same.

**Careful:** some things really are hard to add later. Security, the ability to update a device, and the shape of stored data deserve thought at the start.

### 20. Least astonishment

Things should do what their name says, and nothing else. If `calculate_total()` also sends an email, somebody will find out the hard way.

### 21. Separate asking from changing (CQS)

A function should either answer a question or change something. If asking never changes anything, you can ask as often as you like. That makes testing and debugging much easier.

Some systems go further, with separate models for reading and for writing. That's called CQRS. It helps when the two have very different loads, and it's a lot of extra work when they don't.

### 22. Fail fast

If something is wrong, stop and say so at once, close to where it happened. A program that carries on with bad data will fail later, somewhere else, and the cause will be much harder to find.

```c
if ((buffer == NULL) || (length < HEADER_SIZE))
{
    return ERR_BAD_MESSAGE;
}
```

**Careful:** fast doesn't mean dramatic. Refuse the bad message, not the whole service. A device that controls something dangerous must go to a safe state.

### 23. Defensive programming

Don't trust what comes from outside: people, networks, files and hardware.

- Check sizes and ranges before you use a value.
- Give every wait a time limit.
- Decide what happens when another service doesn't answer.
- On a device, only reset the watchdog when the important work was really done.

**Careful:** check at the border, and then trust the data inside. If every function checks everything again, nobody can see what the code does.

## In a review

You won't go through all 23. These questions cover most of it:

| Ask | Principles |
| --- | --- |
| What's likely to change, and how many parts would we have to touch? | 1, 7, 8, 14 |
| Can we test the important rules without the database, the network or the hardware? | 3, 4 |
| Are there any circles? | 11 |
| What does everybody depend on, and is it calm enough? | 12, 13 |
| Which part would confuse somebody new? | 18, 20 |
| What are we building that nobody has asked for? | 19 |
| What happens when each input is wrong, and each service is down? | 22, 23 |

[[CAPTION:Table]] Seven questions for a design review.

For devices, there are also [principles about the whole product](iot-device-architecture-principles.md): hardware, power, safety and updates.

## Related pages

- [Design review checklist](../templates/design-review-checklist.md)
- [Decision records](../guides/decision-records.md)
- [Software design specifications](../guides/software-design-specification.md)
- [Architecture review boards](../guides/architecture-review-board.md)
- [Architecture review checklist](../templates/architecture-review-checklist.md)
- [API design and error handling](api-design.md)
