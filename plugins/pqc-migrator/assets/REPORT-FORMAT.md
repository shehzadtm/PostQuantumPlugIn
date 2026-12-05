# ADF table based report standard

Version 0.4.0 adapts the skeleton of the user-supplied configuration review: document control, executive overview, scope and rating legend, grouped findings/corrections tables, detailed evidence tables and complete supporting context. Only the skeleton is reused. The private reference, customer information, contacts, topology and screenshots are not distributed.

The existing customer-neutral FMW reference supplies the Letter cover, A4 body, Oracle artwork and page fields. Its SHA256 remains 284913e585908eeafe19cd07194026454c8ded2b1012b2cb0bccda39b1e9811d. This is presentation artwork, not Oracle authorship, endorsement or certification.

Body uses 11-point Oracle Sans declarations; tables use 10.5-point declarations. Actual font substitutions must be recorded after rendering. Tables use a dark teal header, light alternate row shading, readable cell padding and repeating headers. Critical, Serious, Medium and Low have distinct fills with explicit text labels. Narrow labels and wide detail columns keep evidence and corrections readable. Page count may grow; never shrink text or omit findings to fit.

Use tabulate_findings.py to create the full Markdown from reviewed records and complete context, then format_report.py to render its structure into Word. No report field or supporting context is silently discarded. The formatter copies the final Markdown byte-for-byte, records its hash and checks ordered text/table-cell equivalence. Hyperlink fields retain visible destinations. Raw scanner severity remains unchanged; presentation High maps to Serious with documented rating rationale.

The formatter preserves the bundled template artwork/styles/theme/numbering/relationships while overriding body/table formatting for the new skeleton. Render every final page and inspect wrapping, repeated headers, splits, hyperlink text and footers. Structural integrity does not establish visual quality or runtime security. Prior reports are immutable historical artifacts.

From 0.4.1, place Source and test provenance immediately after the report title: repository/local source, revision, analyzed folder, review date, environment, actual checks and evidence, and explicit application runtime status. Include zero-finding sources; distinguish plugin fixture validation from application runtime results.
