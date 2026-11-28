# Benchmark 001: Rijksmonumenten in Zeist / Benchmark 001: rijksmonumenten in Zeist

**Nederlands** | [English](#english)

---

## Nederlands

### Vraag

Hoeveel rijksmonumenten staan in Zeist?

### Verwacht plan

intent: count
entity: Rijksmonument
filter:
  gemeente: Zeist

### Verwachte opgeloste waarden

gemeente_uri: http://standaarden.overheid.nl/owms/terms/Zeist_(gemeente)

### Verwachte uitkomst

180 (geteld 2026-11-28 met `monumenten_in_gemeente`)

### Notities

Alleen actuele rijksmonumenten worden geteld.
Gebruikt ceo:heeftJuridischeStatus met de actuele rijksmonumentstatus.
De gemeente wordt opgelost via OWMS.

---

## English

### Question

Hoeveel rijksmonumenten staan in Zeist? (How many rijksmonumenten are there in Zeist?)

### Expected plan

intent: count
entity: Rijksmonument
filter:
  gemeente: Zeist

### Expected resolved values

gemeente_uri: http://standaarden.overheid.nl/owms/terms/Zeist_(gemeente)

### Expected result

180 (counted 2026-11-28 with `monumenten_in_gemeente`)

### Notes

Only current rijksmonumenten are counted.
Uses ceo:heeftJuridischeStatus with the current rijksmonument status.
The municipality is resolved via OWMS.
