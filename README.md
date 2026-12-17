# Modelling--industrial-robot-environments-krr
The goal is to provide a knowledge model to describe information related to an industrial environment made of machines, places, tools that evolve in time an space.

 William Trillo, Nathan Blanchar


## Contents

| File | Description |
|---|---|
| `allen.ttl` | Time: instants, intervals, the 13 Allen relations, inverses, composition |
| `rcc8.ttl` | Space: RCC8 relations, inverses, composition |
| `places.ttl` | Place hierarchy and general spatial relations |
| `machines.ttl` | Systems, machines, connection points, connections, functions |
| `robots.ttl` | Picking/moving robots, pick, release and move actions |
| `itineraries.ttl` | Itineraries, steps, crossing/overlapping detection |
| `events.ttl` | Events, actions, states, temporal order, causality, pre/post-conditions |
| `allen-rules.rq` | SPARQL update: Allen relations computed from datetimes |
| `events-rules.rq` | SPARQL checks: unmet pre-conditions, agent doing two things at once |
| `instances.ttl` | Example data instantiating all classes and properties |
| `documentation.html` | Documentation: terms, design choices, examples, competency questions |
| `AI_USAGE.md` | How AI tools were used |
| `check_project.py` | Test script for the project |


## Module dependencies

`events` → `allen`, `rcc8`, `places`, `machines`, `itineraries`.
Namespaces are of the form `https://example.org/krr/<module>#` (data: `https://example.org/krr/data#`).

## How to use (GraphDB)

1. Create a repository with the ruleset **OWL2-RL (Optimized)**.
2. Import the seven ontology modules, then `instances.ttl`.
3. Execute `allen-rules.rq` as a SPARQL update (computes Allen relations between intervals from their datetimes), then `events-rules.rq`.
4. Run the competency queries of section 11 of `documentation.html`.

An import error or an inconsistency means that the data contradicts an axiom

## Competency questions covered

Tools available in a place ; where a robot was at a time ; events before a robot moved to a place ; sequence of places of a move event ; machines able to do a function ; robots at the same place at the same time.
