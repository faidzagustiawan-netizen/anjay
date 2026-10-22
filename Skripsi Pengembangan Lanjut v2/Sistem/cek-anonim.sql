-- Cek hasil anonimisasi: jumlah baris per tabel dan sisa data pribadi (harus 0 semua).
-- psql -h 127.0.0.1 -p 5433 -U postgres -d <db> -f cek-anonim.sql
\pset footer off
SELECT 'jumlah baris' AS cek, string_agg(format('%s=%s', relname, n_live), ' ' ORDER BY relname) AS hasil
FROM (SELECT c.relname, (xpath('/row/n/text()', query_to_xml(format('select count(*) as n from public.%I', c.relname), false, true, '')))[1]::text AS n_live
      FROM pg_class c WHERE c.relnamespace = 'public'::regnamespace AND c.relkind = 'r') t;

SELECT 'surel belum anonim' AS cek, count(*) FROM users
 WHERE email NOT LIKE '%@anonim.test' AND email NOT LIKE 'deleted\_%' AND email <> 'uji.lokal@skripsi.test'
UNION ALL SELECT 'hash password asli', count(*) FROM users
 WHERE password_hash NOT LIKE 'DELETED\_%' AND email <> 'uji.lokal@skripsi.test'
   AND password_hash <> '$2b$10$TSI91ftg5PTp8BiRZKifTOTMUFPapyl56fqaeoUVgavauk6DpSHyy'
UNION ALL SELECT 'nama belum anonim', count(*) FROM users
 WHERE nama !~ '^(Pelanggan|Admin|Super Admin|Direksi|Owner) \d+$' AND email <> 'uji.lokal@skripsi.test'
UNION ALL SELECT 'surel audit asli', count(*) FROM audit_logs
 WHERE actor_email NOT LIKE '%@anonim.test' AND actor_email NOT LIKE 'deleted\_%' AND actor_email <> 'uji.lokal@skripsi.test'
UNION ALL SELECT 'IP audit asli', count(*) FROM audit_logs WHERE ip NOT LIKE '10.0.%'
UNION ALL SELECT 'pesan WA asli', count(*) FROM whatsapp_logs WHERE message_body NOT LIKE '[isi pesan dianonimkan%'
UNION ALL SELECT 'token FCM asli', count(*) FROM user_devices WHERE fcm_token NOT LIKE 'anonim-fcm-%'
UNION ALL SELECT 'bukti bayar asli', count(*) FROM payment_history WHERE bukti_pembayaran NOT LIKE 'https://anonim.invalid/%'
UNION ALL SELECT 'perusahaan asli', count(*) FROM companies WHERE nama_pt NOT LIKE 'Perusahaan %'
UNION ALL SELECT 'gmail di teks mana pun', (
  (SELECT count(*) FROM audit_logs WHERE summary ILIKE '%@gmail%' OR metadata::text ILIKE '%@gmail%')
 + (SELECT count(*) FROM payment_history WHERE catatan ILIKE '%@gmail%')
 + (SELECT count(*) FROM whatsapp_logs WHERE response_payload::text ILIKE '%@gmail%'));
