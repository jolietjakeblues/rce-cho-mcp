# Benchmark 002: Rijksmonumenten in Amersfoort / Benchmark 002: rijksmonumenten in Amersfoort

**Nederlands** | [English](#english)

---

## Nederlands

### Vraag

Hoeveel rijksmonumenten staan in Amersfoort?

### Verwacht plan

intent: count
entity: Rijksmonument
filter:
  gemeente: Amersfoort

### Verwachte opgeloste waarden

gemeente_uri: http://standaarden.overheid.nl/owms/terms/Amersfoort_(gemeente)

### Verwachte uitkomst

460 (geteld 2026-11-28 met `monumenten_in_gemeente`)

### Notities

Alleen actuele rijksmonumenten worden geteld.
Gebruikt ceo:heeftJuridischeStatus met de actuele rijksmonumentstatus.
De gemeente wordt opgelost via OWMS.

---

## English

### Question

Hoeveel rijksmonumenten staan in Amersfoort? (How many rijksmonumenten are there in Amersfoort?)

### Expected plan

intent: count
entity: Rijksmonument
filter:
  gemeente: Amersfoort

### Expected resolved values

gemeente_uri: http://standaarden.overheid.nl/owms/terms/Amersfoort_(gemeente)

### Expected result

460 (counted 2026-11-28 with `monumenten_in_gemeente`)

### Notes

Only current rijksmonumenten are counted.
Uses ceo:heeftJuridischeStatus with the current rijksmonument status.
The municipality is resolved via OWMS.
