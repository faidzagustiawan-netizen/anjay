// Buat (atau perbarui) akun khusus uji lokal di podorukuntrack_dev:
//   - uji.lokal@skripsi.test   super_admin (pengawas)
//   - uji.teknis@skripsi.test  tim_teknis, Perusahaan A   (inkremen 1)
//   - uji.cs@skripsi.test      cs, Perusahaan A           (inkremen 1)
// Password dibangkitkan acak dan disimpan di .local/akun-uji.txt (tidak di-commit).
// Jalankan dari folder Sistem: node akun-uji.mjs
import { createRequire } from 'module';
import crypto from 'crypto';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const root = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(path.join(root, 'backend', 'package.json'));
const bcrypt = require('bcrypt');
const postgres = require('postgres');

const sql = postgres('postgres://postgres@127.0.0.1:5433/podorukuntrack_dev');

// Perusahaan A = perusahaan pertama menurut waktu dibuat (anonimisasi.sql).
const [perusahaanA] = await sql`
  select id from companies where nama_pt = 'Perusahaan A' order by created_at limit 1`;

const akun = [
  { email: 'uji.lokal@skripsi.test', nama: 'Akun Uji Lokal', role: 'super_admin', companyId: null },
  { email: 'uji.teknis@skripsi.test', nama: 'Uji Tim Teknis', role: 'tim_teknis', companyId: perusahaanA?.id ?? null },
  { email: 'uji.cs@skripsi.test', nama: 'Uji CS', role: 'cs', companyId: perusahaanA?.id ?? null },
];

const baris = [];
for (const a of akun) {
  if (a.role !== 'super_admin' && !a.companyId) {
    console.warn(`Lewati ${a.email}: Perusahaan A tidak ditemukan.`);
    continue;
  }
  const password = crypto.randomBytes(9).toString('base64url');
  const hash = await bcrypt.hash(password, 10);
  await sql`
    insert into users (nama, email, password_hash, role, status, company_id, wa_notifications_enabled)
    values (${a.nama}, ${a.email}, ${hash}, ${a.role}, 'active', ${a.companyId}, false)
    on conflict (email) do update
      set password_hash = excluded.password_hash, role = excluded.role,
          company_id = excluded.company_id, status = 'active', updated_at = now()`;
  baris.push(`[${a.role}]\nemail: ${a.email}\npassword: ${password}\n`);
}
await sql.end();

const out = path.join(root, '.local', 'akun-uji.txt');
fs.writeFileSync(out, baris.join('\n'));
console.log(`Akun uji siap (${baris.length}). Kredensial di ${out}`);
