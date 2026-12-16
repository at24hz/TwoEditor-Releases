"""검증한 설치 파일만 공개한다. 임시 전달 브랜치의 코드는 실행하지 않는다."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile
import zipfile

REPO = "at24hz/TwoEditor-Releases"
VERSION = r"v(?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2}"
BRANCH = rf"delivery/({VERSION})/([a-f0-9]{{64}})/[0-9]+-[0-9]+"
DOCS = ("README.md", "README.en.md")


def require(valid, why):
    if not valid:
        raise SystemExit(why)


def api(endpoint, data=None, method="POST"):
    cmd = ["gh", "api", f"repos/{REPO}/{endpoint}"]
    params = None
    if data is not None:
        cmd.extend(["--method", method, "--input", "-"])
        params = json.dumps(data).encode()
    return json.loads(subprocess.check_output(cmd, input=params))


def git(*args):
    return subprocess.check_output(["git", *args])


def version(tag):
    require(re.fullmatch(VERSION, tag), "잘못된 버전")
    return tuple(map(int, tag[1:].split(".")))


def update(text, tag):
    prefix = f"https://github.com/{REPO}/releases/download/"
    start = re.search(re.escape(prefix) + f"({VERSION})/", text)
    require(start, "다운로드 링크를 찾지 못했습니다.")
    old = start[1]
    require(version(tag) >= version(old), "이전 버전으로 되돌릴 수 없습니다.")
    require(f"{prefix}{old}/TwoEditor-{old[1:]}-Setup-x64.zip" in text, "기존 링크의 버전 불일치")
    return "\n".join(line.replace(old[1:], tag[1:]) if f"github.com/{REPO}/releases/" in line else line
                     for line in text.split("\n"))


def receive(branch, sha, folder):
    match = re.fullmatch(BRANCH, branch)
    require(match and re.fullmatch("[0-9a-f]{40}", sha), "전달 브랜치 확인 필요")
    tag, digest = match.groups()
    path = folder / f"TwoEditor-{tag[1:]}-Setup-x64.zip"
    # 전달 커밋은 읽기만 한다. 실행 코드는 공개 main에서 가져온다.
    git("fetch", "-q", "--depth=2", f"https://github.com/{REPO}.git", sha)
    changes = git("diff", "--name-status", "-z", f"{sha}^", sha)
    require(changes == b"A\0" + path.name.encode() + b"\0", "전달 커밋은 설치 ZIP 한 개만 추가해야 합니다.")
    obj = f"{sha}:{path.name}"
    require(0 < int(git("cat-file", "-s", obj)) <= 80 * 1024 * 1024, "파일 크기 확인 필요")
    data = git("cat-file", "blob", obj)
    require(hashlib.sha256(data).hexdigest() == digest, "전달 중 파일이 변경되었습니다.")
    path.write_bytes(data)
    with zipfile.ZipFile(path) as z:
        require(z.namelist() == ["TwoEditor-Setup-x64.exe"], "설치 파일 구성 오류")
        require(z.infolist()[0].file_size <= 512 * 1024 * 1024 and z.testzip() is None, "ZIP 검사 실패")
    return tag, digest, path


def notes(tag, digest, name):
    return f"""## Windows 11 x64

[설치 파일 다운로드 · Download installer](https://github.com/{REPO}/releases/download/{tag}/{name})

### 한국어
ZIP 압축을 풀고 `TwoEditor-Setup-x64.exe`를 실행하세요. 설치 언어를 선택한 다음 안내에 따라 필요한 구성 요소를 설치합니다.

[사용 안내](https://github.com/{REPO}#readme)

### English
Extract the ZIP and run `TwoEditor-Setup-x64.exe`. Choose the installer language and follow the prompts to install any missing components.

[English guide](https://github.com/{REPO}/blob/main/README.en.md)

### SHA-256 · ZIP
`{digest}`
"""


def check_asset(release, path, digest):
    assets = release["assets"]
    require(not release["prerelease"] and len(assets) == 1 and assets[0]["name"] == path.name
            and assets[0]["state"] == "uploaded" and assets[0]["size"] == path.stat().st_size
            and assets[0].get("digest") == "sha256:" + digest,
            "같은 버전에 다른 파일이 있습니다. 기존 공개 파일을 보존합니다.")


def update_docs(head, docs, tag):
    # 임시 브랜치의 파일이나 이력은 main에 합치지 않는다.
    entries = [{"path": name, "mode": "100644", "type": "blob", "content": text}
               for name, text in docs.items()]
    tree = api("git/trees", {"base_tree": git("rev-parse", "HEAD^{tree}").decode().strip(), "tree": entries})
    commit = api("git/commits", {"parents": [head], "tree": tree["sha"],
                                 "message": f"TwoEditor {tag} 한영 다운로드 안내 갱신"})
    api("git/refs/heads/main", {"sha": commit["sha"], "force": False}, "PATCH")
    return commit["sha"]


def prepare_draft(tag, digest, path):
    refs = api(f"git/matching-refs/tags/{tag}")
    require(not any(r["ref"] == "refs/tags/" + tag for r in refs), "이미 등록된 버전입니다.")
    body = notes(tag, digest, path.name)
    title = f"TwoEditor {tag[1:]}"

    def find():
        return [r for r in api("releases?per_page=100") if r["tag_name"] == tag and r["draft"]]

    drafts = find()
    if not drafts:
        subprocess.run(["gh", "release", "create", tag, str(path), "--repo", REPO,
                        "--target", "main", "--draft", "--title", title, "--notes", body], check=True)
        drafts = find()
    require(len(drafts) == 1, "초안 확인 필요")
    draft = drafts[0]
    require(draft["name"] == title and (draft["body"] or "").replace("\r\n", "\n").strip() == body.strip(),
            "직접 작성한 초안은 자동으로 변경하지 않습니다.")
    check_asset(draft, path, digest)
    return draft["id"]


def publish(tag, digest, path):
    latest = api("releases/latest")
    require(version(tag) >= version(latest["tag_name"]), "이미 더 최신 버전이 공개되어 있습니다.")
    head = git("rev-parse", "HEAD").decode().strip()
    docs = {name: Path(name).read_text(encoding="utf-8") for name in DOCS}
    updated = {name: update(text, tag) for name, text in docs.items()}
    if latest["tag_name"] == tag:
        check_asset(latest, path, digest)
        if updated != docs:
            update_docs(head, updated, tag)
        print("같은 버전의 기존 릴리스를 유지합니다.", latest["html_url"])
        return

    draft_id = prepare_draft(tag, digest, path)
    # GITHUB_TOKEN으로 태그를 생성할 때는 공개 main의 최신 커밋을 사용한다.
    if updated != docs:
        head = update_docs(head, updated, tag)
    require(api("git/ref/heads/main")["object"]["sha"] == head, "main이 변경되어 게시를 중단합니다.")
    release = api(f"releases/{draft_id}", {"target_commitish": head, "draft": False,
                                          "make_latest": "true"}, "PATCH")
    require(not release["draft"] and release["tag_name"] == tag, "게시 결과 확인 필요")
    check_asset(release, path, digest)
    print(release["html_url"])


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp:
        publish(*receive(os.environ["GITHUB_REF_NAME"], os.environ["GITHUB_SHA"], Path(temp)))
