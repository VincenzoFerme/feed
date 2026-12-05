# Feed RSS

Feed pubblico di letture e riflessioni di Vincenzo Ferme: https://vincenzoferme.github.io/feed/feed.xml

- `coda.json`: contenuti già approvati, in attesa del loro orario.
- Ogni ora tra le 6 e le 19 UTC parte `publish.py`, che agisce solo nelle fasce 08, 12, 16 e 20 (ora di Roma): sposta gli elementi arrivati all'orario in `feed.xml` e in `pubblicati.json`.
- Fuori da queste fasce, e di notte dopo le 20, il feed non cambia.
