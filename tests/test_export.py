import zipfile

from labkit import export


def test_fetch_binaries_downloads_windows_cpu_archive(tmp_path, monkeypatch):
    monkeypatch.setattr(export, "ROOT", tmp_path)
    monkeypatch.setattr(export.platform, "system", lambda: "Windows")

    def download(url, archive):
        assert url.endswith(f"/llama-{export.LLAMA_TAG}-bin-win-cpu-x64.zip")
        with zipfile.ZipFile(archive, "w") as bundle:
            bundle.writestr("bin/llama-quantize.exe", "")
            bundle.writestr("bin/llama-server.exe", "")

    monkeypatch.setattr(export.urllib.request, "urlretrieve", download)

    binaries = export.fetch_binaries()

    assert binaries == {
        "quantize": str(tmp_path / ".llama-bin" / "bin" / "llama-quantize.exe"),
        "server": str(tmp_path / ".llama-bin" / "bin" / "llama-server.exe"),
    }
