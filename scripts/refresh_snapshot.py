#!/usr/bin/env python3
"""刷新 data/repos-snapshot.json 中的仓库元数据（star / fork / 许可证 / 更新时间）。

数据源：GitHub REST API https://api.github.com/repos/{owner}/{repo}
匿名访问限额 60 次/小时；设置 GITHUB_TOKEN 环境变量后可到 5000 次/小时。
失败项保留旧值，避免网络抖动清空快照。
"""
import os
import json
import datetime
import urllib.request
import urllib.error

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SNAPSHOT = os.path.join(BASE, "data", "repos-snapshot.json")
API = "https://api.github.com/repos/{}"


def fetch(full_name, token):
    headers = {
        "User-Agent": "qwl-ppt-archive-refresh",
        "Accept": "application/vnd.github+json",
    }
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(API.format(full_name), headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def main():
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    with open(SNAPSHOT, encoding="utf-8") as f:
        snap = json.load(f)

    old = {it["full_name"]: it for it in snap["items"]}
    refreshed = []
    for name in old:
        try:
            d = fetch(name, token)
            item = dict(old[name])
            item.update({
                "stars": d["stargazers_count"],
                "forks": d["forks_count"],
                "license": ((d.get("license") or {}).get("spdx_id")
                            if d.get("license") else None),
                "language": d.get("language"),
                "topics": d.get("topics", [])[:8],
                "pushed_at": d["pushed_at"],
                "size_kb": d.get("size"),
            })
            refreshed.append(item)
            print("OK  ", name, item["stars"])
        except Exception as exc:
            refreshed.append(old[name])
            print("KEEP", name, "reason:", exc)

    refreshed.sort(key=lambda x: -x["stars"])
    snap["items"] = refreshed
    snap["generated_at"] = datetime.datetime.now().isoformat(timespec="seconds")
    with open(SNAPSHOT, "w", encoding="utf-8") as f:
        json.dump(snap, f, ensure_ascii=False, indent=2)
    print("saved", SNAPSHOT, "count", len(refreshed))


if __name__ == "__main__":
    main()
