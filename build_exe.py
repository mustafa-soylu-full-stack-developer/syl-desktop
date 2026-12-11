#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
build_exe.py — SYL icin PyInstaller exe olusturur.
Versiyon   : 2.65
Gelistirici: Mustafa SOYLU
"""
import subprocess, sys, os

def build():
    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'syl'))
    if not os.path.isdir(repo_root):
        print(f"SYL reposu bulunamadi: {repo_root}")
        print("Once 'git clone https://github.com/mustafa-soylu-full-stack-developer/syl' calistirin")
        return False
    cmd = [
        sys.executable, '-m', 'PyInstaller',
        '--onefile',
        '--name', 'syl',
        '--add-data', f'{repo_root}/src:src',
        os.path.join(repo_root, 'syl_motor.py')
    ]
    print('Derleniyor:', ' '.join(cmd))
    result = subprocess.run(cmd, cwd=repo_root)
    return result.returncode == 0

if __name__ == '__main__':
    success = build()
    print('OK — dist/syl oluşturuldu' if success else 'HATA')
