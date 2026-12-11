"""새 Unity WebGL 빌드(zip을 푼 폴더)를 이 저장소에 반영합니다.
사용법: python3 -I update-build.py <압축 푼 빌드 폴더>
- Build/*.br 은 압축을 풀어 Build/game.* 로 저장 (GitHub Pages는 .br을 못 다룸)
- index.html 은 건드리지 않음 (모바일용으로 직접 만든 페이지 유지)
필요: pip install brotli
"""
import sys, glob, os, shutil, brotli
src = sys.argv[1]; here = os.path.dirname(os.path.abspath(__file__))
b = os.path.join(src, "Build")
def one(pat):
    m = glob.glob(os.path.join(b, pat)); assert len(m) == 1, (pat, m); return m[0]
shutil.copyfile(one("*.loader.js"), os.path.join(here, "Build", "game.loader.js"))
for ext in ["data", "framework.js", "wasm"]:
    f = glob.glob(os.path.join(b, f"*.{ext}.br"))
    out = os.path.join(here, "Build", f"game.{ext}")
    if f: open(out, "wb").write(brotli.decompress(open(f[0], "rb").read()))
    else: shutil.copyfile(one(f"*.{ext}"), out)
for d in ["StreamingAssets", "TemplateData"]:
    if os.path.isdir(os.path.join(src, d)):
        shutil.copytree(os.path.join(src, d), os.path.join(here, d), dirs_exist_ok=True)
print("done")
