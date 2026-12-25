// The client against tests/mock_server.py (port 8765): meson test -C build
async int run (Exponential.Client client) {
    int failed = 0;
    try {
        var version = yield client.get_version ();
        if (version.api == 1 && version.kernel == "6.0.15stable") {
            print ("PASS get_version: API v%s, kernel %s, schema %s\n", version.api.to_string (), version.kernel, version.schema_hash);
        } else {
            printerr ("FAIL get_version answered %s\n", version.kernel ?? "nothing");
            failed++;
        }
    } catch (Error e) {
        printerr ("FAIL get_version: %s\n", e.message);
        failed++;
    }

    // a write operation: POST with a JSON body; the stand-in checks the method, the Content-Type and the body
    try {
        var builder = new Json.Builder ();
        builder.begin_object ();
        builder.set_member_name ("language");
        builder.add_string_value ("eng-GB");
        builder.end_object ();
        var acquired = yield client.editorial_lock_acquire (42, builder.get_root ());
        if (acquired.object_id == 42 && acquired.language == "eng-GB" && acquired.held == true && acquired.mine == true) {
            print ("PASS editorial_lock_acquire: POST with a JSON body, object %s held in %s\n", acquired.object_id.to_string (), acquired.language);
        } else {
            printerr ("FAIL editorial_lock_acquire answered another lock (language %s)\n", acquired.language ?? "none");
            failed++;
        }
    } catch (Error e) {
        printerr ("FAIL editorial_lock_acquire: %s\n", e.message);
        failed++;
    }

    // a refused write operation comes back through the error path with the status and the problem
    try {
        yield client.editorial_lock_release (43);
        printerr ("FAIL editorial_lock_release of an unknown object did not fail\n");
        failed++;
    } catch (Exponential.ApiError.HTTP e) {
        if (e.message.has_prefix ("404 ") && "not_found" in e.message) {
            print ("PASS editorial_lock_release: the problem answer is an ApiError.HTTP (%s)\n", e.message);
        } else {
            printerr ("FAIL editorial_lock_release: unexpected error %s\n", e.message);
            failed++;
        }
    } catch (Error e) {
        printerr ("FAIL editorial_lock_release: %s\n", e.message);
        failed++;
    }
    return failed == 0 ? 0 : 1;
}

int main () {
    var loop = new MainLoop ();
    int status = 1;
    var client = new Exponential.Client ("http://127.0.0.1:8765");
    run.begin (client, (obj, res) => {
        status = run.end (res);
        loop.quit ();
    });
    loop.run ();
    return status;
}
