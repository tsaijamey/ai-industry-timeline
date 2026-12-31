# Felix Rieseberg Explains Claude Cowork Shift from Local VMs to Cloud Per-Session Sandboxes

- **Event ID**: `2026-10-Q02`
- **Date**: `2026-10-05`
- **Category**: `Notable Voices & Quotes (Q)`
- **Entity**: Felix Rieseberg (Engineering Lead, Claude Cowork, Anthropic)
- **Region / Scope**: United States
- **Verification Level**: Secondary verbatim excerpt archived via Simon Willison (October 2026)

## Core Facts & Metrics

Anthropic engineering lead Felix Rieseberg detailed why Claude Cowork transitioned from executing tool calls inside a locally shipped VM to running both model inference and isolated per-session VM sandboxes in the cloud, delegating device-file access calls back to the desktop app.

## Verbatim Quotes

> The "old" version of Cowork runs model inference in the cloud, executing tool calls in an Anthropic-provided VM we shipped to your computer. We added the VM for capability, safety, and security reasons - mapping in just the data you explicitly added to your session. People loved what they were able to do with Claude but didn't love the disk, battery, and performance cost of running the VM locally. Also, people didn't love that closing your laptop means the work stops. The "new" version of Cowork runs model inference and the VM in the cloud. Each session gets its own sandbox, not sharing state with other sessions. When the VM needs something on the users' device (like a file), the desktop app is responsible for that file access tool call. [...] We think this solves a lot of problems we've heard about (like using Cowork from a phone, keeping work running, or getting all the same power without losing battery to the VM)
>
> — Felix Rieseberg, post on X, 2026-10-05 (verbatim excerpt via Simon Willison)

## Primary Public Sources

- [X (@felixrieseberg, 2026-10-05): Claude Cowork architecture shift](https://twitter.com/felixrieseberg/status/2107206431376334975)
