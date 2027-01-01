"""Exercise a staged installation with isolated data and a real HTTP listener."""
from contextlib import contextmanager
from pathlib import Path
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]


def install(work):
    subprocess.run(["make", "install", f"PREFIX={work / 'stage'}"], cwd=ROOT, check=True)
    return next((work / "stage/lib").iterdir())


def free_port():
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


@contextmanager
def serve(work, app, port, *args):
    with tempfile.TemporaryFile(mode="w+") as log:
        proc = subprocess.Popen(["tclsh9.1", app / "main.tcl", "--port", str(port), *args],
                                cwd=work, stdout=log, stderr=log)
        try:
            for _ in range(150):
                if proc.poll() is not None:
                    raise RuntimeError("Site exited during startup")
                try:
                    with socket.create_connection(("127.0.0.1", port), timeout=.2):
                        break
                except OSError:
                    time.sleep(.05)
            else:
                raise RuntimeError("Site did not start")
            yield
        except Exception:
            log.seek(0)
            print(log.read())
            raise
        finally:
            proc.terminate()
            proc.wait(timeout=10)


def main():
    port = free_port()
    base = f"http://localhost:{port}"

    def fetch(path, status=200, method="GET"):
        try:
            response = urllib.request.urlopen(urllib.request.Request(base + path, method=method), timeout=5)
        except urllib.error.HTTPError as error:
            response = error
        with response:
            assert response.status == status, (path, response.status)
            return response.read().decode()

    with tempfile.TemporaryDirectory() as directory:
        work = Path(directory)
        app = install(work)
        note = app / "content/wiki/walk.md"
        note.write_text("# A late walk\n\n<script>unsafe()</script>")
        with serve(work, app, port):
            home = fetch("/")
            assert "A late walk" in home
            assert home.index("second-visit") < home.index("the-pencil") < home.index("under-the-bridge")
            assert "<script>unsafe()" not in fetch("/wiki/walk")
            assert "dict incr" in fetch("/wiki/recording-log")
            assert "Notebook" in fetch("/wiki") and "Journal" in fetch("/blog")
            assert "/notebook.svg" in fetch("/wiki/about")
            assert "<svg" in fetch("/notebook.svg") and ".desk-note" in fetch("/style.css")
            assert "Revision history" not in fetch("/blog/2026-11-04-the-pencil")
            assert not fetch("/wiki/now", method="HEAD")
            for path in ("/user/login", "/user/register", "/wiki/_new", "/wiki/_edit/walk",
                         "/blog/_new", "/blog/_edit/2026-11-04-the-pencil"):
                fetch(path, 404)
                fetch(path, 403 if path == "/wiki/_new" else 404, "POST")
        note.write_text("# New heading\n\nSame address.")
        with serve(work, app, port):
            assert "New heading" in fetch("/") and "Same address." in fetch("/wiki/walk")
        note.unlink()
        for post in (app / "content/blog").glob("*.md"):
            post.unlink()
        with serve(work, app, port):
            fetch("/wiki/walk", 404)
            assert "New heading" not in fetch("/")
            assert "No posts yet" in fetch("/")
        assert not list(work.rglob("accounts.keys"))
    print("Personal site passed publication, refresh, asset and read-only checks.")


if __name__ == "__main__":
    main()
