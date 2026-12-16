# Changelog

## 0.0.1

- Added: The Vala (GObject) client of the content REST API `/api/content/v1` on libsoup 3 and json-glib, generated from
  the kernel's core contract (OpenAPI 3.1, schema da5fb4df49c5) by `scripts/generate.py`, with a VAPI, a C header and a
  pkg-config file.
- Added: CI validates the contract, checks that the generated client is current, builds it with Meson and runs it
  against a stand-in installation; the Contract workflow regenerates it from the kernel's current contract.
