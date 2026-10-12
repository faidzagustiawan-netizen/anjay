import sys, json, collections
exec(open(__file__.replace("analisis_pasangan_pembayaran.py","analisis_basis_data.py"),encoding="utf-8").read().split("T = tables")[0])
al=tables["audit_logs"]; pays={p["id"]:p for p in tables["payment_history"]}
md=lambda a: json.loads(a["metadata"] or "{}")
cr={a["entity_id"]:a for a in al if a["action"]=="payment.created"}
dl=[a for a in al if a["action"]=="payment.deleted"]
res=collections.Counter(); diffs=[]
for d in dl:
    c=cr.get(d["entity_id"])
    if not c: res["pembuatan tidak tercatat (dibuat sebelum audit)"]+=1; continue
    amt=float(md(c)["jumlah_bayar"]); aid=md(d)["assignment_id"]; t0=ts(d["created_at"])
    rep=[a for a in al if a["action"]=="payment.created" and md(a).get("assignment_id")==aid and 0<=(ts(a["created_at"])-t0).total_seconds()<=86400]
    if not rep: res["tanpa pengganti <=24 jam"]+=1; continue
    r=min(rep,key=lambda a: ts(a["created_at"])); ramt=float(md(r)["jumlah_bayar"])
    same_actor = r["actor_id"]==d["actor_id"]
    if ramt==amt: res["pengganti nominal SAMA"]+=1
    else: res["pengganti nominal BEDA"]+=1; diffs.append(round(ramt/amt,3) if amt else None)
    res["pelaku hapus = pelaku input ulang" if same_actor else "pelaku berbeda"]+=1
print(dict(res)); print("rasio nominal pengganti/terhapus (yang beda):",sorted(diffs))
# apakah pembayaran pengganti masih ada
