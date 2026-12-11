# 💻 SYL Desktop — Standalone Executable

[![License](https://img.shields.io/badge/license-MIT-green)](#{})
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)](#{})

> [GitHub](https://github.com/mustafa-soylu-full-stack-developer/syl-desktop) · [SYL Ana Repo](https://github.com/mustafa-soylu-full-stack-developer/syl)

## Türkçe

SYL programlama dilinin PyInstaller ile paketlenmiş, Python gerektirmeyen bağımsız yürütülebilir dosyası.

### Desteklenen Platformlar
| Platform | Dosya | Durum |
|----------|-------|-------|
| Windows 10/11 (64-bit) | `syl-windows-x64.exe` | Planned |
| macOS 12+ (ARM/Intel) | `syl-macos-universal` | Planned |
| Ubuntu 20.04+ (64-bit) | `syl-linux-x64` | Planned |

### Derleme (Build)
```bash
git clone https://github.com/mustafa-soylu-full-stack-developer/syl.git
cd syl
pip install pyinstaller
pyinstaller --onefile --name syl syl_motor.py
# dist/syl (veya dist/syl.exe)
```

### Kullanım
```bash
# Windows
syl.exe ornekler/merhaba.syl

# macOS/Linux  
./syl ornekler/merhaba.syl
```

## English

Standalone executable for the SYL programming language, packaged with PyInstaller.
No Python installation required.

### Build from Source
```bash
pip install pyinstaller
pyinstaller --onefile --name syl syl_motor.py
```

---
[![GitHub](https://img.shields.io/badge/GitHub-mustafa-soylu-full-stack-developer-black?logo=github)](https://github.com/mustafa-soylu-full-stack-developer)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mustafa%20SOYLU-0077B5?logo=linkedin)](https://www.linkedin.com/in/mustafa-soylu-full-stack-developer/)

<sub>Mustafa SOYLU tarafından insanlık adına ücretsiz geliştirilmiştir.</sub>
