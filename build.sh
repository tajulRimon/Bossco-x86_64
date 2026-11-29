#!/data/data/com.termux/files/usr/bin/bash
# Bossco - x86_64 .so Build Script, Termux e chalao: bash build.sh
set -e
echo "=== Bossco x86_64 Build shuru ==="
pkg update -y
pkg install -y python clang
pip install cython setuptools wheel
python setup.py build_ext --inplace
echo "--- Build shesh ---"
ls -lh *.so
# Asol x86_64 .so ke Bossco64.so naam dao
for f in _nativeinfo*.so; do
  if [ -f "$f" ]; then
    cp "$f" Bossco64.so
    echo "Copied $f -> Bossco64.so (x86_64)"
  fi
done
ls -lh Bossco64.so
echo "Ebar python Bossco.py chaliye option 3 diye check koro."
