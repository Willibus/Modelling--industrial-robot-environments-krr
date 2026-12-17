# Use of AI tools

Team: William Trillo, Nathan Blanchard.

**Tool used:** Claude 

## Utilisation de l'intelligence artificielle

- Rédaction de la documentation (`documentation.html`), du fichier `README.md` à partir de l'énoncé du projet et de nos fichiers Turtle.
- Vérification de la cohérence entre les différents fichiers.ttl, notamment `events.ttl` et `instances.ttl` (par exemple, détection d'une incohérence causée par un événement de déplacement associé à deux intervalles temporels différents, via la chaîne des itinéraires et la propriété explicite `ev:hasTime` ; vérification que toutes les classes et propriétés de `events.ttl` sont présentes dans les données).
- Rédaction d'exemples de requêtes SPARQL correspondant aux questions de compétence.
- aide à la rédaction des axiomes des différents modules et à la manipulation des fichiers Turtle, notamment pour la création de nouvelles instances et l'ajout de propriétés aux instances existantes.

## Travail réalisé par notre équipe

- Conception des modules et de leurs axiomes, choix du scénario
- Chargement et tests dans GraphDB (OWL2-RL Optimized), exécution des règles SPARQL et des requêtes correspondant aux questions de compétence, puis correction des problèmes identifiés.
- Vérification et correction de l'ensemble des éléments produits par l'IA : les descriptions des termes ont été vérifiées à partir des propriétés `rdfs:label` et `rdfs:comment` présentes dans les fichiers Turtle

