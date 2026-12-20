+++
title = "API Semantic Extensions for OpenAPI"
description = "OpenAPI rule compiler and evaluator for banking records."
stack = "Honours research · OpenAPI · Consumer Data Right"
order = 6
category = "Research"

[diagrams."api-semantic-rule-evaluation.webp"]
title = "From OpenAPI to a timing finding"
steps = [
  { title = "Describe the rule", description = "Attach a condition to the OpenAPI description. For example, execution time should be at or before posting time." },
  { title = "Compile the declaration", description = "The reference compiler translates supported declarations into rules the evaluator can run." },
  { title = "Check a record", description = "With fictional times of 09:20 for execution and 09:15 for posting, the evaluator reports an exception to the example rule." },
]
[elements.timing-check]
image = "api-semantic-rule-evaluation.webp"
alt = "Three-step diagram showing an OpenAPI declaration, compilation and a timing finding on a fictional transaction."
caption = "Fictional timestamps illustrate a timing rule defined by the project."

+++

For my 2026 honours project at the University of Newcastle, I developed OpenAPI extensions for business rules, lifecycle permissions and timing constraints. I applied them to a working copy of Australia’s Consumer Data Right banking API description and tested them with a prototype compiler and evaluator.

## Rules that depend on earlier events

A schema defines fields and formats. Checking the order of two events also requires comparing their timestamp values. The extensions express such rules alongside the API description so a tool can inspect and evaluate them.

## How the prototype checks a rule

The prototype defines six extension families: shared context, operation rules, invariants, semantic annotations, lifecycle permissions and temporal obligations. Structured conditions cover common rules and Common Expression Language supports custom conditions. The compiler translates supported declarations for offline evaluation against collected observations.

```article-element timing-check
```

## From fixture tests to the record assessment

The automated driver generated synthetic banking observations with independently specified expected outcomes for conforming, violating, boundary and incomplete inputs. It matched each finding to its rule and the evidence used to evaluate it, then checked summary counts and unknown outcomes. A separate run checked that the rules worked together.

The offline assessment applied two assertions to 1.64 million anonymised transaction records, comparing execution time with posting time and with value time. Separate aggregate comparisons reproduced the counts and measured overlap between the assertions. The assessment was limited to offline rule evaluation. Throughput and Consumer Data Right conformance remain unverified.

[OpenAPI Specification](https://spec.openapis.org/oas/) · [Australian Consumer Data Standards](https://consumerdatastandardsaustralia.github.io/standards/) · [Education and scholarships](/resume.html)
