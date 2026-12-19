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
caption = "Illustrative timing check with invented times. The rule is a project-authored assertion."

+++

For my 2026 honours project at the University of Newcastle, I designed OpenAPI extensions for business rules, lifecycle permissions and timing constraints. I added the extensions to a working copy of Australia’s Consumer Data Right banking API description and built a compiler and evaluator to test the rules against collected records.

## Rules that depend on earlier events

A schema can describe the timestamp fields in a transaction and the format each field should use. A rule about the order of two events also needs to compare their values. That kind of requirement is often written in prose. I wanted it to be inspectable alongside the API description and usable by a tool.

## How the prototype checks a rule

I designed six extension families for shared context, operation rules, invariants, semantic annotations, lifecycle permissions and temporal obligations. Structured conditions cover common cases, with Common Expression Language available for custom conditions. The reference compiler turns supported declarations into rules. The evaluator applies them offline to previously collected observations.

```article-element timing-check
```

## From fixture tests to the record assessment

An automated test driver built synthetic banking observations from fixture definitions with separately specified expected outcomes. The cases covered conforming values, violations, boundary values and incomplete inputs. It compared detailed findings by declaration and evidence identity and checked that the report summaries agreed on counts and unknown outcomes. A wider smoke run exercised the rules together. That run checked integration, while the labelled fixtures supplied the expected results for individual cases.

I then ran two timing assertions across 1.64 million anonymised transaction records. The checks compared execution time with posting time and with value time. Separate aggregate comparisons reproduced the counts and measured overlap between the two assertions. The record count describes the offline assessment’s input size. No throughput benchmark or Consumer Data Right conformance result was established by that assessment.

[OpenAPI Specification](https://spec.openapis.org/oas/) · [Australian Consumer Data Standards](https://consumerdatastandardsaustralia.github.io/standards/) · [Education and scholarships](/resume.html)
