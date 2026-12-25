# Changelog

## 0.0.3

- Added: The write operations of the kernel's core contract (schema `32822b8b68a6`). 0.0.2 generated only its GET
  operations: the generator skipped every operation whose method was not GET, so the drafts, versions, locks,
  locations, translations, approval, scheduling, preview token, upload and focal point operations that change content
  were missing. Every operation is generated now: GET, POST, PUT, PATCH and DELETE.
- Added: A write operation takes its request body as a `Json.Node` (`body`, after the path parameters; `null` or left
  out where the contract makes the body optional). It is serialized with `Json.Generator` and sent as
  `application/json`. The answer is read like a GET answer into the generated class; a problem answer
  (`application/problem+json`) is an `ApiError.HTTP` with the status and the problem text, as before.
- Added: `Client.send (method, path, query, body)`, the request every operation goes through; `call (path, query)` is a
  GET through it, unchanged for existing callers.
- Updated: The CI stand-in answers a POST with a JSON body and checks its method, Content-Type and body; the smoke test
  sends it and checks a refused write operation's problem.

## 0.0.2

- Updated: The client is generated from the kernel's core contract `share/api/exponential-core.openapi.json`
  (schema `32822b8b68a6`, published by se7enxweb/exponential since `d867300022`, before `da5fb4df49c5`), the read API with the editorial, media and access feature sets. The scripts take
  `CONTRACT=core|extended` (default core).
- Added: The operations of the editorial, media and access feature sets: drafts, versions, diff, locks, locations,
  translations, approval, scheduling, preview tokens, uploads, image aliases and focal points, access checks.
- Updated: `GET /resolve` takes `urlAlias`; `path` is deprecated and still accepted.
- Updated: `Content` is one object schema instead of an `allOf`, every cacheable GET takes `If-None-Match`, and eztags
  fields carry `<field>_tags`.
- Updated: A class whose name plus `Class` is another schema (`Content` and `ContentClass`) gets its GObject class
  struct named `Exponential<Name>ObjectClass`, so the C header no longer defines `ExponentialContentClass` twice.

## 0.0.1

- Added: The Vala (GObject) client of the content REST API `/api/content/v1` on libsoup 3 and json-glib, generated from
  the kernel's core contract (OpenAPI 3.1, schema da5fb4df49c5) by `scripts/generate.py`, with a VAPI, a C header and a
  pkg-config file.
- Added: CI validates the contract, checks that the generated client is current, builds it with Meson and runs it
  against a stand-in installation; the Contract workflow regenerates it from the kernel's current contract.
