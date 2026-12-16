# exponentialcms-client-vala

The Vala (GObject) client of the [Exponential](https://github.com/se7enxweb/exponential) content REST API
(`/api/content/v1`), for GNOME applications: a shared library on GLib, libsoup 3 and json-glib, with a VAPI, a C header
and a pkg-config file, so Vala, C and other GObject languages use it alike.

It is generated from the kernel's headless contract: the OpenAPI 3.1 document every installation serves at
`/api/openapi.json` and the kernel keeps as `share/api/exponential-core.openapi.json` (copied to `schema/`, with its
source commit and schema hash in `schema/SOURCE.json`). `scripts/generate.py` writes `src/exponential-client.vala`:
a class with `from_json ()` per object schema and an async method of `Exponential.Client` per operation. CI fails when
the committed client differs from what the contract generates, and the Contract workflow takes the kernel's current
contract every day and opens a pull request.

## Build

```bash
meson setup build && ninja -C build && sudo ninja -C build install
```

## Use

```vala
var client = new Exponential.Client ("https://www.example.com");
client.api_key = Environment.get_variable ("EXPONENTIAL_API_KEY");   // optional: anonymous requests read the public contract
var version = yield client.get_version ();
var page = yield client.list_children (2, null, null, 10);
foreach (var item in page.items) print ("%s\n", item.name);
if (client.served_schema_hash != Exponential.SCHEMA_HASH) warning ("the site serves another contract: regenerate");
```

Fields the generator has no plain Vala type for (one of several types, free objects) are `Json.Node`; every object
also keeps the answer as `raw`.

## Your own classes

This client covers the kernel's core contract. For your site's own content classes, run `scripts/generate.py` with the
site's document (`https://www.example.com/api/openapi.json`, saved to a file).

## Versions

The first version is 0.0.1 (`VERSION`). A version is a tag `v<version>` on `main`; a published version is never
changed or replaced.

## Licensing

MIT OR LGPL-2.1-or-later OR GPL-2.0-or-later, at your choice. See [LICENSING.md](LICENSING.md).
