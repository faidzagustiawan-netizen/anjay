"""Analisis agregat salinan basis data 29 Agustus 2026. Hanya mencetak jumlah, tanpa data pribadi."""
import sys, json, collections, datetime as dt

path = sys.argv[1]
tables = {}
cur = None
with open(path, encoding="utf-8") as f:
    for line in f:
        if line.startswith("COPY public."):
            name = line.split()[1].split(".")[1]
            cols = line[line.index("(") + 1 : line.index(")")].split(", ")
            cur = (name, cols)
            tables[name] = []
            continue
        if cur:
            if line.startswith("\\."):
                cur = None
                continue
            vals = [None if v == "\\N" else v for v in line.rstrip("\n").split("\t")]
            tables[cur[0]].append(dict(zip(cur[1], vals)))


def ts(s):
    if s is None:
        return None
    s = s.replace(" ", "T", 1)
    if s[-3] in "+-" and ":" not in s[-3:]:
        s += ":00"
    try:
        d = dt.datetime.fromisoformat(s)
    except ValueError:
        d = dt.datetime.fromisoformat(s[:19])
    if d.tzinfo is None:
        d = d.replace(tzinfo=dt.timezone.utc)
    return d


T = tables
print("Jumlah baris:", {k: len(v) for k, v in T.items()})

users = {u["id"]: u for u in T["users"]}
print("\n== Peran pengguna ==")
print(collections.Counter(u["role"] for u in T["users"]))
staff = [u for u in T["users"] if u["role"] not in ("customer",)]
print("Akun non-pembeli per peran per perusahaan:",
      collections.Counter((u["role"], (u["company_id"] or "-")[:8]) for u in staff))

# ---------- Progres ----------
prog = T["progress"]
units = {u["id"]: u for u in T["units"]}
print("\n== Progres ==", len(prog))
edited = [p for p in prog if (ts(p["updated_at"]) - ts(p["created_at"])).total_seconds() > 60]
print("Progres diubah >1 menit setelah dibuat:", len(edited))
lags = sorted((ts(p["updated_at"]) - ts(p["created_at"])).total_seconds() / 3600 for p in edited)
if lags:
    print("  selang ubah (jam): min %.1f, median %.1f, maks %.1f" % (lags[0], lags[len(lags)//2], lags[-1]))
print("Pembuat progres:", collections.Counter((users.get(p["created_by"], {}).get("role"), (p["created_by"] or "-")[:8]) for p in prog))

byunit = collections.defaultdict(list)
for p in prog:
    byunit[p["unit_id"]].append(p)
dec = []
same_day = 0
for uid, ps in byunit.items():
    ps.sort(key=lambda p: (p["tanggal_update"], ts(p["created_at"])))
    for a, b in zip(ps, ps[1:]):
        if int(b["progress_percentage"]) < int(a["progress_percentage"]):
            dec.append((a, b))
    days = collections.Counter(p["tanggal_update"] for p in ps)
    same_day += sum(1 for d, c in days.items() if c > 1)
print("Unit berprogres:", len(byunit))
print("Penurunan persentase antar-catatan berurutan:", len(dec), "pada", len({a['unit_id'] for a, b in dec}), "unit")
if dec:
    print("  besar penurunan (poin):", sorted(int(a["progress_percentage"]) - int(b["progress_percentage"]) for a, b in dec))
print("Pasangan unit-tanggal dengan >1 catatan progres:", same_day)

# urutan created_at vs tanggal_update
backdated = [p for p in prog if p["tanggal_update"] and ts(p["created_at"]).date() > dt.date.fromisoformat(p["tanggal_update"]) + dt.timedelta(days=7)]
future = [p for p in prog if p["tanggal_update"] and dt.date.fromisoformat(p["tanggal_update"]) > ts(p["created_at"]).date() + dt.timedelta(days=1)]
print("tanggal_update >7 hari sebelum dibuat:", len(backdated), "| tanggal_update di masa depan:", len(future))

# unit progress vs latest record
mism = 0
for uid, ps in byunit.items():
    last = max(ps, key=lambda p: (p["tanggal_update"], ts(p["created_at"])))
    u = units.get(uid)
    if u and int(u["progress_percentage"]) != int(last["progress_percentage"]):
        mism += 1
print("Unit yang persentase di tabel units != catatan progres terakhir:", mism)
st = collections.Counter()
for u in T["units"]:
    pc = int(u["progress_percentage"])
    s = u["status_pembangunan"]
    if pc == 100 and s != "selesai": st["100% tapi belum selesai"] += 1
    if pc < 100 and s == "selesai": st["selesai tapi <100%"] += 1
    if pc > 0 and s == "belum_mulai": st[">0% tapi belum_mulai"] += 1
print("Inkonsistensi status unit:", dict(st))

# ---------- Dokumentasi ----------
docs = T["documentation"]
pid = {p["id"]: p for p in prog}
print("\n== Dokumentasi ==", len(docs))
nolink = sum(1 for d in docs if d["progress_id"] is None)
orphan = [d for d in docs if d["progress_id"] and d["progress_id"] not in pid]
wrongunit = [d for d in docs if d["progress_id"] in pid and pid[d["progress_id"]]["unit_id"] != d["unit_id"]]
print("Tanpa progress_id:", nolink, "| progress_id menunjuk progres yang sudah tidak ada:", len(orphan),
      "| unit foto != unit progresnya:", len(wrongunit))
dup = collections.Counter((d["unit_id"], d["nama_file"], d["ukuran_bytes"]) for d in docs if d["nama_file"])
print("File sama (nama+ukuran) diunggah ulang pada unit sama:", sum(c - 1 for c in dup.values() if c > 1))
dupx = collections.defaultdict(set)
for d in docs:
    if d["nama_file"] and d["ukuran_bytes"]:
        dupx[(d["nama_file"], d["ukuran_bytes"])].add(d["unit_id"])
print("File sama (nama+ukuran) dipakai di >1 unit:", sum(1 for s in dupx.values() if len(s) > 1),
      "berkas, total unit terlibat", sum(len(s) for s in dupx.values() if len(s) > 1))

# ---------- Pembayaran ----------
pay = T["payment_history"]
asg = {a["id"]: a for a in T["property_assignments"]}
print("\n== Pembayaran ==", len(pay))
s = collections.defaultdict(float)
for p in pay:
    s[p["assignment_id"]] += float(p["jumlah_bayar"])
mm = [a for a in T["property_assignments"] if abs(float(a["total_dibayar"]) - s.get(a["id"], 0.0)) > 1]
print("Kepemilikan dengan total_dibayar != jumlah riwayat bayar:", len(mm), "dari", len(asg))
dupp = collections.Counter((p["assignment_id"], p["jumlah_bayar"], p["tanggal_bayar"]) for p in pay)
print("Pembayaran kembar (kepemilikan, nominal, tanggal sama):", sum(c - 1 for c in dupp.values() if c > 1))
print("is_auto_inject:", collections.Counter(p["is_auto_inject"] for p in pay))

# ---------- Audit log ----------
al = T["audit_logs"]
print("\n== Audit log ==", len(al))
print("aksi x entitas:", collections.Counter((a["action"], a["entity"]) for a in al))
print("peran pelaku:", collections.Counter(a["actor_role"] for a in al))
dates = sorted(ts(a["created_at"]) for a in al)
print("rentang:", dates[0].date(), "s.d.", dates[-1].date())
keys = collections.Counter()
for a in al:
    try:
        m = json.loads(a["metadata"] or "{}")
    except Exception:
        m = {}
    keys.update(m.keys() if isinstance(m, dict) else ["<non-dict>"])
print("kunci metadata:", keys.most_common(20))

dels = [a for a in al if a["entity"] in ("payment", "payment_history", "payments") and "delete" in a["action"].lower()]
print("Penghapusan pembayaran tercatat:", len(dels))
reentry = 0
amt_known = 0
creates = [a for a in al if a["entity"] in ("payment", "payment_history", "payments") and "create" in a["action"].lower()]
for d in dels:
    try:
        m = json.loads(d["metadata"] or "{}")
    except Exception:
        m = {}
    amt = m.get("jumlah_bayar") or m.get("amount") or (m.get("before") or {}).get("jumlah_bayar") if isinstance(m, dict) else None
    aid = m.get("assignment_id") or (m.get("before") or {}).get("assignment_id") if isinstance(m, dict) else None
    if amt is not None:
        amt_known += 1
    t0 = ts(d["created_at"])
    for c in creates:
        t1 = ts(c["created_at"])
        if 0 <= (t1 - t0).total_seconds() <= 3600:
            try:
                mc = json.loads(c["metadata"] or "{}")
            except Exception:
                mc = {}
            if isinstance(mc, dict) and aid and (mc.get("assignment_id") == aid):
                reentry += 1
                break
print("  metadata memuat nominal:", amt_known, "| dibuat ulang untuk kepemilikan sama <=1 jam:", reentry)

# hapus cepat: dibuat lalu dihapus <=1 hari (salah input)
created_at_by_id = {a["entity_id"]: ts(a["created_at"]) for a in creates}
quick = [d for d in dels if d["entity_id"] in created_at_by_id and (ts(d["created_at"]) - created_at_by_id[d["entity_id"]]).total_seconds() <= 86400]
print("  dihapus <=1 hari setelah dibuat (pembuatan tercatat):", len(quick))

# ---------- WhatsApp setelah progres yang kemudian diubah/turun ----------
wa = T["whatsapp_logs"]
print("\n== WhatsApp ==", len(wa), collections.Counter(w["template_name"] for w in wa).most_common(8))
print("status:", collections.Counter(w["status"] for w in wa))
