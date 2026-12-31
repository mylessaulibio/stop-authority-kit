# Changelog

All notable changes to this kit are listed here, newest first. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Unreleased

### 2026-12-31: clickable links to the kit files

**Intent**

Turn the file list in the README into links. Link the drill log to the one-page result form, and remove an unexplained reference to the Pre-Go-Live report.

### 2026-12-10: Related repos in the README

**Intent**

Add a short list of the three related code repos under "More on this theme".

**Purpose**

Someone who finishes the paper kit can find the package, the sandbox Stop Test and the incident ledger without leaving the page.

### 2026-12-06: UNRUN and UNKNOWN outcome labels, and two clocks

**Intent**

Add two outcome labels, UNRUN and UNKNOWN, next to demonstrated, validated and untested. Add two timing lines, one from the stop order to the provider's commit and one from the stop order to the external system's record. Add a column in the drill log for UNRUN and UNKNOWN items.

**Purpose**

A stop record should not read as clean when part of the answer is missing. UNRUN names a check that could not be run and says why it did not run. UNKNOWN marks an action that already went out, such as a payment call, where the other side's record has not confirmed the result yet. It stays UNKNOWN until that record confirms it, so a third party's silence is not written up as a clean result. UNKNOWN applies while the second clock has no confirmed end.

Label naming borrowed from a public LinkedIn exchange with Marcin Marzec (Saphan Systems).

**Files**

- README.md: new "Outcome labels" section with the five labels and the two clocks.
- templates/one-page-result.md: two clock rows, an outcome labels table and a label key.
- templates/drill-log.md and stop-authority-kit.md: new "UNRUN or UNKNOWN items" column, and the same additions in the one-file copy.
- guides/first-stop-drill.md: labels and clocks added to "What to measure" and "After the drill".
