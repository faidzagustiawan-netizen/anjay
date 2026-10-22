-- Anonimisasi salinan basis data PodoRukun Track (skripsi v2).
-- Hanya UPDATE: jumlah baris setiap tabel tidak berubah. Aman dijalankan berulang.
-- Dipanggil oleh lokal.ps1 (init, reset, anonim). Jalankan manual:
--   psql -h 127.0.0.1 -p 5433 -U postgres -d <db> -v ON_ERROR_STOP=1 -f anonimisasi.sql
--
-- Yang diganti: nama, surel, nomor telepon, hash password, token (FCM, refresh, Apple),
-- IP, isi pesan WhatsApp, URL bukti bayar dan berkas serah terima, identitas perusahaan
-- dan proyek. Nama/surel/telepon lama yang muncul di teks bebas (catatan, ringkasan audit)
-- ikut diganti dengan nilai baru yang sama, jadi relasi antardata tetap terbaca.
-- Yang dibiarkan: angka (harga, pembayaran, progres), tanggal, status, foto progres
-- dan retensi (foto bangunan), nama klaster dan unit.

BEGIN;

-- 1. Peta pengguna lama -> baru. Akun uji lokal dan akun terhapus (surel deleted_...) tidak diubah surelnya.
CREATE TEMP TABLE peta_user ON COMMIT DROP AS
SELECT id, nama AS nama_lama, email AS email_lama, nomor_telepon AS telp_lama,
       CASE role WHEN 'customer' THEN 'Pelanggan ' || lpad(rn::text, 4, '0')
                 ELSE initcap(replace(role::text, '_', ' ')) || ' ' || lpad(rn::text, 2, '0') END AS nama_baru,
       CASE WHEN email LIKE 'deleted\_%' OR email = 'uji.lokal@skripsi.test' THEN email
            WHEN role = 'customer' THEN 'pelanggan.' || lpad(rn::text, 4, '0') || '@anonim.test'
            ELSE replace(role::text, '_', '.') || '.' || lpad(rn::text, 2, '0') || '@anonim.test' END AS email_baru,
       CASE WHEN nomor_telepon IS NULL OR length(nomor_telepon) <= 4 THEN nomor_telepon
            ELSE left(nomor_telepon, 4) || lpad(rn::text, length(nomor_telepon) - 4, '0') END AS telp_baru
FROM (SELECT u.*, row_number() OVER (PARTITION BY role ORDER BY created_at, id) AS rn
      FROM users u WHERE email <> 'uji.lokal@skripsi.test') s;

-- 2. Peta perusahaan dan proyek (urut waktu dibuat; perusahaan 'tes' jadi Perusahaan Uji).
CREATE TEMP TABLE peta_pt ON COMMIT DROP AS
SELECT id, nama_pt AS lama, kode_pt AS kode_lama,
       CASE WHEN kode_pt IN ('tes', 'PT-UJI') THEN 'Perusahaan Uji' ELSE 'Perusahaan ' || chr(64 + rn::int) END AS baru,
       CASE WHEN kode_pt IN ('tes', 'PT-UJI') THEN 'PT-UJI' ELSE 'PT-' || chr(64 + rn::int) END AS kode_baru
FROM (SELECT c.*, row_number() OVER (ORDER BY (kode_pt IN ('tes', 'PT-UJI')), created_at, id) AS rn FROM companies c) s;

CREATE TEMP TABLE peta_proyek ON COMMIT DROP AS
SELECT p.id, p.nama_proyek AS lama,
       'Proyek ' || coalesce(substr(t.kode_baru, 4), 'X') || lpad(row_number() OVER (PARTITION BY p.company_id ORDER BY p.created_at, p.id)::text, 2, '0') AS baru
FROM projects p LEFT JOIN peta_pt t ON t.id = p.company_id;

-- 3. Daftar pasangan teks lama -> baru untuk teks bebas. Nama pendek (< 5 huruf) dilewati agar tidak salah ganti.
CREATE TEMP TABLE ganti ON COMMIT DROP AS
SELECT lama, baru FROM (
  SELECT nama_lama AS lama, nama_baru AS baru FROM peta_user WHERE length(nama_lama) >= 5 AND nama_lama <> nama_baru
  UNION ALL SELECT email_lama, email_baru FROM peta_user WHERE email_lama <> email_baru
  UNION ALL SELECT telp_lama, telp_baru FROM peta_user WHERE length(telp_lama) >= 8 AND telp_lama <> telp_baru
  UNION ALL SELECT lama, baru FROM peta_pt WHERE length(lama) >= 5 AND lama <> baru
  UNION ALL SELECT lama, baru FROM peta_proyek WHERE length(lama) >= 5 AND lama <> baru
) x WHERE lama IS NOT NULL;

-- Ganti dari teks terpanjang dulu supaya "Budi Santoso" tidak terpotong oleh "Budi".
CREATE FUNCTION pg_temp.samarkan(t text) RETURNS text LANGUAGE plpgsql AS $$
DECLARE r record;
BEGIN
  IF t IS NULL THEN RETURN NULL; END IF;
  FOR r IN SELECT lama, baru FROM ganti ORDER BY length(lama) DESC LOOP
    IF strpos(t, r.lama) > 0 THEN t := replace(t, r.lama, r.baru); END IF;
  END LOOP;
  RETURN t;
END $$;

-- 4. Teks bebas (pakai nilai lama, jadi harus sebelum tabel users diubah).
UPDATE audit_logs SET summary = pg_temp.samarkan(summary), metadata = pg_temp.samarkan(metadata::text)::jsonb;
UPDATE payment_history SET catatan = pg_temp.samarkan(catatan) WHERE catatan IS NOT NULL;
UPDATE progress SET catatan = pg_temp.samarkan(catatan) WHERE catatan IS NOT NULL;
UPDATE handovers SET notes = pg_temp.samarkan(notes) WHERE notes IS NOT NULL;
UPDATE retentions SET notes = pg_temp.samarkan(notes) WHERE notes IS NOT NULL;
UPDATE retention_complaints SET description = pg_temp.samarkan(description) WHERE description IS NOT NULL;
UPDATE property_assignments SET keterangan_kpr = pg_temp.samarkan(keterangan_kpr) WHERE keterangan_kpr IS NOT NULL;

-- Surel lama yang tidak lagi ada di tabel users (akun diubah/dihapus): ganti ke surel baru akun itu,
-- atau ke surel generik bila akunnya tidak ada.
UPDATE audit_logs a SET summary = regexp_replace(summary, '[A-Za-z0-9._%+-]+@(?!anonim\.test|skripsi\.test)[A-Za-z0-9.-]+\.[A-Za-z]+',
         coalesce((SELECT email_baru FROM peta_user p WHERE a.entity = 'user' AND p.id::text = a.entity_id::text), 'anonim@anonim.test'), 'g')
WHERE summary ~ '@(?!anonim\.test|skripsi\.test)[A-Za-z0-9.-]+\.[A-Za-z]+' AND summary !~ 'deleted_';
UPDATE payment_history SET catatan = regexp_replace(catatan, '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]+', 'anonim@anonim.test', 'g')
WHERE catatan ~ '@[A-Za-z0-9.-]+\.[A-Za-z]+' AND catatan !~ '@anonim\.test';

-- Kunci metadata audit yang memuat identitas langsung.
UPDATE audit_logs SET metadata = jsonb_set(metadata, '{email}', to_jsonb(coalesce(
         (SELECT email_baru FROM peta_user WHERE email_lama = metadata->>'email'), 'anonim@anonim.test')))
WHERE jsonb_typeof(metadata) = 'object' AND jsonb_typeof(metadata->'email') = 'string' AND metadata->>'email' NOT LIKE '%@anonim.test';
UPDATE audit_logs SET metadata = jsonb_set(metadata, '{pembeli}', '"Pelanggan (dianonimkan)"')
WHERE jsonb_typeof(metadata) = 'object' AND jsonb_typeof(metadata->'pembeli') = 'string' AND metadata->>'pembeli' NOT LIKE 'Pelanggan %';

-- 5. Audit: surel pelaku dan IP (IP dipetakan konsisten ke 10.0.x.y).
UPDATE audit_logs a SET actor_email = coalesce(
         (SELECT email_baru FROM peta_user p WHERE p.id = a.actor_id),
         (SELECT email_baru FROM peta_user p WHERE p.email_lama = a.actor_email),
         'anonim@anonim.test')
WHERE actor_email IS NOT NULL AND actor_email NOT LIKE '%@anonim.test' AND actor_email <> 'uji.lokal@skripsi.test';
UPDATE audit_logs a SET ip = '10.0.' || (r.n / 256) || '.' || (r.n % 256)
FROM (SELECT ip, dense_rank() OVER (ORDER BY ip) AS n FROM (SELECT DISTINCT ip FROM audit_logs
      WHERE ip IS NOT NULL AND ip NOT LIKE '10.0.%') d) r
WHERE a.ip = r.ip;

-- 6. Pengguna.
UPDATE users u SET nama = p.nama_baru, email = p.email_baru, nomor_telepon = p.telp_baru,
       apple_refresh_token = NULL,
       -- hash bcrypt dari password acak yang tidak disimpan: akun asli tidak bisa dipakai login
       password_hash = CASE WHEN u.password_hash LIKE 'DELETED\_%' THEN u.password_hash
                            ELSE '$2b$10$TSI91ftg5PTp8BiRZKifTOTMUFPapyl56fqaeoUVgavauk6DpSHyy' END
FROM peta_user p WHERE p.id = u.id;

-- 7. Token dan perangkat.
UPDATE user_devices SET fcm_token = 'anonim-fcm-' || id WHERE fcm_token NOT LIKE 'anonim-fcm-%';
UPDATE refresh_tokens SET token_hash = encode(sha256((id::text || random()::text)::bytea), 'hex');

-- 8. WhatsApp.
UPDATE whatsapp_logs w SET
  nomor_tujuan = CASE WHEN w.nomor_tujuan IS NULL THEN NULL
                      ELSE coalesce((SELECT telp_baru FROM peta_user p WHERE p.id = w.user_id AND p.telp_baru IS NOT NULL AND p.telp_baru <> ''),
                                    left(w.nomor_tujuan, 4) || repeat('0', greatest(length(w.nomor_tujuan) - 4, 0))) END,
  message_body = CASE WHEN message_body IS NULL THEN NULL
                      ELSE '[isi pesan dianonimkan; templat ' || coalesce(template_name, '-') || ']' END,
  response_payload = CASE WHEN response_payload IS NULL THEN NULL ELSE '{"dianonimkan": true}'::jsonb END;

-- 9. Berkas yang bisa memuat identitas (bukti transfer, berita acara, foto serah terima).
UPDATE payment_history SET bukti_pembayaran = 'https://anonim.invalid/bukti-pembayaran/' || id
WHERE bukti_pembayaran IS NOT NULL;
UPDATE handovers SET image_url = CASE WHEN image_url IS NULL THEN NULL ELSE 'https://anonim.invalid/serah-terima/foto/' || id END,
                     document_url = CASE WHEN document_url IS NULL THEN NULL ELSE 'https://anonim.invalid/serah-terima/dokumen/' || id END;

-- 10. Perusahaan dan proyek.
UPDATE companies c SET nama_pt = t.baru, kode_pt = t.kode_baru, logo_url = NULL,
       alamat = CASE WHEN c.alamat IS NULL THEN NULL ELSE 'Alamat dianonimkan' END
FROM peta_pt t WHERE t.id = c.id;
UPDATE projects p SET nama_proyek = m.baru, logo_url = NULL,
       lokasi = CASE WHEN p.lokasi IS NULL THEN NULL ELSE 'Lokasi dianonimkan' END,
       deskripsi = CASE WHEN p.deskripsi IS NULL THEN NULL ELSE 'Deskripsi dianonimkan' END
FROM peta_proyek m WHERE m.id = p.id;

COMMIT;
