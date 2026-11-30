"""IG 輪播發文（Instagram API with Instagram Login）

用法：
  python3.12 publish.py check                       檢查 token、顯示帳號
  python3.12 publish.py preview posts/<資料夾>      列出要發的圖片網址與文案，不發文
  python3.12 publish.py publish posts/<資料夾>      真的發文

.env 需要：
  IG_ACCESS_TOKEN=...
  IMAGE_BASE_URL=https://raw.githubusercontent.com/<帳號>/<repo>/main   （圖片公開網址前綴）
"""
import os
import sys
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parent
API = "https://graph.instagram.com/v23.0"


def load_env():
    env = {}
    f = ROOT / ".env"
    if f.exists():
        for line in f.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k in ("IG_ACCESS_TOKEN", "IMAGE_BASE_URL")})
    return env


ENV = load_env()
TOKEN = ENV.get("IG_ACCESS_TOKEN", "")


def call(method, path, **params):
    params["access_token"] = TOKEN
    r = requests.request(method, f"{API}/{path}", params=params, timeout=60)
    data = r.json()
    if "error" in data:
        raise SystemExit(f"API 錯誤：{data['error'].get('message')}")
    return data


def me():
    return call("GET", "me", fields="user_id,username,account_type")


def post_assets(folder):
    d = ROOT / folder
    imgs = sorted(p for p in d.iterdir() if p.suffix.lower() in (".jpg", ".jpeg"))
    caption = (d / "caption.txt").read_text().strip()
    base = ENV.get("IMAGE_BASE_URL", "").rstrip("/")
    rel = d.relative_to(ROOT).as_posix()
    urls = [f"{base}/{rel}/{p.name}" for p in imgs]
    return urls, caption


def wait_ready(cid):
    for _ in range(30):
        s = call("GET", cid, fields="status_code").get("status_code")
        if s == "FINISHED":
            return
        if s in ("ERROR", "EXPIRED"):
            raise SystemExit(f"容器 {cid} 狀態 {s}")
        time.sleep(3)
    raise SystemExit(f"容器 {cid} 處理逾時")


def main():
    if not TOKEN:
        raise SystemExit("找不到 IG_ACCESS_TOKEN，請先填 .env")
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    info = me()
    print(f"帳號：@{info.get('username')}（{info.get('account_type')}）")
    if cmd == "check":
        return
    urls, caption = post_assets(sys.argv[2])
    if not 2 <= len(urls) <= 10:
        raise SystemExit(f"輪播需 2–10 張，目前 {len(urls)} 張")
    for u in urls:
        r = requests.head(u, timeout=20, allow_redirects=True)
        print(f"  {'OK ' if r.ok else 'ERR'} {u}")
        if not r.ok:
            raise SystemExit("有圖片網址打不開，先確認已上傳")
    print("\n--- 文案 ---\n" + caption + "\n------------")
    if cmd != "publish":
        print("（預覽模式，未發文）")
        return
    uid = info["user_id"]
    children = []
    for u in urls:
        c = call("POST", f"{uid}/media", image_url=u, is_carousel_item="true")["id"]
        wait_ready(c)
        children.append(c)
    parent = call("POST", f"{uid}/media", media_type="CAROUSEL", children=",".join(children), caption=caption)["id"]
    wait_ready(parent)
    pid = call("POST", f"{uid}/media_publish", creation_id=parent)["id"]
    link = call("GET", pid, fields="permalink").get("permalink")
    print(f"已發文：{link}")


if __name__ == "__main__":
    main()
