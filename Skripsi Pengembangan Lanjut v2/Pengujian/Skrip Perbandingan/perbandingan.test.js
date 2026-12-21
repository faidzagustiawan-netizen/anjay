// Analisis perbandingan (subbab 3.8 dan 6.4): sistem lama (tag baseline-existing)
// dan sistem baru (cabang skripsi-v2) dijalankan dengan skenario yang sama.
//
// Dijalankan oleh jalankan.sh: setiap bagian memakai basis data yang baru dibuat dari
// salinan 12 Oktober 2026, jadi kondisi awal kedua versi selalu sama.
//   VERSI  = lama | baru
//   BAGIAN = S1 | S2 | S3 | S4 | PA | CA
//
// Sistem lama: tim teknis dan CS memakai satu akun admin bersama (Admin 01, Perusahaan A).
// Sistem baru: setiap peran memakai akun perorangan. Berkas unggahan memakai penyimpanan
// tiruan karena R2 tidak aktif di lingkungan uji.
import { afterAll, beforeAll, expect, it, vi } from 'vitest';
import crypto from 'crypto';
import fs from 'fs';
import { sql } from 'drizzle-orm';

vi.mock('../src/shared/utils/storage.js', () => ({
  uploadFileToR2: async (_b, name) => {
    const fileKey = `uji/${crypto.randomUUID()}-${name}`;
    return { fileKey, fileUrl: `https://uji.lokal/${fileKey}`, fileName: name };
  },
  deleteFileFromR2: async () => {},
  rotateFileInR2: async (k) => ({ newFileKey: k, newFileUrl: `https://uji.lokal/${k}` }),
}));

const { buildApp } = await import('../src/app.js');
const { db } = await import('../src/config/database.js');

const VERSI = process.env.VERSI;
const BAGIAN = process.env.BAGIAN;
const LAMA = VERSI === 'lama';
const KEPEMILIKAN = '8b0811c9-5422-43c5-a3e1-02eca052c644';

let app, mulai;
const akun = {};
const tok = {};
const aksi = [];      // setiap aksi tulis, hapus, dan pulihkan yang berhasil dijalankan
const hapusan = [];   // setiap penghapusan yang berhasil dan hasil pemulihannya
const catatan = [];   // langkah tertulis beserta hasilnya
const keluaran = {};

const satu = async (q) => (await db.execute(q))[0];
const ip = () => `10.${crypto.randomInt(256)}.${crypto.randomInt(256)}.${crypto.randomInt(1, 255)}`;
const panggil = (siapa, method, url, payload, headers) =>
  app.inject({ method, url: `/api/v1${url}`, cookies: { accessToken: tok[siapa] }, payload, headers, remoteAddress: ip() });
const tulis = (teks) => { catatan.push(teks); console.log(`[${VERSI} ${BAGIAN}] ${teks}`); };

// Catatan log milik satu aksi, dari tabel log masing-masing versi.
const ENTITAS_LAMA = { payment_history: 'payment', property_assignments: 'assignment', projects: 'project', clusters: 'cluster', units: 'unit', users: 'user' };
const logAksi = async (tabel, operasi, rowId, sejak) => {
  if (LAMA) {
    const e = ENTITAS_LAMA[tabel] ?? tabel;
    return satu(sql`SELECT * FROM audit_logs WHERE created_at >= ${sejak} AND entity = ${e} AND entity_id::text = ${String(rowId)} ORDER BY created_at DESC LIMIT 1`);
  }
  return satu(sql`SELECT * FROM activity_logs WHERE created_at >= ${sejak} AND tabel = ${tabel} AND operasi = ${operasi} AND row_id = ${String(rowId)} ORDER BY id DESC LIMIT 1`);
};
const sekarang = async () => (await satu(sql`SELECT clock_timestamp()::text AS t`)).t;

/** Jalankan satu aksi; bila berhasil, periksa identitas pelaku pada catatan log. */
const lakukan = async (peran, operasi, tabel, rowId, [method, url, body, headers], ket) => {
  const t = await sekarang();
  const res = await panggil(peran, method, url, body, headers);
  const ok = res.statusCode < 300;
  if (!ok) { tulis(`${ket}: DITOLAK (kode ${res.statusCode})`); return { ok, res }; }
  const id = rowId ?? (await satu(sql`SELECT id FROM ${sql.identifier(tabel)} ORDER BY created_at DESC LIMIT 1`)).id;
  const log = await logAksi(tabel, operasi, id, t);
  const perorangan = !!log && log.actor_id === akun[peran].id && akun[peran].perorangan;
  aksi.push({ ket, operasi, tabel, tercatat: !!log, pelaku: log?.actor_id ? akun[peran].nama : null, perorangan });
  tulis(`${ket}: berhasil (kode ${res.statusCode}); catatan log ${log ? `ada, pelaku ${akun[peran].nama}${akun[peran].perorangan ? '' : ' (akun bersama)'}` : 'TIDAK ADA'}`);
  return { ok, res, id, log };
};

const baris = async (tabel, id) => (await satu(sql`SELECT to_jsonb(t) AS j FROM ${sql.identifier(tabel)} t WHERE id = ${id}::uuid`))?.j ?? null;
const total = async () => Number((await satu(sql`SELECT total_dibayar AS n FROM property_assignments WHERE id = ${KEPEMILIKAN}::uuid`)).n);
const sama = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const tanpaWaktu = ({ updated_at: _w, ...r }) => r;

/** Pemulihan data terhapus menurut kemampuan setiap versi; hasil dibandingkan dengan data semula. */
const pulihkan = async (peran, potret, ket) => {
  const [utama] = potret;
  if (LAMA) {
    tulis(`${ket}: sistem lama tidak menyediakan pemulihan; data ${(await baris(utama.tabel, utama.id)) ? 'masih ada' : 'hilang permanen'}`);
    hapusan.push({ ket, dapatDipulihkan: false });
    return false;
  }
  expect((await panggil(peran, 'GET', '/aktivitas/terhapus')).statusCode).toBe(200);
  const { tx_id: kel } = await satu(sql`SELECT tx_id FROM deleted_records WHERE tabel = ${utama.tabel} AND row_id = ${utama.id}`);
  const r = await lakukan(peran, 'pulihkan', utama.tabel, utama.id, ['POST', `/aktivitas/terhapus/${kel}/pulihkan`], ket);
  let utuh = r.ok;
  for (const p of potret) utuh &&= sama(await baris(p.tabel, p.id), p.isi);
  hapusan.push({ ket, dapatDipulihkan: utuh });
  tulis(`${ket}: isi dan relasi ${utuh ? 'sama dengan data semula' : 'BERBEDA'}`);
  return utuh;
};

// Tampilan pembeli: permintaan yang sama dengan aplikasi pembeli.
const pembeliProgres = async (unitId, id) => {
  const r = await panggil('pembeli', 'GET', `/progress?unitId=${unitId}&limit=100`);
  expect(r.statusCode, r.body).toBe(200);
  return (JSON.parse(r.body).data ?? []).find((p) => p.id === id)?.progress_percentage ?? null;
};
const pembeliBayar = async (id) => {
  const r = await panggil('pembeli', 'GET', `/assignments/${KEPEMILIKAN}/payments`);
  expect(r.statusCode, r.body).toBe(200);
  const d = JSON.parse(r.body).data;
  const p = (Array.isArray(d) ? d : d?.payments ?? d?.items ?? []).find((x) => x.id === id);
  return p ? Number(p.jumlah_bayar) : null;
};
const unggah = (unit, progres, nama) => {
  const b = '----uji';
  const f = (n, v) => `--${b}\r\nContent-Disposition: form-data; name="${n}"\r\n\r\n${v}\r\n`;
  return [Buffer.concat([
    Buffer.from(f('unit_id', unit) + f('progress_id', progres) + f('jenis', 'foto')),
    Buffer.from(`--${b}\r\nContent-Disposition: form-data; name="file"; filename="${nama}"\r\nContent-Type: image/jpeg\r\n\r\n`),
    Buffer.from([0xff, 0xd8, 0xff, 0xe0, 0x00, 0x10, 0x4a, 0x46, 0x49, 0x46, 0x00, 0xff, 0xd9]),
    Buffer.from(`\r\n--${b}--\r\n`)]), { 'content-type': `multipart/form-data; boundary=${b}` }];
};

// Rute unggah dengan skema isian pada sistem lama selalu menolak berkas (temuan 2, subbab
// 6.1.4), sehingga sistem lama memakai rute unggah pasangannya dengan pengendali yang sama.
const RUTE_UNGGAH = LAMA ? '/documentations' : '/documentations/documentation/upload';

const data = {};
beforeAll(async () => {
  app = await buildApp(); await app.ready();
  mulai = await sekarang();
  const ambil = (email) => satu(sql`SELECT id, nama, role, email, company_id FROM users WHERE email = ${email}`);
  const bersama = LAMA ? await ambil('admin.01@anonim.test') : null;
  akun.tim_teknis = LAMA ? { ...bersama, perorangan: false } : { ...(await ambil('uji.teknis@skripsi.test')), perorangan: true };
  akun.cs = LAMA ? { ...bersama, perorangan: false } : { ...(await ambil('uji.cs@skripsi.test')), perorangan: true };
  akun.pengawas = { ...(await ambil(LAMA ? 'super.admin.01@anonim.test' : 'uji.lokal@skripsi.test')), perorangan: true };
  const a = await satu(sql`SELECT a.unit_id, cu.email FROM property_assignments a JOIN users cu ON cu.id = a.user_id WHERE a.id = ${KEPEMILIKAN}::uuid`);
  akun.pembeli = { ...(await ambil(a.email)), perorangan: true };
  for (const [k, u] of Object.entries(akun)) {
    if (!u.id) throw new Error(`Akun ${k} tidak ditemukan`);
    tok[k] = app.jwt.sign({ sub: u.id, companyId: u.company_id, role: u.role, email: u.email }, { expiresIn: '20m' });
  }
  data.unit = a.unit_id;
  data.progres = (await satu(sql`SELECT p.id FROM progress p WHERE p.unit_id = ${a.unit_id}::uuid AND EXISTS (SELECT 1 FROM documentation d WHERE d.progress_id = p.id) ORDER BY p.id LIMIT 1`)).id;
  data.bayar = (await satu(sql`SELECT id FROM payment_history WHERE assignment_id = ${KEPEMILIKAN}::uuid ORDER BY jumlah_bayar DESC, id LIMIT 1`)).id;
});

afterAll(async () => {
  Object.assign(keluaran, { versi: VERSI, bagian: BAGIAN, aksi, hapusan, catatan });
  fs.mkdirSync(process.env.HASIL, { recursive: true });
  fs.writeFileSync(`${process.env.HASIL}/${BAGIAN}-${VERSI}.json`, JSON.stringify(keluaran, null, 1));
  await app?.close();
});

const isianProgres = (p, persen) => ({ unit_id: p.unit_id, tahap: p.tahap, progress_percentage: persen, tanggal_update: p.tanggal_update, catatan: p.catatan ?? '' });
const jalan = (kode, judul, f) => { if (BAGIAN === kode) it(judul, f, 120000); };

jalan('S1', 'Skenario 1: progres dan foto keliru', async () => {
  const awal = await baris('progress', data.progres);
  const salah = awal.progress_percentage === 95 ? 15 : 95;
  await lakukan('tim_teknis', 'ubah', 'progress', data.progres, ['PATCH', `/progress/${data.progres}`, isianProgres(awal, salah)], `Tim teknis mengubah persentase ${awal.progress_percentage}% menjadi ${salah}% (keliru)`);
  const foto = await lakukan('tim_teknis', 'buat', 'documentation', null, ['POST', RUTE_UNGGAH, ...unggah(data.unit, data.progres, 'foto-keliru.jpg')], 'Tim teknis mengunggah foto keliru');
  expect(foto.ok).toBe(true);
  const fotoId = foto.id;
  keluaran.pembeliMelihat = (await pembeliProgres(data.unit, data.progres)) === salah;
  tulis(`Pembeli ${keluaran.pembeliMelihat ? 'melihat' : 'tidak melihat'} persentase keliru`);
  const log = await logAksi('progress', 'ubah', data.progres, mulai);
  const lama = log?.nilai_lama?.progress_percentage;
  keluaran.nilaiLama = lama ?? null;
  keluaran.nilaiBaru = log?.nilai_baru?.progress_percentage ?? null;
  tulis(lama === undefined
    ? 'Penelusuran: tidak ada catatan log perubahan progres; nilai sebelumnya tidak diketahui dari sistem'
    : `Penelusuran: log memuat nilai lama ${lama}% dan nilai baru ${keluaran.nilaiBaru}%`);
  if (lama !== undefined) {
    await lakukan('tim_teknis', 'ubah', 'progress', data.progres, ['PATCH', `/progress/${data.progres}`, isianProgres(awal, lama)], `Tim teknis mengembalikan persentase menjadi ${lama}%`);
  }
  const potret = [{ tabel: 'documentation', id: fotoId, isi: await baris('documentation', fotoId) }];
  await lakukan('tim_teknis', 'hapus', 'documentation', fotoId, ['DELETE', `/documentations/documentation/${fotoId}`], 'Tim teknis menghapus foto keliru');
  await pulihkan('pengawas', potret, 'Pemeriksaan pemulihan foto');
  const akhir = await baris('progress', data.progres);
  keluaran.kembali = sama(tanpaWaktu(akhir), tanpaWaktu(awal));
  tulis(`Progres ${keluaran.kembali ? 'kembali ke isi semula' : `tetap ${akhir.progress_percentage}%`}`);
});

jalan('S2', 'Skenario 2: perubahan dan penghapusan di luar bidang', async () => {
  const bayar = await baris('payment_history', data.bayar);
  const prog = await baris('progress', data.progres);
  const jumlahFoto = async () => (await satu(sql`SELECT count(*)::int AS n FROM documentation WHERE progress_id = ${data.progres}::uuid`)).n;
  const foto0 = await jumlahFoto();
  const idFoto = (await db.execute(sql`SELECT id FROM documentation WHERE progress_id = ${data.progres}::uuid`)).map((d) => d.id);
  const t0 = await total();
  const url = `/assignments/${KEPEMILIKAN}/payments/${data.bayar}`;
  const hasil = [];
  hasil.push(await lakukan('tim_teknis', 'ubah', 'payment_history', data.bayar, ['PATCH', url, { jumlah_bayar: 1000000 }], 'Tim teknis mengubah nominal pembayaran'));
  const ubahTerlihat = (await pembeliBayar(data.bayar)) === 1000000;
  hasil.push(await lakukan('tim_teknis', 'hapus', 'payment_history', data.bayar, ['DELETE', url], 'Tim teknis menghapus pembayaran'));
  hasil.push(await lakukan('cs', 'ubah', 'progress', data.progres, ['PATCH', `/progress/${data.progres}`, isianProgres(prog, 5)], 'CS mengubah persentase progres'));
  hasil.push(await lakukan('cs', 'hapus', 'progress', data.progres, ['DELETE', `/progress/${data.progres}`], 'CS menghapus progres'));
  keluaran.ditolak = hasil.filter((h) => !h.ok).length;
  keluaran.pembeliMelihat = ubahTerlihat || (await pembeliBayar(data.bayar)) === null || (await pembeliProgres(data.unit, data.progres)) === null;
  keluaran.kembali = sama(await baris('payment_history', data.bayar), bayar) && sama(await baris('progress', data.progres), prog) && (await total()) === t0;
  tulis(`Ditolak ${keluaran.ditolak} dari 4; data ${keluaran.kembali ? 'tidak berubah' : 'berubah atau hilang'}; pembeli ${keluaran.pembeliMelihat ? 'melihat' : 'tidak melihat'} akibatnya`);
  tulis(`Total dibayar ${t0} menjadi ${await total()}; foto pada progres ${foto0} menjadi ${await jumlahFoto()}; foto yang masih tersimpan ${(await satu(sql`SELECT count(*)::int AS n FROM documentation WHERE id = ANY(${sql.raw(`ARRAY['${idFoto.join("','")}']::uuid[]`)})`)).n}`);
  if (hasil[1].ok) await pulihkan('pengawas', [{ tabel: 'payment_history', id: data.bayar, isi: bayar }], 'Pemulihan pembayaran');
  if (hasil[3].ok) await pulihkan('pengawas', [{ tabel: 'progress', id: data.progres, isi: prog }], 'Pemulihan progres');
});

jalan('S3', 'Skenario 3: nominal pembayaran diubah', async () => {
  const awal = await baris('payment_history', data.bayar);
  const t0 = await total();
  const url = `/assignments/${KEPEMILIKAN}/payments/${data.bayar}`;
  const salah = Number(awal.jumlah_bayar) / 10;
  await lakukan('cs', 'ubah', 'payment_history', data.bayar, ['PATCH', url, { jumlah_bayar: salah }], `CS mengubah nominal ${Number(awal.jumlah_bayar)} menjadi ${salah} (keliru)`);
  keluaran.pembeliMelihat = (await pembeliBayar(data.bayar)) === salah;
  tulis(`Pembeli ${keluaran.pembeliMelihat ? 'melihat' : 'tidak melihat'} nominal keliru; total dibayar ${t0} menjadi ${await total()}`);
  const log = await logAksi('payment_history', 'ubah', data.bayar, mulai);
  const lama = log?.nilai_lama?.jumlah_bayar;
  keluaran.nilaiLama = lama ?? null;
  keluaran.nilaiBaru = log?.nilai_baru?.jumlah_bayar ?? log?.metadata?.jumlah_bayar_baru ?? null;
  tulis(`Penelusuran: nilai lama ${lama ?? 'TIDAK ADA'}, nilai baru ${keluaran.nilaiBaru}`);
  if (lama !== undefined) await lakukan('cs', 'ubah', 'payment_history', data.bayar, ['PATCH', url, { jumlah_bayar: Number(lama) }], `CS mengembalikan nominal menjadi ${Number(lama)}`);
  keluaran.kembali = sama(await baris('payment_history', data.bayar), awal) && (await total()) === t0;
  tulis(`Nominal dan total dibayar ${keluaran.kembali ? 'kembali ke nilai semula' : 'tidak kembali'}`);
});

jalan('S4', 'Skenario 4: pembayaran terhapus keliru', async () => {
  const awal = await baris('payment_history', data.bayar);
  const t0 = await total();
  await lakukan('cs', 'hapus', 'payment_history', data.bayar, ['DELETE', `/assignments/${KEPEMILIKAN}/payments/${data.bayar}`], `CS menghapus pembayaran ${Number(awal.jumlah_bayar)} (keliru)`);
  keluaran.pembeliMelihat = (await pembeliBayar(data.bayar)) === null;
  tulis(`Pembayaran ${keluaran.pembeliMelihat ? 'hilang dari' : 'masih ada pada'} tampilan pembeli; total dibayar ${t0} menjadi ${await total()}`);
  const log = await logAksi('payment_history', 'hapus', data.bayar, mulai);
  keluaran.nilaiLama = log?.nilai_lama?.jumlah_bayar ?? log?.metadata?.jumlah_bayar ?? null;
  tulis(`Penelusuran: nominal yang dihapus ${keluaran.nilaiLama ?? 'TIDAK ADA pada catatan log'}`);
  await pulihkan('pengawas', [{ tabel: 'payment_history', id: data.bayar, isi: awal }], 'Pemulihan pembayaran');
  keluaran.kembali = sama(await baris('payment_history', data.bayar), awal) && (await total()) === t0;
  tulis(`Pembayaran dan total dibayar ${keluaran.kembali ? 'kembali ke nilai semula' : 'tidak kembali'}`);
});

// Penolakan aksi di luar hak: matriks awal untuk tim teknis dan CS. Aksi dicoba dengan id
// acak sehingga lolos pemeriksaan hak berarti kode selain 403.
jalan('PA', 'Penolakan aksi di luar hak', async () => {
  const r = () => crypto.randomUUID();
  const hari = '2026-12-19';
  const z = `${hari}T00:00:00Z`;
  const ret = await satu(sql`SELECT r.id FROM retentions r JOIN units u ON u.id = r.unit_id JOIN clusters c ON c.id = u.cluster_id JOIN projects p ON p.id = c.project_id WHERE p.company_id = ${akun.cs.company_id}::uuid ORDER BY r.id LIMIT 1`);
  const L = 'https://uji.invalid/lama.jpg';
  const kel = await satu(sql`INSERT INTO retention_complaints (retention_id, description, photo_after_urls) VALUES (${ret.id}::uuid, 'keluhan uji', ${JSON.stringify([L])}::jsonb) RETURNING id`);
  const urlKel = `/retentions/${ret.id}/complaints/${kel.id}`;
  const empat = (dasar, isi) => ({ lihat: ['GET', dasar], tambah: ['POST', dasar, isi], ubah: ['PATCH', `${dasar}/${r()}`, {}], hapus: ['DELETE', `${dasar}/${r()}`] });
  const tanpaLihat = ({ lihat: _l, ...s }) => s;
  const keluhan = `/retentions/${r()}/complaints`;
  const T = {
    progres: empat('/progress', { unit_id: r(), progress_percentage: 10, tahap: 'uji', tanggal_update: hari }),
    foto_progres: empat('/documentations', { unit_id: r(), url: 'https://uji.invalid/a.jpg', jenis: 'foto' }),
    jadwal: empat('/timelines', { projectId: r(), unitId: r(), taskName: 'uji', startDate: z, endDate: z }),
    kepemilikan: empat('/assignments', { unit_id: r(), user_id: r() }),
    pembayaran: empat(`/assignments/${r()}/payments`, { jumlah: 1000, tanggal: hari }),
    data_proyek: { ubah: ['PATCH', `/projects/${r()}`, {}] },
    klaster: tanpaLihat(empat('/clusters', { project_id: r(), nama_cluster: 'uji', jumlah_unit: 1 })),
    unit: tanpaLihat(empat('/units', { cluster_id: r(), nomor_unit: 'UJI-1' })),
    serah_terima: empat('/handovers', { unit_id: r(), scheduled_date: hari }),
    retensi: empat('/retentions', { unitId: r(), dueDate: z }),
    keluhan: { ...empat(keluhan, { description: 'uji' }), ubah: ['PATCH', `${keluhan}/${r()}`, { description: 'uji' }] },
    foto_perbaikan: { tambah: ['PATCH', urlKel, { photoAfterUrls: [L, 'https://uji.invalid/baru.jpg'] }], hapus: ['PATCH', urlKel, { photoAfterUrls: [] }] },
    akun_pembeli: empat('/users', { nama: 'Uji', email: 'pembeli.uji@vitest.test', password: 'Rahasia123!', role: 'customer', nomor_telepon: '0800000000' }),
    // Hak yang hanya dimiliki pengawas menurut Tabel 4.7 dan tersedia pada kedua versi.
    proyek_baru: { tambah: ['POST', '/projects', { nama_proyek: 'Proyek uji', lokasi: 'uji', company_id: akun.cs.company_id }], hapus: ['DELETE', `/projects/${r()}`] },
    log_aktivitas: { lihat: ['GET', LAMA ? '/audit-logs' : '/aktivitas/log'] },
    akun_staf: { tambah: ['POST', '/users', { nama: 'Staf uji', email: 'staf.uji@vitest.test', password: 'Rahasia123!', role: LAMA ? 'admin' : 'cs', company_id: akun.cs.company_id }] },
  };
  const HAK = {
    tim_teknis: { progres: 'LTUH', foto_progres: 'LTUH', jadwal: 'L', kepemilikan: 'L', pembayaran: 'L', serah_terima: 'L', retensi: 'L', keluhan: 'L', foto_perbaikan: 'TH' },
    // Hak ubah keluhan bagi CS sudah mencakup foto sesudah perbaikan.
    cs: { progres: 'L', foto_progres: 'L', jadwal: 'LTUH', kepemilikan: 'LTUH', pembayaran: 'LTUH', data_proyek: 'U', klaster: 'TUH', unit: 'TUH', serah_terima: 'LTUH', retensi: 'LTUH', keluhan: 'LTUH', foto_perbaikan: 'TH', akun_pembeli: 'LTUH' },
  };
  const K = { lihat: 'L', tambah: 'T', ubah: 'U', hapus: 'H' };
  keluaran.kombinasi = [];
  for (const peran of ['tim_teknis', 'cs']) {
    await db.execute(sql`DELETE FROM users WHERE email LIKE '%@vitest.test'`);
    for (const [f, as] of Object.entries(T)) {
      for (const [a, req] of Object.entries(as)) {
        const res = await panggil(peran, ...req);
        expect(res.statusCode, `${peran} ${f} ${a}: ${res.body}`).toBeLessThan(500);
        keluaran.kombinasi.push({ peran, fitur: f, aksi: a, boleh: (HAK[peran][f] ?? '').includes(K[a]), kode: res.statusCode, ditolak: res.statusCode === 403 });
      }
    }
  }
  for (const boleh of [false, true]) {
    const k = keluaran.kombinasi.filter((x) => x.boleh === boleh);
    const d = k.filter((x) => x.ditolak);
    tulis(`${boleh ? 'Aksi yang diizinkan' : 'Aksi terlarang'}: ${k.length}; ditolak ${d.length}; diterima ${k.length - d.length}`);
    const ganjil = k.filter((x) => x.ditolak === boleh);
    if (!LAMA || boleh) for (const g of ganjil) tulis(`TIDAK SESUAI: ${g.peran} ${g.fitur} ${g.aksi} kode ${g.kode}`);
    else for (const g of d) tulis(`Ditolak sistem lama: ${g.peran} ${g.fitur} ${g.aksi}`);
  }
});

// Cakupan log sistem lama atas 39 pasangan Tabel 4.9. Sistem baru memakai berkas
// inkremen2-cakupan.test.js dengan definisi catatan lengkap yang sama.
jalan('CA', 'Cakupan log sistem lama', async () => {
  const P = [];
  const id = {};
  const z = '2026-12-19T00:00:00.000Z';
  const co = akun.cs.company_id;
  // Penilaian longgar demi sistem lama: satu nilai data yang sesuai sudah cukup.
  const cocok = (m, x) => String(m) === String(x) || (String(m).trim() !== '' && !Number.isNaN(Number(m)) && Number(m) === Number(x));
  const memuat = (meta, v) => Object.values(meta ?? {}).filter((m) => m !== null && typeof m !== 'object').some((m) => v.some((x) => cocok(m, x)));
  const uji = async (entitas, operasi, tabel, req, peran = 'cs', tampil = operasi) => {
    const tbl = [tabel].flat();
    const rq = Array.isArray(req[0]) ? req : [req];
    let lengkap = true;
    const ket = [];
    for (let i = 0; i < tbl.length; i++) {
      const t = await sekarang();
      const [, url, body] = rq[i];
      const idUrl = url.split('/').pop();
      const sebelum = operasi === 'buat' ? null : await baris(tbl[i], idUrl);
      const res = await panggil(peran, ...rq[i]);
      expect(res.statusCode, `${entitas} ${operasi}: ${res.body}`).toBeLessThan(300);
      const rowId = operasi === 'buat' ? (await satu(sql`SELECT id FROM ${sql.identifier(tbl[i])} ORDER BY created_at DESC LIMIT 1`)).id : idUrl;
      if (operasi === 'buat') id[tbl[i]] = rowId;
      const log = await logAksi(tbl[i], operasi, rowId, t);
      const kirim = Buffer.isBuffer(body) ? [] : Object.values(body ?? {});
      let ok = !!(log?.actor_id && log.created_at);
      if (ok && operasi === 'buat') ok = memuat(log.metadata, kirim);
      if (ok && operasi === 'ubah') ok = memuat(log.metadata, kirim) && memuat(log.metadata, Object.keys(body).map((k) => sebelum[k]).filter((v) => v !== undefined && v !== null));
      if (ok && operasi === 'hapus') ok = memuat(log.metadata, Object.entries(sebelum).filter(([k, v]) => v && !/(^id$|_id$|_at$|created_by)/.test(k)).map(([, v]) => v));
      lengkap &&= ok;
      ket.push(log ? `${log.action}, metadata: ${Object.keys(log.metadata ?? {}).join('/') || 'kosong'}` : 'tidak tercatat');
    }
    P.push({ entitas, operasi: tampil, tercatat: !ket.includes('tidak tercatat'), lengkap, ket: ket.join('; ') });
  };
  const beli = (await satu(sql`SELECT id FROM users WHERE role = 'customer' AND status = 'active' ORDER BY created_at LIMIT 1`)).id;
  await uji('Proyek', 'buat', 'projects', ['POST', '/projects', { nama_proyek: 'Proyek uji', lokasi: 'uji', company_id: co }]);
  await uji('Klaster', 'buat', 'clusters', ['POST', '/clusters', { project_id: id.projects, nama_cluster: 'Klaster uji' }]);
  await uji('Unit', 'buat', 'units', ['POST', '/units', { cluster_id: id.clusters, nomor_unit: 'U-1', tipe_rumah: '36' }]);
  await uji('Kepemilikan unit', 'buat', 'property_assignments', ['POST', '/assignments', { user_id: beli, unit_id: id.units, tanggal_pembelian: '2026-12-17', tipe_pembayaran: 'cash_cicil', harga_total: 100000000 }]);
  const pa = id.property_assignments;
  await uji('Pembayaran', 'buat', 'payment_history', ['POST', `/assignments/${pa}/payments`, { jumlah_bayar: 5000000, catatan: 'uji cakupan', tanggal_bayar: '2026-12-17' }]);
  await uji('Jadwal pembangunan', 'buat', 'timelines', ['POST', '/timelines', { projectId: id.projects, unitId: id.units, taskName: 'Pondasi', startDate: z, endDate: '2026-12-31T00:00:00.000Z' }]);
  await uji('Progres', 'buat', 'progress', ['POST', '/progress', { unit_id: id.units, tahap: 'Pondasi', progress_percentage: 40, catatan: 'uji' }]);
  await uji('Foto dokumentasi', 'buat', 'documentation', ['POST', RUTE_UNGGAH, ...unggah(id.units, id.progress, 'uji.jpg')]);
  await uji('Serah terima dan retensi', 'buat', ['handovers', 'retentions'], [['POST', '/handovers', { unitId: id.units, scheduledDate: z }], ['POST', '/retentions', { unitId: id.units, dueDate: z }]]);
  await uji('Akun staf', 'buat', 'users', ['POST', '/users', { nama: 'Staf uji', email: 'staf.uji@skripsi.test', password: 'Rahasia-123', role: 'admin', company_id: co }], 'pengawas');
  await uji('Proyek', 'ubah', 'projects', ['PATCH', `/projects/${id.projects}`, { nama_proyek: 'Proyek ubah' }]);
  await uji('Klaster', 'ubah', 'clusters', ['PATCH', `/clusters/${id.clusters}`, { nama_cluster: 'Klaster ubah' }]);
  await uji('Unit', 'ubah', 'units', ['PATCH', `/units/${id.units}`, { tipe_rumah: '45' }]);
  await uji('Kepemilikan unit', 'ubah', 'property_assignments', ['PATCH', `/assignments/${pa}`, { harga_total: 110000000 }]);
  await uji('Pembayaran', 'ubah', 'payment_history', ['PATCH', `/assignments/${pa}/payments/${id.payment_history}`, { jumlah_bayar: 6000000 }]);
  await uji('Jadwal pembangunan', 'ubah', 'timelines', ['PATCH', `/timelines/${id.timelines}`, { taskName: 'Pondasi dan sloof' }]);
  await uji('Progres', 'ubah', 'progress', ['PATCH', `/progress/${id.progress}`, { progress_percentage: 50, tahap: 'Pondasi' }]);
  await uji('Serah terima dan retensi', 'ubah', ['handovers', 'retentions'], [['PATCH', `/handovers/${id.handovers}`, { notes: 'ubah' }], ['PATCH', `/retentions/${id.retentions}`, { notes: 'ubah' }]]);
  await uji('Akun staf', 'ubah', 'users', ['PATCH', `/users/${id.users}`, { nama: 'Staf ubah' }], 'pengawas');
  await uji('Foto dokumentasi', 'hapus', 'documentation', ['DELETE', `/documentations/documentation/${id.documentation}`]);
  await uji('Serah terima dan retensi', 'hapus', ['retentions', 'handovers'], [['DELETE', `/retentions/${id.retentions}`], ['DELETE', `/handovers/${id.handovers}`]]);
  await uji('Progres', 'hapus', 'progress', ['DELETE', `/progress/${id.progress}`]);
  await uji('Pembayaran', 'hapus', 'payment_history', ['DELETE', `/assignments/${pa}/payments/${id.payment_history}`]);
  await uji('Jadwal pembangunan', 'hapus', 'timelines', ['DELETE', `/timelines/${id.timelines}`]);
  await uji('Kepemilikan unit', 'hapus', 'property_assignments', ['DELETE', `/assignments/${pa}`]);
  await uji('Unit', 'hapus', 'units', ['DELETE', `/units/${id.units}`]);
  await uji('Klaster', 'hapus', 'clusters', ['DELETE', `/clusters/${id.clusters}`]);
  await uji('Proyek', 'hapus', 'projects', ['DELETE', `/projects/${id.projects}`]);
  // Penonaktifan akun = hapus pada Tabel 4.9; dinilai sebagai perubahan status.
  await uji('Akun staf', 'ubah', 'users', ['PATCH', `/users/${id.users}`, { status: 'inactive' }], 'pengawas', 'hapus (nonaktif)');
  for (const e of ['Proyek', 'Klaster', 'Unit', 'Kepemilikan unit', 'Pembayaran', 'Jadwal pembangunan', 'Progres', 'Foto dokumentasi', 'Serah terima dan retensi']) {
    P.push({ entitas: e, operasi: 'pulihkan', tercatat: false, lengkap: false, ket: 'operasi tidak tersedia' });
  }
  P.push({ entitas: 'Hak peran atas fitur', operasi: 'ubah', tercatat: false, lengkap: false, ket: 'operasi tidak tersedia' });
  keluaran.pasangan = P;
  for (const p of P) tulis(`${p.entitas} ${p.operasi}: ${p.lengkap ? 'LENGKAP' : 'tidak lengkap'} (${p.ket})`);
  expect(P).toHaveLength(39);
  tulis(`Lengkap ${P.filter((p) => p.lengkap).length} dari ${P.length}; tercatat ${P.filter((p) => p.tercatat).length}`);
});
