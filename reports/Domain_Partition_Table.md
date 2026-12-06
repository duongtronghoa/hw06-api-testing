# Domain partition table

Source: pinned EShop FR-04, FR-10, FR-15 and API §§2.2, 4.6 and 3.3. Outcomes use the final Original [Newman run](../evidence/original-sut/full/Newman_Report.json).

**Explicit.** FR-04 requires the initial zero and 10–11 digits for a populated phone. FR-10 specifies eligible transitions. FR-15 sets the name limit, required fields, positive numeric price on input and membership in the category list.

**Inferred by the oracle.** A successful accepted normalization still leaves a valid scalar phone. A known-absent B identifier cannot trigger a transition. An accepted alternative category encoding must resolve to the intended existing reference.

**Unspecified.** The phone clearing/omission and Unicode policy, order ID lexical grammar and cancel-body acceptance, price scale, category representation coercion and exact response schemas.

| API and field | Partitions and boundary samples | Case IDs and rationale |
|---|---|---|
| A · phone length | 9, 10, 11, 12 digits with initial zero | A-001–A-004. The accepted inclusive range is 10–11. The two adjacent lengths expose validation gaps. |
| A · character set | Nonzero prefix, internal letter/separator, other decimal digits, surrounding spaces, signed, line break | A-005–A-009, A-038, A-103. Unicode normalization is open. Accepted populated values still need FR-04 form. |
| A · type | JSON number, Boolean, array and object | A-010–A-013. The first two values cannot express the expected form. Structured values retain a coercion observation and enforce accepted scalar validity. |
| A · presence | Null, empty, omitted, empty whole object, array and null root | A-014/A-015, A-026, A-029–A-031. Clearing and replacement rules are undefined. Applicable supplied fields, identity and rejection nonmutation are checked. |
| A · name | Ordinary accents/apostrophe, long, empty, null, number or omitted | A-016–A-021, A-027. No explicit length/type-coercion or null rule. Verify known companion fields where appropriate. |
| A · address | Ordinary accented value, empty, null, structured or omitted | A-022–A-025, A-028. Verify companion fields and record address storage policy. |
| B · order ID | Existing, absent, known-absent zero, leading-zero alias, alphabetic, mixed, very long, exponent-like, safe-integer edge | B-001/B-002, B-015–B-022, B-033. Absence checked against seeded orders. The advertised API does not settle lexical grammar. |
| B · request body | Omitted, empty object, object with note, null, array, string, false | B-001, B-023–B-029, B-105. Acceptance is observed. Any accepted eligible mutation must produce canceled. Terminal orders remain terminal. |
| C · name | 1, 254, 255, 256 ASCII, empty, missing, null, whitespace-only, numeric, Unicode, multibyte at 255 | C-001–C-010, C-101/C-102/C-105. Whitespace, numeric coercion and Unicode counting policy remain open. |
| C · price | Zero, one, negative, positive fraction, larger positive, string, Boolean, object, missing and null | C-011–C-020, C-038, C-101/C-102. FR-15 requires positive numeric wire input. Fraction precision remains open. |
| C · category | Existing references 1–3, nonexistent, missing, null, numeric string, absent fractional | C-021–C-029, C-035, C-103/C-104. Acceptance of alternative encoding is open; actual accepted reference must exist. |
| C · optional fields | Both supplied, each omitted, both omitted, null separately, empty description, relative image reference | C-027–C-034. Assert accepted core fields and record unspecified optional storage or defaults. |
| C · existing name | Duplicate versus independent new name | C-036/C-037. Uniqueness is unspecified. Independently check newly inserted product and unchanged prior row. |
