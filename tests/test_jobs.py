from corn.jobs import heartbeat, hello


def test_hello_default():
    msg = hello.run()
    assert "hello, world!" in msg


def test_hello_custom_name():
    assert "hello, corn!" in hello.run("corn")


def test_heartbeat_monotonic():
    a = heartbeat.run()
    b = heartbeat.run()
    ta = int(a.rsplit("=", 1)[1])
    tb = int(b.rsplit("=", 1)[1])
    assert tb == ta + 1
