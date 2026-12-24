"""quest-window.html에 테마별 포즈 그림과 배경을 직접 넣어 dist/quest-window.html을 만든다. 게시는 dist 쪽으로 한다."""
import base64, json, pathlib
d = pathlib.Path(__file__).parent
uri = lambda f: "data:image/webp;base64," + base64.b64encode(f.read_bytes()).decode()
pose = {t: {f.stem: uri(f) for f in sorted((d / n).glob("*.webp"))} for t, n in (("space", "img"), ("fantasy", "img-fantasy"))}
s = (d / "quest-window.html").read_text()
for a, b in (("/*POSES*/{}", json.dumps(pose)), ('src="img/idle.webp"', f'src="{pose["space"]["idle"]}"'), ('url("배경/판타지.webp")', f'url("{uri(d / "배경/판타지.webp")}")'), ('url("배경/우주.webp")', f'url("{uri(d / "배경/우주.webp")}")')):
    assert s.count(a) == 1, a
    s = s.replace(a, b)
(d / "dist").mkdir(exist_ok=True)
(d / "dist/quest-window.html").write_text(s)
print({t: len(v) for t, v in pose.items()}, len(s) // 1024, "KB")
