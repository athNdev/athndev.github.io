+++
title = "Privacy-Preserving AI Coding Assistant"
description = "A Python prototype that pseudonymises code before sending context to cloud models."
stack = "Winter research · Python"
order = 6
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

I built this Python prototype as a Winter Research Scholar at the University of Newcastle in 2026. The question was how a developer could ask a cloud model for coding help while keeping original source files and the substitution map on their machine.

## What stays on the machine

The prototype replaced identifiers and literals with pseudonyms before preparing a cloud request. The original files and the mappings needed to interpret those substitutions stayed local. This separated the context sent to the model from the data needed to translate its response back into the project.

![Diagram tracing local substitutions, approval of a cloud request, what crosses the boundary and separate approval of a file change.](/assets/portfolio/coding-assistant-local-boundary.webp "Prototype data flow. The original source and substitution map stay on the developer’s machine.")

## Approval before requests or edits

I added a gateway that checked credentials, recorded activity in an audit log and required human approval before a cloud request or file change. The gateway failed closed, blocking the request or file change when a check failed. Permission to send context and permission to change a file were separate decisions. This let me exercise the two approval paths separately.

## Offline checks and fixture comparisons

The prototype’s automated tests can exercise the round trip from context preparation to a proposed change offline. The evaluation harness runs coding fixtures under three conditions: a local model, the pseudonymised workflow, and a direct-cloud baseline on the fixture. It records whether the proposed fix passes the fixture checks and keeps blocked requests separate from baseline errors.

These were controlled prototype exercises. They cover specific fixtures and approval paths. The experiments did not establish production effectiveness or a general privacy guarantee.

[Education and scholarships](/resume.html)
