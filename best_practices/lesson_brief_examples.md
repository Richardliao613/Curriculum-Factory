# Lesson Brief Examples

This document shows good and bad Lesson Brief examples.

## Good Example

```text
Course: P4
Lesson: L07 - Related Rates
Duration: 90
Requirements:
- Leave homework blank
```

Why it is good:

- uses only the public API
- supplies all required fields
- gives a precise lesson anchor
- keeps requirements concise

## Good Example

```text
Course: P4
Lesson: Related Rates
Duration: 60
```

Why it is good:

- minimal but sufficient if repository knowledge is strong
- does not add unnecessary formatting instructions

## Bad Example

```text
Course: P4
Topic: Related Rates
Time: 90 minutes
Style: Minimalist
```

Why it is bad:

- uses fields outside the public API
- replaces `Lesson` and `Duration` with unsupported names
- forces the Skill to guess intent

## Bad Example

```text
P4, L07, 90 minutes, make it good
```

Why it is bad:

- not structured as a Lesson Brief
- mixes supported and unsupported phrasing
- leaves too much unstated
