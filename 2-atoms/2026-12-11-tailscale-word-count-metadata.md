---
id: 2026-12-11-tailscale-word-count-metadata
type: atom
certainty: tentative
sources: [sources/2026-12-11-tailscale-kb.md]
links: ["[[2026-1104-tailscale-el-metadato-word-count-de-las-capturas-no-es-confiable]]", "[[2026-1205-tailscale-kb-ask-ai-presente]]"]
---
## Claim
The 2026-12-11 Tailscale KB capture declares word_count: 488 and status: raw in its YAML frontmatter, continuing the metadata pattern observed across the capture corpus.

## Why It Matters
The reliability of the word_count metadata field has been questioned in prior atoms: the 2026-11-04 capture's declared word count was shown to not match the actual document content. If this pattern holds, the 488-word declaration for the 2026-12-11 capture may not reflect the actual technical content volume, limiting its usefulness as a corpus metrics field.

## [FRICTION]
> [[2026-1104-tailscale-el-metadato-word-count-de-las-capturas-no-es-confiable]] the 2026-11-04 capture's word_count metadata was demonstrated to be unreliable. The 2026-12-11 capture's declared word_count of 488 inherits this uncertainty: without a full re-count validation, the metadata cannot be trusted as an accurate proxy for document length. This friction means the word_count field in capture frontmatter should be treated as provisional evidence, not a verified metric, until a systematic validation campaign across the corpus establishes its reliability.
