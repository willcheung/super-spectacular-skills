# Quillfen Crate Wash, a fictional worked example

The company, operating figures, dates and source records in this example are invented. `SYNTHETIC-01` and `SYNTHETIC-02` identify the example inputs reproduced below. [Return to the editorial guide](research-to-publication.md).

## Candidate findings

| Candidate | Evidence | Editorial judgment |
| --- | --- | --- |
| Wash volume rose 25% from Q1 to Q2 2026. | The site went from 40,000 to 50,000 washes (`SYNTHETIC-01`). | The count shows more work went through the site. It leaves open whether each wash became cheaper to deliver. |
| Wash plus return freight dropped from $2.10 to $2.00 per wash, with freight eating half the wash savings. | The wash cost fell $0.20 per wash and the freight cost rose $0.10 per wash (`SYNTHETIC-01`, `SYNTHETIC-02`). | This answers the cost question a volume headline leaves open. Both components are measurable and the Q1 cost provides a baseline for testing whether savings last. |

Develop the second finding. Use volume as context and as a condition for the next test.

## Essay

### The truck bill ate half the savings at Quillfen Crate Wash

At Quillfen Crate Wash, a fictional company, grocers send back empty reusable crates. A single wash site cleans them, and trucks carry the clean crates back to customers. The site washed 50,000 crates in the second quarter of 2026, up from 40,000 in the first. By the time the clean crates had made the trip back, the company was spending ten cents less per wash than in Q1. The wash site alone had saved twenty.

Start with the cost of washing. The site's quarterly wash bill grew from $72,000 to $80,000. Divide those bills by the number of washes in each quarter and the cost falls from $1.80 to $1.60 per wash. That is consistent with spreading some site costs over more washes. The quarterly totals leave room for other explanations, including fewer labor hours per wash or a different mix of crates.

Now follow the clean crates out the door. Return freight rose from $12,000 to $20,000, or from $0.30 to $0.40 per wash. Adding the two costs gives $2.10 per wash in Q1 and $2.00 in Q2. A reader who stopped at the wash-site figures would expect twenty cents of savings on the two activities together. Once freight comes in, half of that saving disappears. This comparison covers washing and return freight at one site. Profitability would also depend on prices and other costs.

The next quarter could look worse even with a busy wash line. If the company picked up more customers on long routes or sent out more partly loaded trucks, freight per wash could rise again. The freight totals leave both possibilities open. Distance and truck loads by route, matched to the washes in each quarter, would help explain whether the extra freight cost came with serving a different set of customers or with using the same trucks less efficiently.

There is a specific way for the savings to fail the next test. If the site records at least 50,000 washes in Q3 2026 and wash plus return freight comes to $2.10 or more per wash on the same basis, the savings did not hold at Q2 volume or higher. Below 50,000 washes, that test stays open. A result below $2.10 at qualifying volume would show the savings persisted for another quarter. The route records would still matter for explaining why.

[Dated source map and calculations](#dated-source-map-and-calculations)

## Dashboard card

**Quillfen Crate Wash · Wash + return freight per wash** (fictional, single site)

- **$2.00** per wash in Q2 2026 · down from **$2.10** in Q1.
- **Cost components** · Per wash, cleaning fell $0.20 and return freight rose $0.10, absorbing half the saving.
- **Q3 test** · At least 50,000 washes and a comparable cost of $2.10 or more per wash would overturn the case for lasting savings at that volume. Lower volume leaves the test open.

[Synthetic inputs and calculation](#dated-source-map-and-calculations)

## Long-form X post

The wash line saved 20 cents a crate. The trucks took 10 cents back.

At fictional Quillfen Crate Wash, the same site washed 40,000 crates in Q1 2026 and 50,000 in Q2. Q2 washing cost $80,000, up from $72,000, but spread across more washes it dropped from $1.80 to $1.60 per wash.

Do the same division with the freight bill for getting clean crates back to grocers. $12,000 / 40,000 = $0.30. $20,000 / 50,000 = $0.40. Put washing and return freight together and the cost went from $2.10 to $2.00 per wash. The freight increase ate half the wash savings.

More distant grocers and partly loaded trucks could each explain a bigger freight bill per wash. Route distance and truck loads matched to the same wash counts would help tell those stories apart.

The Q3 check is simple. At 50,000 washes or more, a comparable wash and return freight cost of $2.10 or more per wash would wipe out the savings against Q1. Fewer than 50,000 washes leaves that test open.

## Short X post

At fictional Quillfen Crate Wash, wash + return freight fell from $2.10 to $2.00 per wash in Q2 2026 vs. Q1. Freight ate half the wash savings. At 50,000+ washes in Q3, $2.10 or more per wash on the same basis would erase the savings.

## Dated source map and calculations

The fictional quarters ended March 31 and June 30, 2026. Both records cover the same site and washes. The freight ledger assigns the cost of returning clean crates to the quarter in which they were washed.

| Synthetic source ID | Record date | Q1 2026 | Q2 2026 | Coverage |
| --- | --- | --- | --- | --- |
| `SYNTHETIC-01` | 2026-07-08 | 40,000 washes, $72,000 wash cost | 50,000 washes, $80,000 wash cost | Site operations statement. Wash count and wash costs. No cost breakdown by input or crate type. |
| `SYNTHETIC-02` | 2026-07-10 | $12,000 return freight | $20,000 return freight | Return freight ledger. Freight on clean crates from the same washes. No distance or load detail. |

- Volume growth = `(50,000 − 40,000) / 40,000 = 25%`.
- Wash cost per wash = `$72,000 / 40,000 = $1.80` in Q1 and `$80,000 / 50,000 = $1.60` in Q2.
- Return freight per wash = `$12,000 / 40,000 = $0.30` in Q1 and `$20,000 / 50,000 = $0.40` in Q2.
- Combined cost per wash = `($72,000 + $12,000) / 40,000 = $2.10` in Q1 and `($80,000 + $20,000) / 50,000 = $2.00` in Q2. The `$0.10` freight increase offsets `$0.10 / $0.20 = 50%` of the wash savings per wash. The displayed per-wash values are exact.
- For Q3 2026, use the same site, cost categories, freight attribution and wash count. At a minimum of 50,000 washes, a combined cost per wash greater than or equal to `$2.10` falsifies continued savings relative to Q1. Below 50,000 washes, the test is inconclusive.

An optional two-bar stacked chart would make the offset visible. For Q1 use $1.80 wash and $0.30 return freight. For Q2 use $1.60 wash and $0.40 return freight. Label the axis dollars per wash, label both totals and cite the two synthetic records and dates above.
