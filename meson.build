project('exponentialcms-client', 'vala', 'c', version: files('VERSION'), license: 'MIT OR LGPL-2.1-or-later OR GPL-2.0-or-later',
        meson_version: '>= 1.1')

deps = [
  dependency('glib-2.0'),
  dependency('gobject-2.0'),
  dependency('json-glib-1.0'),
  dependency('libsoup-3.0'),
]

lib = library('exponentialcms-client-0', 'src/exponential-client.vala',
              dependencies: deps,
              vala_header: 'exponentialcms-client.h',
              vala_vapi: 'exponentialcms-client-0.vapi',
              install: true,
              install_dir: [true, true, true])

pkg = import('pkgconfig')
pkg.generate(lib, name: 'exponentialcms-client-0', description: 'The Exponential CMS content REST API client (GObject)',
             requires: ['gobject-2.0', 'json-glib-1.0', 'libsoup-3.0'])

smoke = executable('smoke', 'tests/smoke.vala', dependencies: deps + [declare_dependency(link_with: lib, include_directories: include_directories('.'))],
                   vala_args: ['--vapidir', meson.current_build_dir(), '--pkg', 'exponentialcms-client-0'])
test('smoke', smoke)
