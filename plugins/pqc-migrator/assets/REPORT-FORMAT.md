# FMW visual format for PQC reports

Source: the user-supplied fmw-rca 1.1.0 customer-neutral assets/rca-reference.docx. Original SHA256: 284913e585908eeafe19cd07194026454c8ded2b1012b2cb0bccda39b1e9811d. This is a visual asset, not incident evidence. Generic artwork and branding remain attributable to their respective owners and do not imply endorsement or approval.

Preserve the Letter cover and A4 body sections, Oracle CSS marks and patterns, orange/black cover treatment, heading styles, body typography, black table headers, grid lines and page fields. Keep the full report text in its original order. Remove template instructions and stale navigation caches, not source report content. No compulsory RCA sections are added. Page count may grow without limit to fit the content. Do not shrink fonts to hide overflow.

The formatter patches OOXML from a copy of the reference and preserves artwork/styles/theme/numbering/relationships. It copies the authoritative Markdown unchanged, records a SHA256 hash and compares every ordered text block/table cell before writing the document. Existing output folders are rejected to prevent report overwrites. Heading markers and Markdown syntax become Word structures; substantive text and link destinations remain visible.

Python 3.9+ and lxml are needed only for formatting. Render/field tools are additional environment capabilities. Use available bundled document tools; if unavailable, disclose the gap and use an authorized rendering environment. CI checks generic font fallback, not exact Oracle Sans font fidelity; Oracle font binaries are not bundled. A structural/content PASS does not establish visual quality or runtime PQ readiness.
