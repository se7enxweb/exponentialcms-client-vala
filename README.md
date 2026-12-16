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

## Other clients

The same contract, generated for other platforms. The contract itself is described in the
[headless guides](https://github.com/se7enxweb/exponential/tree/main/doc/eng-us/headless) and on
[eZpedia](https://ezpedia.exponential.earth/en/exp/headless).

- TypeScript: [@exponentialcms/client-typescript](https://www.npmjs.com/package/@exponentialcms/client-typescript) on npm
- Dart and Flutter: [exponentialcms_client](https://pub.dev/packages/exponentialcms_client) on pub.dev
- PHP: [se7enxweb/exponentialcms-client-php](https://packagist.org/packages/se7enxweb/exponentialcms-client-php) on Packagist
- Python: [exponentialcms-client](https://pypi.org/project/exponentialcms-client/) on PyPI
- Ruby: [exponentialcms-client](https://rubygems.org/gems/exponentialcms-client) on RubyGems
- Rust: [exponentialcms-client](https://crates.io/crates/exponentialcms-client) on crates.io
- Go: [exponentialcms-client-go](https://pkg.go.dev/github.com/se7enxweb/exponentialcms-client-go)
- .NET (C#): [ExponentialCMS.Client](https://www.nuget.org/packages/ExponentialCMS.Client) on NuGet
- PowerShell: [ExponentialCMS](https://www.powershellgallery.com/packages/ExponentialCMS) on the PowerShell Gallery, built on the .NET client
- Kotlin and Java (Android, JVM): [earth.exponential:exponentialcms-client](https://central.sonatype.com/artifact/earth.exponential/exponentialcms-client) on Maven Central
- Swift and Objective-C: [exponentialcms-client-swift](https://swiftpackageindex.com/se7enxweb/exponentialcms-client-swift) for Swift Package Manager
- C++/Qt (KDE): [exponentialcms-client-qt](https://github.com/se7enxweb/exponentialcms-client-qt)
- C++/WinRT (Windows 10 and 11): [exponentialcms-client-cppwinrt](https://github.com/se7enxweb/exponentialcms-client-cppwinrt)
- C for Windows (WinHTTP; Windows 2000 to 11): [exponentialcms-client-win32](https://github.com/se7enxweb/exponentialcms-client-win32)
- C for 32-bit DOS (DJGPP, Watt-32): [exponentialcms-client-dos](https://github.com/se7enxweb/exponentialcms-client-dos)
- Haiku: [exponentialcms-client-haiku](https://github.com/se7enxweb/exponentialcms-client-haiku), native C++ on the Network Kit
- Amiga: [exponentialcms-client-amiga](https://github.com/se7enxweb/exponentialcms-client-amiga), AmigaOS 3.x, 4.x and MorphOS
- A Flutter reader app built on the Dart client: [exponentialcms-example-flutter](https://github.com/se7enxweb/exponentialcms-example-flutter)

## Versions

The first version is 0.0.1 (`VERSION`). A version is a tag `v<version>` on `main`; a published version is never
changed or replaced.

## Licensing

MIT OR LGPL-2.1-or-later OR GPL-2.0-or-later, at your choice. See [LICENSING.md](LICENSING.md).
