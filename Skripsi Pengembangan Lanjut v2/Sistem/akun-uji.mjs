// Buat (atau perbarui) akun super_admin khusus uji lokal di podorukuntrack_dev.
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

const email = 'uji.lokal@skripsi.test';
const password = crypto.randomBytes(9).toString('base64url');
const hash = await bcrypt.hash(password, 10);

const sql = postgres('postgres://postgres@127.0.0.1:5433/podorukuntrack_dev');
await sql`
  insert into users (nama, email, password_hash, role, status, wa_notifications_enabled)
  values ('Akun Uji Lokal', ${email}, ${hash}, 'super_admin', 'active', false)
  on conflict (email) do update set password_hash = excluded.password_hash, updated_at = now()`;
await sql.end();

const out = path.join(root, '.local', 'akun-uji.txt');
fs.writeFileSync(out, `email: ${email}\npassword: ${password}\n`);
console.log(`Akun uji siap. Kredensial di ${out}`);
