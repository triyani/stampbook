# Gnome Tavern — DoraHacks submission draft (Stampbook)

**Project name:** Stampbook

**Tagline:** Loyalty stamp cards for small merchants, recorded on-chain.

**Description:**
Paper stamp cards get lost, soaked, and forged. Stampbook moves the card
into a Gno.land realm: a food stall or small shop creates a program
("collect 9 stamps, get 1 free portion"), hands customers one-time stamp
codes, and the realm keeps tamper-evident progress and reward vouchers.
Only sha256 hashes of the codes go on-chain — secrets stay private until
claimed. Daily caps, code/program/voucher expiry, non-transferable
progress and vouchers, and exactly-once redemption are enforced by the
realm and covered by 11 tests. No token, no escrow, no custody of funds:
the realm is only the record, and its public Render pages (index, program,
customer stamp card, voucher) make that record auditable by anyone.

**Live deployment (Onyx testnet):**
https://onyx.testnets.gno.land/r/g1fep7q0v3czjvtl06gucffjaztyy7mgsfay0ttx/stampbook
Package: gno.land/r/g1fep7q0v3czjvtl06gucffjaztyy7mgsfay0ttx/stampbook

**Demo evidence on Onyx:** program #1 "Siomay AA" created (height
1633496), code hashes registered, customer claimed 3 stamps, voucher #1
issued (height 1633513) and redeemed by the merchant (height 1633515);
replay and double-redeem rejected.

**Repository:** (fill after public repo is published)
**Demo video:** (fill after recording; script in DEMO.md)
