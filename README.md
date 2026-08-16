# Email System Generator

Generator identitas email **lokal/simulasi** untuk Python, Termux/Android, dan terminal komputer.

## Fitur

- Maksimal **5** identitas per penggunaan.
- Cooldown **5 jam** setelah generator digunakan.
- Dibuat menggunakan Python.
- Disediakan contoh versi JavaScript dan C++.
- Tidak membuat akun email sungguhan.
- Tidak mengirim email, OTP, atau spam.
- Identitas memakai domain `example.local`.

## Instalasi di Termux

```bash
pkg update && pkg upgrade
pkg install python git
git clone https://github.com/saputraandika28358-sudo/Email-Generate.git
cd email-system-generator
python run.py
```

> Ganti `https://github.com/username/email-system-generator.git` dengan URL repository GitHub milikmu.

## Instalasi di komputer

Pastikan Python 3 sudah terpasang.

```bash
git clone https://github.com/username/email-system-generator.git
cd email-system-generator
python run.py
```

Di beberapa Linux/macOS, gunakan:

```bash
python3 run.py
```

## JavaScript

Membutuhkan Node.js:

```bash
node generator.js 5
```

## C++

Kompilasi:

```bash
g++ generator.cpp -o generator
./generator
```

## Catatan

Project ini sengaja hanya membuat identitas email simulasi. `@example.local` bukan mailbox publik dan tidak dapat menerima email dari internet.

## Lisensi

MIT License.
