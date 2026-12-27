---
title: C coding standard
---

# C coding standard

These are rules for writing C that other people can read, change and trust. They suit firmware best, and most of them work for any C project. They assume C99 or later.

Some rules prevent bugs. Others only make everything look the same. Both matter, but in a review, spend your time on the first kind and let a tool handle the second.

## The rules that prevent bugs

If you only adopt one part of this page, take this one.

1. **Use braces every time,** even for one line. Somebody will add a second line one day.
2. **Give every variable a value** when you declare it, or right before you use it.
3. **Use types with a known size,** such as `uint16_t`, wherever the size matters.
4. **Don't mix signed and unsigned numbers** in a comparison or a sum.
5. **Check what comes back** from every function that can fail.
6. **Check pointers and sizes** that come from outside your module.
7. **Don't ask for memory while running** in firmware. Decide on it when you build.
8. **Make everything `static`** unless another file needs it, and everything `const` unless it has to change.
9. **Turn on the compiler's warnings,** and treat them as errors.
10. **Run a static analysis tool** on every change. For [MISRA C](misra-c.md), choose one that supports it.

## Let a tool do the layout

People shouldn't spend time on spaces. [clang-format](https://clang.llvm.org/docs/ClangFormat.html) can do it when you save. Put this in a file called `.clang-format` at the top of the project:

```yaml
BasedOnStyle: LLVM
IndentWidth: 4
ColumnLimit: 80
BreakBeforeBraces: Allman
AllowShortFunctionsOnASingleLine: None
AllowShortIfStatementsOnASingleLine: Never
InsertBraces: true
SpaceAfterCStyleCast: true
```

That gives you four spaces and no tabs, 80 characters to a line, and every brace on a line of its own:

```c
if (temperature > limit)
{
    ALARM_Raise(ALARM_TOO_HOT);
}
else
{
    ALARM_Clear(ALARM_TOO_HOT);
}
```

If your project already has another layout, keep it. It matters much more that there's one than which one it is. Don't change the layout and the behaviour in the same commit, because nobody can review that.

## Files

- Use small letters, and start with the name of the module: `sensor_filter.c` and `sensor_filter.h`.
- One module is one header and one source file with the same name.
- The header shows only what others need. Everything else stays in the source file.
- Each header includes what it needs, so that it compiles by itself.
- Protect each header from being included twice.

```c
/**
 * @file sensor.h
 * @brief Reads the temperature sensor.
 */
#ifndef SENSOR_H
#define SENSOR_H

#include <stdbool.h>
#include <stdint.h>

/**
 * @brief Take one reading.
 * @param[out] centiCelsius The temperature, in hundredths of a degree.
 * @return true if the reading is good. If not, centiCelsius isn't changed.
 */
bool SENSOR_Read(int16_t *centiCelsius);

#endif /* SENSOR_H */
```

In a source file, use the same order every time, so that people know where to look: a description, includes, constants, types, private variables, private function declarations, public functions, private functions.

Don't write dates, authors or version numbers at the top. Git knows them, and it's never out of date. Add a copyright line if your organisation needs one.

## Names

| Thing | Style | Example |
| --- | --- | --- |
| Public function | Module, underscore, then words with capitals | `SENSOR_Read` |
| Private function | Words with capitals, but not the first | `applyFilter` |
| Variable | Words with capitals, but not the first | `sampleCount` |
| Type | Words with capitals, then `_t` | `SensorConfig_t` |
| Constant, macro | Capitals and underscores | `MAX_SAMPLES` |

[[CAPTION:Table]] Names. If your project has its own style, use that.

- Say what it's for. `retryCount` is better than `cnt` or `n`. In a short loop, `i` is fine.
- **Put the unit in the name:** `timeoutMs`, `batteryMv`. Wrong units cause real accidents, and this prevents most of them.
- Name a `bool` so that it reads like a fact: `isConnected`, `hasFault`.

## Variables

Declare one on each line, close to where you use it, and give it a value:

```c
uint8_t retryCount = 0U;
bool isConnected = false;

for (size_t i = 0U; i < sampleCount; i++)
{
    total += samples[i];
}
```

Don't give a variable the same name as one outside its block. The compiler can warn you with `-Wshadow`.

Avoid global variables. If another file needs a value, offer a function that returns it. Then only one file can change it.

**Name your numbers.** `if (level > 87)` tells nobody anything. For a whole number, use an `enum` or a `#define`. For other values, a `static const` has the advantage that the compiler checks its type.

## const, volatile and static

- **`static`** keeps a function or a variable private to its file. Make it the default.
- **`const`** says that something doesn't change. Use it for every pointer to something that you only read: `const char *name`.
- **`volatile`** says that something may change by itself, so the compiler must really read it each time. Use it for hardware registers, and for a variable that an interrupt changes.

> [!WARNING]
> `volatile` doesn't make it safe to share data between tasks. One task can still read a value when another has only written half of it. Use a queue, a lock, or the atomic types in C11.

## Functions

Keep them short, with one job. If you need a comment to mark the parts of a function, those parts are probably functions.

**Say whether it worked.** Return an error code or a `bool`, and give the result through a pointer. Use one set of error codes for the whole project. Write `(void)` when a function takes nothing:

```c
ErrorCode_t STORAGE_Save(const Record_t *record);
void LED_AllOff(void);
```

**Refuse bad input first,** and then do the work:

```c
ErrorCode_t STORAGE_Save(const Record_t *record)
{
    ErrorCode_t result = ERR_OK;

    if (record == NULL)
    {
        result = ERR_BAD_ARGUMENT;
    }
    else
    {
        result = writeToFlash(record, sizeof(*record));
    }

    return result;
}
```

This has one `return`, at the end. MISRA advises that, because with several, it's easy to leave without giving back a lock. In other code, returning early for bad input is often easier to read. Choose one way for each project.

## Decisions and loops

- **Use brackets** when you mix operators: `if ((a == b) && (c == d))`. Few people remember the exact order.
- **Do one thing on each line.** Don't put an assignment inside a condition or another assignment.
- **Return the answer directly.** Write `return isReady;`, and not `if (isReady) { return true; } else { return false; }`.
- **Use `?:` only for something short.**
- **Give every loop a limit** if it waits for something. Hardware does stop answering.

Every `switch` needs a `default`, even if "that can't happen". If one case goes on into the next on purpose, say so:

```c
switch (state)
{
    case STATE_STARTING:
        prepareSensor();
        /* fall through */
    case STATE_READY:
        takeReading();
        break;

    default:
        reportFault(FAULT_BAD_STATE);
        break;
}
```

## Use with care

| | Why | When it's fine |
| --- | --- | --- |
| `goto` | It's hard to follow | Jumping forward to one place that cleans up, if your rules allow it |
| `union` | It's easy to read the wrong member | Working with hardware or message formats, in one small file |
| Macros that act like functions | They can use an argument twice, and have no types | When a `static inline` function can't do it |
| Recursion | You can't tell how much memory it needs | Not in firmware |
| Casts | They hide warnings | When you've checked that the value fits |

[[CAPTION:Table]] Things that are legal, and often a bad idea. Write down your reason.

## Comments

Code says what happens. A comment should say **why**, or warn about something that the reader can't see.

```c
/* The sensor needs 10 ms after power-on. See section 3.2 of its datasheet. */
TIMER_WaitMs(10U);
```

If you're explaining what the code does, try making the code clearer first. Delete code that you've turned off, because Git still has it.

Describe every public function in the header, in the [Doxygen](https://www.doxygen.nl/) style shown above. Say what it does, what goes in and out, what can go wrong, and whether it may be called from an interrupt.

A `TODO` without a ticket is a wish. Add the number, so that somebody can find it:

```c
/** @todo TASK-123: support the second sensor. */
```

## Which version of C?

Use the newest one that all your tools support, including the static analysis. C99 is enough for this page. C11 adds atomic types and checks while building (`_Static_assert`). C17 only corrects mistakes in it. The latest is C23, and many embedded compilers don't have all of it yet.

Write the version in the build file (`-std=c11`), so that everybody uses the same one.

## In a review

1. What happens if this pointer is `NULL`, or this length is zero or enormous?
2. Can this number get too big for its type?
3. What happens if this never answers?
4. Can an interrupt or another task change this at the same time?
5. Is there a cast, and has somebody checked that it's safe?
6. Would you understand this in a year?

## Related pages

- [MISRA C](misra-c.md)
- [Finding and fixing defects](../guides/defect-management-and-debugging.md)
