# Benchmark 002: Rijksmonumenten in Amersfoort

## Question

Hoeveel rijksmonumenten staan in Amersfoort?

## Expected plan

intent: count
entity: Rijksmonument
filter:
  gemeente: Amersfoort

## Expected resolved values

gemeente_uri: http://standaarden.overheid.nl/owms/terms/Amersfoort_(gemeente)

## Expected result

460 (geteld 2026-11-28 met `monumenten_in_gemeente`)

## Notes

Only current rijksmonumenten are counted.
Uses ceo:heeftJuridischeStatus with the current rijksmonument status.
Gemeente is resolved via OWMS.