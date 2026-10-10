Type: task
Status: open
Blocked by: 02, 03

Blocks: the testing decisions in `spec.md`, which currently assume a single seam. This ticket
either confirms that seam is achievable from the built PDF, or forces it to be revised.

# Verify that the source text survives into the PDF

## Question

How do we prove the source text reaches the printed page intact — and can we, with the
tools available?

The spec's central guarantee is that source text is reproduced character-for-character. The
check it specifies compares two extractions of the original document, which catches drift in
the extractor. It does **not** catch loss between the intermediate and the rendered PDF: a
layout bug that drops, truncates, reorders or overlaps a paragraph would produce a book that
looks plausible and is wrong, and nothing currently on hand would notice.

**The problem is tooling.** There is no `pdftotext`, no `mutool`, no Ghostscript and no
system package manager on this machine. So the first job is to establish that a way of
reading text back out of a PDF exists here at all.

## Checklist

- [ ] Establish whether a **PDF text extractor is obtainable** — a static binary fetched
      over the network, or a pure-Python implementation. Report what was found and what it
      costs. If genuinely none is available, say so plainly: that is a real constraint and
      the spec's testing decisions have to be revised around it.
- [ ] Decide the **verification seam**. Reading text back out of the built PDF is the highest
      possible seam — it tests the actual artifact rather than an intermediate. Confirm it
      is viable before committing to it, because it may prove impractical for a
      free-embedded-font PDF with custom encodings.
- [ ] If viable, assert that the **text recovered from the PDF matches the extracted source
      text**. Expect and account for legitimate differences — ligatures and kerning can
      alter the recovered characters — and define what counts as a real difference rather
      than a rendering artefact.
- [ ] If not viable, say what is verifiable **instead**, and state honestly what remains
      unchecked. An unverified gap that is written down is acceptable; one that is assumed
      away is not.
- [ ] Note explicitly whether this seam is **additional** to the extractor-to-extractor check
      in the spec, or a replacement for it. The spec currently assumes a single seam, so
      this needs reconciling rather than quietly doubling the suite.

## Answer

_Not yet resolved._