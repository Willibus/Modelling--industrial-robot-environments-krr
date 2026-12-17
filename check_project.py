#!/usr/bin/env python3
"""Checks the Turtle files of the project.
Usage (from the project root):  python check_project.py
1. syntax of every file
2. prefixes bound to two different URIs
3. terms of the project used but never declared (classes, properties)
4. coverage of data/*.ttl: classes without instance, properties without triple
"""
import glob, re, sys, collections
import rdflib
from rdflib import RDF, RDFS, OWL, URIRef, BNode, Literal

NS = "https://example.org/krr/"
onto_files = sorted(glob.glob("ontologies/*.ttl"))
data_files = sorted(glob.glob("data/*.ttl"))
ok = True

# 1. syntax + 2. prefixes
onto, data = rdflib.Graph(), rdflib.Graph()
prefixes = collections.defaultdict(set)
for f in onto_files + data_files:
    try:
        (onto if f in onto_files else data).parse(f)
    except Exception as e:
        ok = False
        print(f"[SYNTAX] {f}: {str(e)[:200]}")
        continue
    for m in re.finditer(r"@prefix\s+([\w-]*):\s*<([^>]*)>", open(f, encoding="utf-8").read()):
        prefixes[m.group(1)].add((m.group(2), f))
for p, v in sorted(prefixes.items()):
    uris = {u for u, _ in v}
    if len(uris) > 1:
        ok = False
        print(f"[PREFIX] '{p}:' is bound to several URIs: " + "; ".join(sorted(uris)))
# same URI under different prefixes in the project namespace (informative)
byuri = collections.defaultdict(set)
for p, v in prefixes.items():
    for u, _ in v:
        if u.startswith(NS): byuri[u].add(p)
for u, ps in byuri.items():
    if len(ps) > 1: print(f"[INFO] {u} is used with several prefixes: {sorted(ps)} (harmless)")

# 3. undeclared terms
g = rdflib.Graph()
for f in onto_files + data_files:
    try: g.parse(f)
    except Exception: pass
cls_decl = {s for s, o in g.subject_objects(RDF.type) if o in (OWL.Class, RDFS.Class)}
prop_decl = {s for s, o in g.subject_objects(RDF.type)
             if o in (OWL.ObjectProperty, OWL.DatatypeProperty, RDF.Property, OWL.AnnotationProperty,
                      OWL.FunctionalProperty, OWL.SymmetricProperty, OWL.TransitiveProperty)}
# a term defined only with owl:Restriction etc. is not a named term; ignore blank nodes
def proj(x): return isinstance(x, URIRef) and str(x).startswith(NS)
undeclared_cls, undeclared_prop = collections.Counter(), collections.Counter()
class_positions = [RDFS.subClassOf, RDFS.domain, RDFS.range, OWL.someValuesFrom, OWL.allValuesFrom,
                   OWL.disjointWith, OWL.equivalentClass, OWL.onClass]
for s, p, o in g:
    if proj(p) and p not in prop_decl: undeclared_prop[p] += 1
    if p == RDF.type and proj(o) and o not in cls_decl: undeclared_cls[o] += 1
    if p in class_positions:
        for x in (s, o):
            if proj(x) and x not in cls_decl and x not in prop_decl: undeclared_cls[x] += 1
    if p in (OWL.onProperty, RDFS.subPropertyOf, OWL.inverseOf) :
        for x in (s, o):
            if proj(x) and x not in prop_decl: undeclared_prop[x] += 1
    if p == OWL.propertyChainAxiom:
        pass
# property chains members
for s, o in g.subject_objects(OWL.propertyChainAxiom):
    for item in rdflib.collection.Collection(g, o):
        if isinstance(item, BNode):
            print(f"[RL] property chain of {s.n3(g.namespace_manager)} contains an inverse/complex expression: "
                  "OWL 2 RL / GraphDB may ignore this chain. Use a named inverse property instead.")
        elif proj(item) and item not in prop_decl: undeclared_prop[item] += 1
for t in sorted(undeclared_cls):
    ok = False; print(f"[UNDECLARED CLASS]    {t.n3(g.namespace_manager)}  ({undeclared_cls[t]} uses)")
for t in sorted(undeclared_prop):
    ok = False; print(f"[UNDECLARED PROPERTY] {t.n3(g.namespace_manager)}  ({undeclared_prop[t]} uses)")
# equivalentClass with unionOf (not OWL 2 RL)
for s, o in g.subject_objects(OWL.equivalentClass):
    if isinstance(o, BNode) and any(True for _ in g.triples((o, OWL.unionOf, None))) or \
       (isinstance(o, BNode) and any(isinstance(x, BNode) and (x, OWL.unionOf, None) in g
                                      for x in rdflib.collection.Collection(g, g.value(o, OWL.intersectionOf)) if g.value(o, OWL.intersectionOf))):
        print(f"[RL] {s.n3(g.namespace_manager)}: owl:equivalentClass containing owl:unionOf is outside OWL 2 RL.")

# 4. coverage of the instance data
if data_files:
    classes = {c for c in cls_decl if proj(c) and any(c in s for s in [set(onto.subjects(RDF.type, OWL.Class))])}
    props = {p for p in prop_decl if proj(p) and p in set(onto.subjects(RDF.type, None))}
    used_cls = {o for o in data.objects(None, RDF.type)}
    used_prop = {p for p in data.predicates()}
    mc = sorted(c for c in classes if c not in used_cls)
    mp = sorted(p for p in props if p not in used_prop)
    print(f"\nCoverage of data/*.ttl: {len(classes)-len(mc)}/{len(classes)} classes, {len(props)-len(mp)}/{len(props)} properties have an example.")
    for c in mc: print("  class without instance:   ", c.n3(g.namespace_manager))
    for p in mp: print("  property without triple:  ", p.n3(g.namespace_manager))
else:
    print("\n(no data/*.ttl file found: coverage not checked)")
print("\nRESULT:", "no blocking problem found" if ok else "problems to fix (see above)")
sys.exit(0 if ok else 1)