---
title: API design and error handling
---

# API design and error handling

An API is a promise. Once other people's programs depend on it, you can't change it without breaking them. So a little care at the start is worth a lot.

This page is about web APIs that use HTTP and JSON. The aim is that somebody who has used one of your APIs can guess how the next one works.

## The short version

- Addresses name things. Methods say what to do with them.
- Use the ordinary status codes, and never report a failure as `200`.
- All errors have the same shape.
- Every list has pages, and every call has a time limit.
- Add things freely. Never remove or change them without a new version.

## Addresses

| Rule | Do | Don't |
| --- | --- | --- |
| Name things, not actions | `/devices/42` | `/getDevice?id=42` |
| Use plurals | `/devices` | `/device` |
| Small letters and hyphens | `/sensor-readings` | `/sensorReadings` |
| Put things inside what they belong to | `/devices/42/readings` | `/readings-for-device/42` |
| Filter and sort after the question mark | `/devices?status=active` | `/devices/active` |

[[CAPTION:Table]] Naming addresses.

Don't go deeper than two levels. `/sites/3/devices/42/readings/7` is hard to use, and if the device moves to another site, the address is wrong.

Never put a password, a token or personal details in an address. Addresses end up in logs.

## Methods

| Method | Use it to | Safe to repeat? | If it works |
| --- | --- | --- | --- |
| `GET` | Read | Yes. It must never change anything | `200` |
| `POST` | Create something, or start some work | **No** | `201` or `202` |
| `PUT` | Replace the whole thing | Yes | `200` or `204` |
| `PATCH` | Change part of it | Not always | `200` or `204` |
| `DELETE` | Remove it | Yes | `204` |

[[CAPTION:Table]] What each method means.

"Safe to repeat" matters more than it seems. If the connection drops, the caller doesn't know whether the request arrived. With `PUT` they can send it again. With `POST` they might order two of something.

If a `POST` mustn't happen twice, let the caller send a unique key with it. If you see the same key again, give the same answer, and don't do the work again.

## Status codes

The first digit is the most important: 2 is success, 4 means that the caller did something wrong, and 5 means that you did.

| Code | Meaning | Use it when |
| --- | --- | --- |
| `200` | OK | It worked, and here's the answer |
| `201` | Created | You made something. Say where it is in the `Location` header |
| `202` | Accepted | You'll do it later. Say where to look for the result |
| `204` | No Content | It worked, and there's nothing to say |
| `206` | Partial Content | Here's the part of the file that you asked for |
| `304` | Not Modified | What you already have is still right |
| `308` | Permanent Redirect | It has moved for good |
| `400` | Bad Request | The request can't be understood |
| `401` | Unauthorized | You don't know who's asking |
| `403` | Forbidden | You know who's asking, and they may not |
| `404` | Not Found | It isn't here |
| `409` | Conflict | It clashes with how things are now. For example, somebody else changed it first |
| `413` | Content Too Large | The request is too big |
| `422` | Unprocessable Content | It's readable, but a value is wrong |
| `429` | Too Many Requests | They should slow down. Say for how long in `Retry-After` |
| `500` | Internal Server Error | Something broke, and it's your fault |
| `502`, `504` | Bad Gateway, Gateway Timeout | A service behind you gave a bad answer, or none |
| `503` | Service Unavailable | You're too busy or being repaired. Say when to try again |

[[CAPTION:Table]] The codes that most APIs need.

- **Never send `200` with an error inside.** Every tool that watches your service will think that all is well.
- **Sometimes `404` is better than `403`.** If a stranger mustn't know that something exists, say that you can't find it.

## Errors

Use one shape for every error. There's a standard for it, [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457), so you don't have to invent one. Send it as `application/problem+json`:

```json
{
  "type": "https://api.example.com/problems/invalid-settings",
  "title": "Some settings aren't valid",
  "status": 422,
  "detail": "The device wasn't changed. Correct these settings and send them again.",
  "instance": "/problems/9843-f8a1",
  "errors": [
    {
      "pointer": "#/sampleInterval",
      "detail": "It must be between 10 and 3600 seconds."
    }
  ]
}
```

| Field | What it's for |
| --- | --- |
| `type` | An address that names the kind of problem. Programs look at this. Ideally there's a page there that explains it |
| `title` | The kind of problem, in a few words. Always the same for the same `type` |
| `status` | The status code again |
| `detail` | What happened this time, and what to do about it |
| `instance` | This one occurrence. Use it to find the entry in your logs |

[[CAPTION:Table]] The standard fields. You can add your own, such as `errors` above.

Report all the wrong values at once, not one at a time. And don't show how your system works inside: no database messages, file names or stack traces. Write those in your log, with the same number.

## Lists

A list that's short today will be long one day, so give it pages from the start.

- **Pages by number** (`?page=3`) are simple. But if something is added while somebody is reading, they'll see an item twice or miss one.
- **Pages by position** (`?after=abc123&limit=50`) don't have that problem, and they're faster on big lists. This is usually the better choice.

Set a greatest page size, and tell callers how to get the next page.

## Changing it

You can safely add a new address, a new optional setting or a new field in an answer. Tell callers to ignore fields that they don't know.

These changes break people: removing or renaming something, changing its type or its unit, and making something required.

If you have to break something, make a new version. A number in the address (`/v2/devices`) is the easiest to see and to test. Run both for a while, tell people when the old one stops, and check who still uses it before you turn it off.

## When the network fails

It will. Callers need a plan.

```mermaid
flowchart LR
    A["Send the<br/>request"] --> B{"What<br/>came back?"}
    B -->|"2xx"| C["Done"]
    B -->|"Most 4xx"| D["Stop. It won't work<br/>next time either"]
    B -->|"429, 5xx<br/>or nothing"| E{"Safe to repeat,<br/>and tries left?"}
    E -->|Yes| F["Wait, longer<br/>each time"]
    F --> A
    E -->|No| G["Report it"]
```

[[CAPTION:Figure]] When to try again, and when not to.

**Always set a time limit.** Without one, a slow service can hold up everything that depends on it.

**Wait longer after each failure, and add some chance.** If a thousand devices all try again after exactly ten seconds, they'll knock the service over again.

```python
import random
import time


def call_with_retries(operation, attempts=5, first_wait=0.5, longest_wait=10.0):
    """Only use this for something that's safe to repeat."""
    for attempt in range(attempts):
        try:
            return operation()
        except (ConnectionError, TimeoutError):
            if attempt == attempts - 1:
                raise
            limit = min(longest_wait, first_wait * 2**attempt)
            time.sleep(random.uniform(0, limit))
```

**Stop asking when it's clearly down.** After many failures in a row, don't call for a while. Then let one request through, and if that works, carry on as normal. This is called a circuit breaker. It gives the other service a chance to recover, and your users get a quick answer.

**Put aside what you can't process.** With message queues, one bad message can block all the others. After a few tries, move it to a separate queue, called a dead-letter queue, together with the reason. Make sure that somebody looks there.

## Before you publish it

1. Is it described in [OpenAPI](https://www.openapis.org/), and is the description checked against the real thing?
2. Has somebody outside the team tried it, with only the documentation?
3. Does every address check who's asking, and whether they may see this particular thing?
4. Do all errors have the same shape?
5. What happens if a request is sent twice?
6. Does every list have pages?

## Related pages

- [Software design specifications](../guides/software-design-specification.md)
- [Designing LwM2M objects and resources](lwm2m-objects.md)
- [Architecture review boards](../guides/architecture-review-board.md)
- [Architecture review checklist](../templates/architecture-review-checklist.md)
- [Software architecture principles](software-architecture-principles.md)
- [Finding and fixing defects](../guides/defect-management-and-debugging.md)
