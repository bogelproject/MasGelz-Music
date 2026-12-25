# MasGel Music — Draf pengungkapan privasi / Privacy disclosure draft

Tanggal / Date: 25 December 2026. Version 1.0.0.

**Status:** Draf yang masih memerlukan peninjauan pengelola; v1.0.0 telah dipublikasikan. Dokumen ini menjelaskan perilaku yang diketahui dari source Android; bukan hasil audit jaringan menyeluruh atau pernyataan kepatuhan hukum. / Draft still requiring maintainer review; v1.0.0 has been published. This describes known Android source behavior, not a comprehensive network audit or legal compliance certification.

## Data dan penggunaan / Data and use

- Aplikasi menyimpan preferensi, koleksi, playlist, favorit, riwayat pencarian/pemutaran, cache media, unduhan dan data sesi akun yang diperlukan untuk fitur yang dipilih. / The app stores preferences, library data, playlists, favorites, search/playback history, media cache, downloads and account session data required for selected features.
- YouTube Music: permintaan pencarian, media, akun, dan aktivitas terkait fitur akun/riwayat dapat dikirim ke layanan Google/YouTube, termasuk informasi sesi apabila login. Integrasi tidak resmi; kebijakan penyedia tetap berlaku. / Search, media, account and associated history requests may go to Google/YouTube, including session information when signed in. This is an unofficial integration; provider policies apply.
- Discord (opsional): OAuth2 PKCE, token sesi, dan informasi lagu, artis, album, artwork, serta waktu/status pemutaran digunakan untuk Rich Presence. Informasi aktivitas dapat terlihat oleh pengguna Discord sesuai pengaturan akun. / Optional Discord OAuth2 PKCE, session tokens, track/artist/album information, artwork and playback status/timing support Rich Presence, which may be visible according to Discord account settings.
- Last.fm (opsional): informasi musik, scrobble dan sesi terkait dapat dipertukarkan dengan Last.fm. Konfigurasi bawaan berasal dari upstream, bukan layanan milik MasGel. / Optional Last.fm music metadata, scrobbles and session information may be exchanged with Last.fm. The inherited configuration is not a MasGel-operated service.
- GitHub: pemeriksaan versi dan unduhan update menghubungi GitHub; penyedia dapat menerima alamat IP dan metadata permintaan. / Update checks and downloads contact GitHub, which may receive IP addresses and request metadata.
- Fitur tambahan, termasuk lirik, artwork, pengenalan musik, impor koleksi, dan Listen Together, dapat menghubungi penyedia eksternal. Pengenalan musik menggunakan mikrofon atau tangkapan audio yang diizinkan pengguna untuk menghasilkan sidik jari audio dan mengirimkannya ke layanan pengenalan. / Additional features, including lyrics, artwork, recognition, imports and Listen Together, may contact external providers. Music recognition uses user-authorized microphone or internal audio capture to generate an audio fingerprint and send it to a recognition provider.
- Sentry crash reporting dinonaktifkan dalam konfigurasi MasGel yang ditinjau. Log diagnostik lokal dan ekspor manual mungkin berisi informasi perangkat atau aktivitas; periksa sebelum membagikan. / Sentry crash reporting is disabled in the reviewed MasGel configuration. Local diagnostics and manual exports may contain device/activity information; review before sharing.

## Donasi QRIS / QRIS donations (v1.0.2)

Donasi sepenuhnya opsional. Aplikasi menampilkan gambar QRIS statis dari pengelola dan hanya menyalin gambar ke lokasi yang dipilih pengguna ketika diminta. Tidak ada pengumpulan nama, email, nominal, riwayat, status donasi atau verifikasi pembayaran. Tombol terima kasih tidak menyatakan transaksi berhasil. Pembayaran berlangsung di aplikasi penyedia pembayaran, mengikuti kebijakan penyedia tersebut. / Donations are optional. The app displays the maintainer-supplied static QRIS image and copies it only to a user-selected destination on request. No donor identity, amount, history, status or payment verification is collected. The thank-you button does not confirm a transaction. Payments occur in the payment provider's application under its policies.

Pengingat donasi opsional hanya menggunakan preferensi lokal: waktu penggunaan pertama, jumlah sesi foreground (maksimum 10), waktu pengingat terakhir, dan pilihan nonaktif. Tidak dikirim ke server atau dicatat sebagai riwayat donasi. Preferensi ini dikecualikan dari backup/transfer Android. / The optional reminder uses only local scheduling preferences: first-use time, foreground-session count (capped at 10), last reminder time and opt-out. These are not sent to a server or treated as donation history, and are excluded from Android backup/device transfer.

## Izin dan kontrol / Permissions and controls

Izin notifikasi, media playback foreground service, jaringan, Bluetooth/perangkat sekitar, mikrofon/tangkapan audio, penyimpanan, dan instalasi APK digunakan sesuai fitur yang tersedia dan versi Android. Pengguna dapat mengubah izin melalui Settings Android. Pengaturan privasi aplikasi menyediakan kontrol riwayat pencarian/pemutaran. / Permissions for notifications, foreground media playback, networking, Bluetooth/nearby devices, microphone/audio capture, storage and APK installation depend on features and Android version. Users can change permissions in Android Settings. App privacy settings provide search/playback history controls.

## Penyimpanan, backup dan penghapusan / Storage, backups and deletion

Data lokal dapat dihapus melalui pengaturan aplikasi yang tersedia atau Clear storage pada Android. Logout/disconnect memutus integrasi akun; pengguna dapat mencabut akses di akun penyedia. Backup yang diekspor pengguna perlu disimpan aman. Android backup/device transfer dapat menyertakan data yang memenuhi syarat; aturan backup mengecualikan secure_settings.xml, datastore pengaturan, WebView, unduhan dan cache tertentu. Penghapusan data lokal tidak otomatis menghapus data di penyedia eksternal atau salinan backup. / Local data can be removed through available app controls or Android Clear storage. Disconnect linked services and revoke access at providers. Protect exported backups. Android backup/device transfer can include eligible data; rules exclude secure_settings.xml, settings datastore, WebView, downloads and certain caches. Local deletion does not automatically remove provider-side data or backup copies.

## Kebijakan pihak ketiga / Third-party policies

- Google: https://policies.google.com/privacy
- Discord: https://discord.com/privacy
- Last.fm: https://www.last.fm/legal/privacy
- GitHub: https://docs.github.com/site-policy/privacy-policies/github-general-privacy-statement

Layanan tambahan memiliki ketentuannya sendiri. / Other providers have their own terms.

## Kontak dan peninjauan / Contact and review

Project repository: https://github.com/bogelproject/MasGelz-Music. Jangan kirim token, log sensitif, password, atau backup melalui issue publik. / Do not post tokens, sensitive logs, passwords or backups in public issues.

Tindak lanjut setelah publikasi: pengelola perlu mengonfirmasi kontak privasi resmi, identitas pengelola, daftar penyedia dan izin penggunaan konfigurasi pihak ketiga, aliran data/retensi aktual, serta persyaratan hukum yang berlaku. / The maintainer still needs to confirm an official privacy contact, operator identity, provider inventory and permission to use third-party configuration, actual data flows/retention, and applicable legal requirements.
