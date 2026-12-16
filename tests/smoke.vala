// The client against tests/mock_server.py (port 8765): meson test -C build
int main () {
    var loop = new MainLoop ();
    int status = 1;
    var client = new Exponential.Client ("http://127.0.0.1:8765");
    client.get_version.begin (null, (obj, res) => {
        try {
            var version = client.get_version.end (res);
            if (version.api == 1 && version.kernel == "6.0.15stable") {
                print ("PASS get_version: API v%s, kernel %s, schema %s\n", version.api.to_string (), version.kernel, version.schema_hash);
                status = 0;
            } else {
                printerr ("FAIL get_version answered %s\n", version.kernel ?? "nothing");
            }
        } catch (Error e) {
            printerr ("FAIL %s\n", e.message);
        }
        loop.quit ();
    });
    loop.run ();
    return status;
}
