# Bossco v2.0 — Termux x86_64, Check Architecture soho

## Tomar upload kora file gulo dekhe ja pelam

| File | Ja pelam |
|---|---|
| `Bossco.py` (20 line) | Shudhu launcher: 64-bit hole `Bossco64.main_menu()`, 32-bit hole `Bossco32.start()` chalato. Kono menu / Check Architecture chilo na. |
| `Bossco64.so` (3.2 MB) | **ELF 64-bit, ARM64 / AArch64 (e_machine 183)** — ARM phone er jonno |
| `Bossco32.so` (3.6 MB) | **ELF 32-bit, ARM (e_machine 40)** — ARM phone er jonno |
| `LICENSE.bin` | Apache License 2.0 text |
| `README-138a3641.md` | OLD-CLONE install/run instruction |

**Sobcheye guruttopurno kotha:**
Tomar duto `.so` i ARM er. LDPlayer x86_64 Termux e egulo cholbe **na**.
Python `import Bossco64` korle `Exec format error` / ImportError asbe.
Tai ei ZIP e oi ARM `.so` duto dei nai — dile tumi bhabte je cholbe, kintu cholbe na.

Ami oi `.so` duto decode / decompile kori nai. Shudhu `file` ar ELF header
(e_machine) diye architecture check korechi. Notun `Bossco.py` ta ekdom
fresh code — ager MyTool er moto Device Info / Arch Check kore.

## Ei notun version e ki ache

- `Bossco.py` — Main Launcher, notun menu soho
- `check_arch.py` — Check Architecture module
- `_nativeinfo.pyx` + `setup.py` + `build.sh` — Termux e asol x86_64 `.so` bananor jonno
- `requirements.txt`

Menu:

```
1. Run Tool (Device Info)
2. Check Architecture     <-- notun key
3. Check .so Files
0. Exit
```

Option 2 te dekhabe: Machine, Bits, x86_64 kina, ARM64 kina,
Expected .so konta, Android Model / Brand / Version / SDK.

Option 3 te dekhabe: Folder er `Bossco64.so` / `Bossco32.so` konta
ARM64 / ARM32 / x86_64, ar bortoman device e cholbe kina.

## Termux e chalao

```bash
pkg update -y
pkg install python unzip -y
termux-setup-storage

cd /sdcard/Download
unzip Bossco-x86_64.zip
cd Bossco-x86_64
python Bossco.py
```

## Asol x86_64 Bossco64.so banabe jebhabe

```bash
bash build.sh
```

Ete `_nativeinfo*.so` toiri hobe, ar `Bossco64.so` naam e copy hobe.
Seta asol x86_64 hobe. Tarpor:

```bash
python Bossco.py
# tarpor 3 chap diye Check .so Files koro
# dekhabe: Bossco64.so: x86_64 (64-bit), Cholbe ekhane? Yes
```

## Jodi purono ARM .so gulo ei folder e rakho

Option 3 dekhabe:

```
Bossco64.so: ARM64 / AArch64 (64-bit)
  Cholbe ekhane? No
```

Tokhon bujhbe seta ARM phone er jonno, LDPlayer x86_64 er jonno na.
