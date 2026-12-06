#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Task claim / lock helper for AI-STUDIO.

Commands:
  claim <task-id> <agent-id> <hours> [scope paths...]
  release <task-id> <agent-id>
  list
"""
import json
import os
import sys
import time

ROOT = "D:/AI-Studio"
CLAIMS = os.path.join(ROOT, ".claims")


def load(task_id):
    p = os.path.join(CLAIMS, task_id + ".json")
    if not os.path.exists(p):
        return None, p
    with open(p, encoding="utf-8") as fh:
        return json.load(fh), p


def active(data):
    if not data or data.get("status") == "done":
        return False
    return data.get("expires_at", 0) > time.time()


def main():
    os.makedirs(CLAIMS, exist_ok=True)
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    cmd = sys.argv[1]
    if cmd == "list":
        rows = []
        for fn in sorted(os.listdir(CLAIMS)):
            if not fn.endswith(".json"):
                continue
            data, _ = load(fn[:-5])
            rows.append({"task": fn[:-5], "agent": data.get("agent_id"),
                         "status": data.get("status"),
                         "active": active(data)})
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    if cmd == "claim" and len(sys.argv) >= 5:
        task_id, agent_id, hours = sys.argv[2], sys.argv[3], float(sys.argv[4])
        scope = sys.argv[5:]
        now = time.time()
        payload = {"task_id": task_id, "agent_id": agent_id,
                   "claimed_at": now, "expires_at": now + hours * 3600,
                   "scope": scope, "status": "in_progress"}
        path = os.path.join(CLAIMS, task_id + ".json")
        mutex = path + ".mutex"
        try:
            fd = os.open(mutex, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
        except FileExistsError:
            print(json.dumps({"ok": False, "reason": "claim mutex busy"}, ensure_ascii=False))
            return 1
        try:
            data, path = load(task_id)
            if active(data) and data.get("agent_id") != agent_id:
                print(json.dumps({"ok": False, "reason": "already claimed",
                                  "holder": data["agent_id"]}, ensure_ascii=False))
                return 1
            with open(path, "w", encoding="utf-8") as fh:
                json.dump(payload, fh, ensure_ascii=False, indent=2)
        finally:
            os.close(fd)
            os.remove(mutex)
        print(json.dumps({"ok": True, "task_id": task_id, "agent_id": agent_id},
                         ensure_ascii=False))
        return 0
    if cmd == "release" and len(sys.argv) >= 4:
        task_id, agent_id = sys.argv[2], sys.argv[3]
        data, path = load(task_id)
        if not data or data.get("agent_id") != agent_id:
            print(json.dumps({"ok": False, "reason": "not holder"}, ensure_ascii=False))
            return 1
        data["status"] = "done"
        data["released_at"] = time.time()
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(data, fh, ensure_ascii=False, indent=2)
        print(json.dumps({"ok": True, "task_id": task_id}, ensure_ascii=False))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main())
