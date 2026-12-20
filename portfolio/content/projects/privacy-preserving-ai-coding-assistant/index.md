+++
title = "Privacy-Preserving AI Coding Assistant"
description = "A Python prototype that pseudonymises code before sending context to cloud models."
stack = "Winter research · Python"
order = 7
category = "Research"

[diagrams."coding-assistant-local-boundary.webp"]
title = "The local and cloud boundary"
steps = [
  { title = "Prepare context locally", description = "Substitute identifiers and literals. Keep the original files and the substitution map on the machine." },
  { title = "Approve the cloud request", description = "The gateway checks credentials, requires human approval and records activity in an audit log." },
  { title = "Send pseudonymised context", description = "The cloud model receives the prepared context after the gateway permits the request." },
  { title = "Review any file change", description = "Use the local mapping when interpreting the response. A file change requires its own approval." },
]
+++

This Python prototype tested a coding workflow that sends pseudonymised context to a cloud model while keeping original source files and substitution mappings local. Naphade built it as a 2026 Winter Research Scholar at the University of Newcastle.

## What stays on the machine

The prototype substituted identifiers and literals before preparing a request. It used the local mappings to interpret the response in the original project context.

![Diagram tracing local substitutions, approval of a cloud request, what crosses the boundary and separate approval of a file change.](/assets/portfolio/coding-assistant-local-boundary.webp "Prototype data flow. The original source and substitution map stay on the developer’s machine.")

## Approval before requests or edits

The gateway checked credentials and recorded activity in an audit log. Cloud requests and file changes required separate human approvals. A failed check blocked the relevant action.

## Offline checks and fixture comparisons

The prototype’s automated tests can exercise the round trip from context preparation to a proposed change offline. The harness runs the same coding fixtures with a local model, the pseudonymised workflow and a direct-cloud baseline. It records whether the proposed fix passes the fixture checks and keeps blocked requests separate from baseline errors.

The evaluation covered controlled fixtures and approval paths. Production effectiveness and general privacy guarantees remain unverified.

[Education and scholarships](/resume.html)
