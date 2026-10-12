import sys, collections, datetime as dt
exec(open(__file__.replace("analisis_basis_data_lanjut.py","analisis_basis_data.py"),encoding="utf-8").read().split("T = tables")[0])
T=tables
prog=T["progress"]; units={u["id"]:u for u in T["units"]}
print("tahap teratas:", collections.Counter(p["tahap"] for p in prog).most_common(15))
print("jumlah nilai tahap unik:", len({p["tahap"] for p in prog}))
# updated_at batching
up=collections.Counter(p["updated_at"][:16] for p in prog if (ts(p["updated_at"])-ts(p["created_at"])).total_seconds()>60)
print("updated_at (menit) terbanyak utk progres yg diubah:", up.most_common(8))
print("created_at per bulan:", sorted(collections.Counter(p["created_at"][:7] for p in prog).items()))
# decreases ordered by created_at
byu=collections.defaultdict(list)
for p in prog: byu[p["unit_id"]].append(p)
dec=[];decsame=0
for ps in byu.values():
    ps.sort(key=lambda p: ts(p["created_at"]))
    for a,b in zip(ps,ps[1:]):
        if int(b["progress_percentage"])<int(a["progress_percentage"]):
            dec.append((a,b))
            if a["tahap"]==b["tahap"]: decsame+=1
print("penurunan urut created_at:",len(dec),"unit",len({a['unit_id'] for a,b in dec}),"| tahap sama:",decsame)
# unit progress vs max vs latest
mx=lt=0
for uid,ps in byu.items():
    u=int(units[uid]["progress_percentage"])
    if u==max(int(p["progress_percentage"]) for p in ps): mx+=1
    if u==int(max(ps,key=lambda p:ts(p["created_at"]))["progress_percentage"]): lt+=1
print("units.progress == max:",mx,"== terbaru(created):",lt,"dari",len(byu))
# dokumentasi duplikat lintas unit
docs=T["documentation"]
g=collections.defaultdict(list)
for d in docs:
    if d["nama_file"] and d["ukuran_bytes"]: g[(d["nama_file"],d["ukuran_bytes"])].append(d)
multi=[v for v in g.values() if len({d["unit_id"] for d in v})>1]
print("jenis berkas lintas unit:",collections.Counter(d["jenis"] for v in multi for d in v))
print("lintas unit & terkait progres:",sum(1 for v in multi for d in v if d["progress_id"]))
print("contoh pola nama (diringkas):",collections.Counter((v[0]["nama_file"].rsplit('.',1)[-1].lower(), len({d['unit_id'] for d in v})) for v in multi).most_common(8))
same_time=sum(1 for v in multi if len({d["created_at"][:13] for d in v})==1)
print("grup lintas unit diunggah dalam jam yang sama:",same_time,"dari",len(multi))
progset=[v for v in multi if any(d["progress_id"] for d in v)]
cross_proj=0
cl={c["id"]:c for c in T["clusters"]}
for v in progset:
    projs={cl[units[d["unit_id"]]["cluster_id"]]["project_id"] for d in v}
    if len(projs)>1: cross_proj+=1
print("grup lintas unit terkait progres:",len(progset),"| lintas proyek:",cross_proj)
# payments: delete-recreate detail
al=T["audit_logs"]
print("payment.updated kolom:",collections.Counter(str(json.loads(a["metadata"]).get("kolom")) for a in al if a["action"]=="payment.updated").most_common(5))
print("aktor email unik:",len({a["actor_email"] for a in al}),"| aktor per peran:",collections.Counter(a["actor_role"] for a in al))
print("audit per aktor (anon):",collections.Counter((a["actor_id"] or "-")[:8] for a in al).most_common(6))
