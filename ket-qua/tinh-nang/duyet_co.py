#!/usr/bin/env python3
"""Trang duyệt cờ cho lab Day 27: xem ảnh có cuboid chiếu lên, giữ quỹ lượt, ghi nhật ký.

    python ket-qua/tinh-nang/duyet_co.py        rồi mở http://127.0.0.1:8765

Đọc ket-qua/flags_*.csv; ghi checked/correct vào đúng tệp đó và thêm dòng vào audit_log.csv.
Dùng được với CVAT cũ (< 2.84, không tự chiếu cuboid): trang đọc data/sequence_0N và chiếu
bằng scripts/day27_geometry.py. Ảnh chỉ phục vụ trên 127.0.0.1 và chỉ sau khi lượt mở đã ghi.
"""
import argparse
import csv
import json
import math
import os
import re
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

ROOT = Path(__file__).resolve().parents[2]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))

BUDGET, PER_SEQ, PER_TRACK = 30, 10, 3
CAMS = ("cam01", "cam03", "cam05")
FLAG_FILES = [f"flags_{s}.csv" for s in ("01", "02", "03", "04", "holdout")]
FLAG_FIELDS = "seq,kind,cam,track_id,frame_from,frame_to,rule,value,checked,correct".split(",")
AUDIT_FIELDS = "seq,frame,track_id,cam,reviewer,reason,finding".split(",")


def read_csv(path):
    if not path.is_file():
        return []
    with path.open(newline="", encoding="utf-8-sig") as handle:
        return list(csv.DictReader(handle))


def write_csv(path, fields, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    os.replace(tmp, path)


def state(out):
    flags = []
    for name in FLAG_FILES:
        for index, row in enumerate(read_csv(out / name)):
            flags.append({**row, "file": name, "index": index})
    return {"flags": flags, "audit": read_csv(out / "audit_log.csv"),
            "limits": {"total": BUDGET, "seq": PER_SEQ, "track": PER_TRACK}, "cams": CAMS}


def take_view(out, seq, frame, track, cam, reviewer, reason, finding=""):
    """Ghi một lượt nếu (seq, frame, cam) chưa từng mở. Trả về (audit, dòng, là_lượt_mới)."""
    audit = read_csv(out / "audit_log.csv")
    for row in audit:
        if (row["seq"], row["frame"], row["cam"]) == (seq, frame, cam):
            return audit, row, False
    if len(audit) >= BUDGET:
        raise ValueError(f"hết quỹ {BUDGET} lượt")
    if sum(r["seq"] == seq for r in audit) >= PER_SEQ:
        raise ValueError(f"{seq} đã dùng đủ {PER_SEQ} lượt")
    if sum((r["seq"], r["track_id"]) == (seq, track) for r in audit) >= PER_TRACK:
        raise ValueError(f"{seq} track {track} đã dùng đủ {PER_TRACK} lượt")
    row = {"seq": seq, "frame": frame, "track_id": track, "cam": cam, "reviewer": reviewer,
           "reason": reason, "finding": finding}
    audit.append(row)
    write_csv(out / "audit_log.csv", AUDIT_FIELDS, audit)
    return audit, row, True


def sequence_dir(data, seq):
    if not re.fullmatch(r"sequence_\d\d", seq):
        raise ValueError("tên sequence không hợp lệ")
    return data / seq


def load_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def tracks_at(data, seq, frame):
    """Track có mặt ở frame và tốc độ trung vị (không đọc ảnh, không tốn lượt)."""
    frames = load_json(sequence_dir(data, seq) / "labels.json")["frames"]
    rows = {}
    for item in frames:
        for obj in item["objects"]:
            rows.setdefault(str(obj["track_id"]), []).append((item["frame"], item["timestamp"], obj))
    result = []
    for tid, track in rows.items():
        if not any(f == frame for f, _, _ in track):
            continue
        steps = sorted(math.hypot(b["x"] - a["x"], b["y"] - a["y"]) / max(tb - ta, 1e-6)
                       for (fa, ta, a), (fb, tb, b) in zip(track, track[1:]) if fb == fa + 1)
        result.append({"id": tid, "speed": round(steps[len(steps) // 2], 1) if steps else 0.0})
    return sorted(result, key=lambda t: t["speed"])


def projection(data, seq, frame, cam):
    """Cạnh của mọi cuboid trong frame, chiếu lên ảnh của cam (tọa độ pixel)."""
    from day27_geometry import cuboid_corners, project_points, velo_to_cam

    folder = sequence_dir(data, seq)
    calib = load_json(folder / "calib_log.json")
    extrinsic = velo_to_cam(calib["cam_to_velo_by_frame"][cam][frame])
    labels = next(f for f in load_json(folder / "labels.json")["frames"] if f["frame"] == frame)
    width, height = calib["image_size"]
    boxes = []
    for obj in labels["objects"]:
        pix, front = project_points(cuboid_corners(obj), calib["intrinsic"][cam], extrinsic)
        if not front.all():
            continue
        (x0, y0), (x1, y1) = pix.min(0), pix.max(0)
        if x1 < 0 or y1 < 0 or x0 > width or y0 > height:
            continue
        # Góc i và j nối nhau khi chỉ khác một trục (bit 4 = x, 2 = y, 1 = z).
        edges = [[*pix[i].tolist(), *pix[i | bit].tolist()] for i in range(8) for bit in (1, 2, 4) if not i & bit]
        boxes.append({"id": str(obj["track_id"]), "edges": edges, "at": [float(x0), float(y0)]})
    return {"size": [width, height], "boxes": boxes}


def image_path(data, seq, frame, cam):
    return sequence_dir(data, seq) / "cameras" / cam / f"{frame:06d}.jpg"


def open_view(out, data, body):
    """Ghi lượt trước, rồi mới trả hình chiếu; ảnh chỉ tải được khi đã có dòng nhật ký."""
    seq, cam = str(body.get("seq", "")), body.get("cam_seen")
    track, reviewer = str(body.get("track_id_seen", "")).strip(), str(body.get("reviewer", "")).strip()
    frame = int(body["frame"])
    if cam not in CAMS or not track or not reviewer:
        raise ValueError("cần đủ frame, track, camera và người xem")
    if not image_path(data, seq, frame, cam).is_file():
        raise ValueError(f"không thấy ảnh {seq}/{cam}/{frame:06d}.jpg trong {data}")
    view = projection(data, seq, frame, cam)
    new = take_view(out, seq, str(frame), track, cam, reviewer, str(body.get("reason", "")))[2]
    return {**view, "new_view": new}


def record(out, body):
    """Ghi một lần xác nhận cờ. Lượt chỉ tính khi (seq, frame, cam) chưa từng mở."""
    name = body.get("file")
    if name not in FLAG_FILES:
        raise ValueError("tệp cờ không hợp lệ")
    flags = read_csv(out / name)
    index = int(body["index"])
    if not 0 <= index < len(flags):
        raise ValueError("không tìm thấy cờ, hãy tải lại trang")
    target = flags[index]
    if any(target.get(k, "") != body.get(k, "") for k in ("seq", "rule", "track_id", "frame_from")):
        raise ValueError("tệp cờ đã thay đổi, hãy tải lại trang")

    values = {k: str(body.get(k, "")).strip() for k in ("frame", "track_id_seen", "cam_seen", "reviewer", "finding")}
    if not all(values.values()):
        raise ValueError("cần đủ frame, track, camera, người xem và phát hiện")
    if values["cam_seen"] not in CAMS:
        raise ValueError("camera không hợp lệ")
    if body.get("correct") not in ("yes", "no"):
        raise ValueError("chọn cờ đúng hay sai")
    frame = str(int(values["frame"]))

    audit, row, new = take_view(out, target["seq"], frame, values["track_id_seen"], values["cam_seen"],
                                values["reviewer"], f"{target['rule']} {target['value']}".strip(), values["finding"])
    if not row["finding"].strip():
        row["finding"] = values["finding"]
        write_csv(out / "audit_log.csv", AUDIT_FIELDS, audit)

    target["checked"], target["correct"] = "yes", body["correct"]
    write_csv(out / name, FLAG_FIELDS, flags)
    return {"new_view": new}


PAGE = """<!doctype html><html lang="vi"><meta charset="utf-8"><title>Duyệt cờ Day 27</title>
<style>
:root{color-scheme:light dark}body{font:14px system-ui,sans-serif;margin:16px}
table{border-collapse:collapse;width:100%;margin:8px 0}td,th{border:1px solid #8886;padding:4px 8px;text-align:left}
input,select,button{font:inherit;padding:3px}.done{opacity:.55}.warn{color:#d9480f;font-weight:600}
#form{border-top:2px solid #888;padding:8px 0}
#form label{margin-right:10px}.jobs input{width:300px;margin:2px 8px 2px 4px}
#view svg{width:100%;height:auto;display:block;cursor:zoom-in}#view.big svg{width:1920px;cursor:zoom-out}#view{overflow:auto}
#view line{stroke:#22d3ee;stroke-width:2}#view line.sel{stroke:#facc15;stroke-width:3}#view text{fill:#facc15;font:20px sans-serif}
</style>
<h2>Duyệt cờ · Day 27</h2>
<p id="budget"></p>
<details class="jobs" open><summary>Link job CVAT của từng sequence (mở job rồi dán URL, dạng .../tasks/1/jobs/1)</summary><div id="jobs"></div></details>
<p>Người xem <select id="reviewer"><option>P1<option>P2<option>P3<option>P4<option>P5</select>
<label><input type="checkbox" id="hide"> Ẩn cờ đã xem</label></p>
<table><thead><tr><th>Seq<th>Luật<th>Camera<th>Track<th>Frame<th>Số đo<th>Đã xem<th></tr></thead><tbody id="rows"></tbody></table>
<div id="form" hidden></div>
<div id="view"></div>
<h3>Đúng / đã xem (chép vào check_report.md)</h3><table id="precision"></table>
<script>
let S, current;
const $ = id => document.getElementById(id);
const el = (tag, props = {}, ...kids) => { const n = Object.assign(document.createElement(tag), props); n.append(...kids); return n; };
const jobKey = seq => "d27-job-" + seq;
async function load(){ S = await (await fetch("/api/state")).json(); draw(); }
const used = f => S.audit.filter(f).length;
function draw(){
  const seqs = [...new Set(S.flags.map(f => f.seq))].sort();
  const L = S.limits;
  $("budget").textContent = `Quỹ: ${S.audit.length}/${L.total} lượt · ` + seqs.map(s => `${s}: ${used(r => r.seq === s)}/${L.seq}`).join(" · ");
  $("budget").className = S.audit.length >= L.total - 5 ? "warn" : "";
  $("jobs").replaceChildren(...seqs.map(s => el("div", {}, s, el("input", {
    value: localStorage.getItem(jobKey(s)) || "", placeholder: "http://localhost:8080/tasks/…/jobs/…",
    onchange: e => { localStorage.setItem(jobKey(s), e.target.value.trim()); if (current) open_(current); }}))));
  // Luật còn thiếu mẫu (<3 cờ đã xem) xếp trước.
  const seenByRule = {};
  S.flags.forEach(f => seenByRule[f.rule] = (seenByRule[f.rule] || 0) + (f.checked === "yes"));
  const list = [...S.flags].sort((a, b) => (a.checked === "yes") - (b.checked === "yes")
    || Math.min(seenByRule[a.rule], 3) - Math.min(seenByRule[b.rule], 3));
  $("rows").replaceChildren(...list.filter(f => !($("hide").checked && f.checked === "yes")).map(f =>
    el("tr", {className: f.checked === "yes" ? "done" : ""},
      ...[f.seq, f.rule, f.cam || "-", f.track_id || "-", `${f.frame_from}–${f.frame_to}`, f.value,
          f.checked === "yes" ? (f.correct === "yes" ? "đúng" : "sai") : ""].map(t => el("td", {}, t)),
      el("td", {}, el("button", {textContent: "Xem", onclick: () => open_(f)})))));
  const rules = [...new Set(S.flags.map(f => f.rule))].sort();
  $("precision").replaceChildren(el("tr", {}, ...["Luật","Cờ báo","Đã xem","Đúng","Sai","Đúng/đã xem"].map(t => el("th", {}, t))),
    ...rules.map(r => { const all = S.flags.filter(f => f.rule === r), seen = all.filter(f => f.checked === "yes"),
      ok = seen.filter(f => f.correct === "yes").length;
      return el("tr", {}, ...[r, all.length, seen.length, ok, seen.length - ok, `${ok}/${seen.length}`].map(t => el("td", {}, String(t)))); }));
}
function open_(f){
  current = f;
  const frame = el("input", {type: "number", min: f.frame_from, max: f.frame_to, value: f.frame_from, style: "width:60px"});
  const cam = el("select", {}, ...S.cams.map(c => el("option", {textContent: c})));
  cam.value = f.cam || S.cams[0];
  const track = el("input", {value: f.track_id, style: "width:70px", placeholder: "track"});
  const finding = el("input", {style: "width:45%", placeholder: "Thấy gì? (vd: hộp lệch trái ở cả xe đỗ)"});
  const link = el("a", {target: "cvat", textContent: "Mở frame trong CVAT"});
  const note = el("span");
  const update = () => {
    const job = localStorage.getItem(jobKey(f.seq));
    if (job) { const u = new URL(job); u.searchParams.set("frame", frame.value); link.href = u; link.textContent = "Mở frame trong CVAT"; }
    else { link.removeAttribute("href"); link.textContent = `(dán link job ${f.seq} ở trên để mở)`; }
    const seen = S.audit.some(r => r.seq === f.seq && r.frame === String(+frame.value) && r.cam === cam.value);
    const n = used(r => r.seq === f.seq && r.track_id === track.value.trim());
    note.textContent = seen ? "Đã mở trước đó: không tốn thêm lượt." : `Tốn 1 lượt. Track này: ${n}/${S.limits.track}.`;
    note.className = !seen && (n >= S.limits.track || used(r => r.seq === f.seq) >= S.limits.seq || S.audit.length >= S.limits.total) ? "warn" : "";
  };
  frame.oninput = cam.onchange = track.oninput = update;
  const save = correct => async () => {
    const res = await fetch("/api/record", {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({file: f.file, index: f.index, seq: f.seq, rule: f.rule, track_id: f.track_id, frame_from: f.frame_from,
        frame: frame.value, cam_seen: cam.value, track_id_seen: track.value, reviewer: $("reviewer").value,
        finding: finding.value, correct})});
    const out = await res.json();
    if (!res.ok) { alert(out.error); return; }
    $("form").hidden = true; $("view").replaceChildren(); current = null; load();
  };
  $("view").replaceChildren();
  const list = el("datalist", {id: "tracks"});
  track.setAttribute("list", "tracks");
  const loadTracks = async () => {
    const res = await fetch(`/api/tracks?seq=${f.seq}&frame=${+frame.value}`);
    if (res.ok) list.replaceChildren(...(await res.json()).map(t =>
      el("option", {value: t.id, label: `${t.speed > 1 ? "xe chạy" : "xe đỗ"} ${t.speed} m/s`})));
  };
  frame.addEventListener("change", loadTracks);
  loadTracks();
  const show = el("button", {textContent: "Xem ảnh có cuboid", onclick: async () => {
    const res = await fetch("/api/open", {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify({seq: f.seq, frame: frame.value, cam_seen: cam.value, track_id_seen: track.value,
        reviewer: $("reviewer").value, reason: `${f.rule} ${f.value}`})});
    const out = await res.json();
    if (!res.ok) { alert(out.error); return; }
    draw_view(out, f.seq, +frame.value, cam.value, track.value.trim());
    await load(); update();
  }});
  $("form").hidden = false;
  $("form").replaceChildren(el("p", {}, el("b", {}, `${f.seq} · ${f.rule} · ${f.value}`), " · ", link, " · ", note),
    el("label", {}, "Frame ", frame), el("label", {}, "Camera ", cam), el("label", {}, "Track ", track), show, " ", list, finding, " ",
    el("button", {textContent: "Cờ ĐÚNG", onclick: save("yes")}), " ", el("button", {textContent: "Cờ SAI", onclick: save("no")}));
  update();
}
const svg = (tag, attrs) => { const n = document.createElementNS("http://www.w3.org/2000/svg", tag);
  Object.entries(attrs).forEach(([k, v]) => n.setAttribute(k, v)); return n; };
function draw_view(data, seq, frame, cam, selected){
  const [w, h] = data.size;
  const root = svg("svg", {viewBox: `0 0 ${w} ${h}`});
  root.append(svg("image", {href: `/img?seq=${seq}&frame=${frame}&cam=${cam}`, width: w, height: h}));
  data.boxes.forEach(b => {
    b.edges.forEach(([x1, y1, x2, y2]) => root.append(svg("line", {x1, y1, x2, y2, class: b.id === selected ? "sel" : ""})));
    const label = svg("text", {x: b.at[0], y: b.at[1] - 4}); label.textContent = b.id; root.append(label);
  });
  root.onclick = () => $("view").classList.toggle("big");
  $("view").replaceChildren(el("p", {}, `${seq} · frame ${frame} · ${cam} (bấm ảnh để phóng to)`), root);
}
$("hide").onchange = draw;
$("reviewer").value = localStorage.getItem("d27-reviewer") || "P1";
$("reviewer").onchange = e => localStorage.setItem("d27-reviewer", e.target.value);
load();
</script></html>"""


def make_handler(out, data_dir, port):
    hosts = {f"127.0.0.1:{port}", f"localhost:{port}"}

    class Handler(BaseHTTPRequestHandler):
        def send(self, code, body, kind="application/json"):
            data = body if isinstance(body, bytes) else (body if isinstance(body, str) else json.dumps(body)).encode()
            self.send_response(code)
            self.send_header("Content-Type", f"{kind}; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if self.headers.get("Host") not in hosts:
                return self.send(403, {"error": "forbidden"})
            if self.path == "/":
                return self.send(200, PAGE, "text/html")
            if self.path == "/api/state":
                return self.send(200, state(out))
            url = urlsplit(self.path)
            query = {k: v[0] for k, v in parse_qs(url.query).items()}
            try:
                if url.path == "/api/tracks":
                    return self.send(200, tracks_at(data_dir, query["seq"], int(query["frame"])))
                if url.path == "/img":
                    seq, frame, cam = query["seq"], int(query["frame"]), query["cam"]
                    opened = any((r["seq"], r["frame"], r["cam"]) == (seq, str(frame), cam)
                                 for r in read_csv(out / "audit_log.csv"))
                    if not opened or cam not in CAMS:
                        return self.send(403, {"error": "lượt này chưa được ghi"})
                    return self.send(200, image_path(data_dir, seq, frame, cam).read_bytes(), "image/jpeg")
            except (ValueError, KeyError, OSError) as exc:
                return self.send(400, {"error": str(exc)})
            self.send(404, {"error": "not found"})

        def do_POST(self):
            # Chỉ nhận JSON từ chính trang này, để trang web khác không ghi được vào nhật ký.
            if (self.headers.get("Host") not in hosts or self.path not in ("/api/record", "/api/open")
                    or self.headers.get("Content-Type") != "application/json"):
                return self.send(403, {"error": "forbidden"})
            try:
                body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                self.send(200, record(out, body) if self.path == "/api/record" else open_view(out, data_dir, body))
            except (ValueError, KeyError, IndexError, StopIteration, OSError, ImportError) as exc:
                self.send(400, {"error": str(exc)})

        def log_message(self, *args):
            pass

    return Handler


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=Path(__file__).resolve().parents[1], type=Path, help="thư mục ket-qua")
    parser.add_argument("--data", default=ROOT / "data", type=Path, help="thư mục chứa sequence_0N")
    parser.add_argument("--port", default=8765, type=int)
    args = parser.parse_args()
    print(f"Mở http://127.0.0.1:{args.port}  (Ctrl+C để dừng)")
    # Máy chủ một luồng xử lý lần lượt, nên hai lần ghi không chen nhau.
    HTTPServer(("127.0.0.1", args.port), make_handler(args.out, args.data, args.port)).serve_forever()


if __name__ == "__main__":
    main()
