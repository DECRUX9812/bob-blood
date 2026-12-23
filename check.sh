#!/bin/sh
export HOME=/home/decrux
export PATH="$HOME/.local/blood:$HOME/.local/llvmroot/usr/lib/llvm-21/bin:$PATH"
export LD_LIBRARY_PATH="$HOME/.local/llvmroot/usr/lib/x86_64-linux-gnu:$HOME/.local/llvmroot/usr/lib/llvm-21/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export BLOOD_CC="$HOME/.local/llvmroot/usr/lib/llvm-21/bin/clang"
cd "$(dirname "$0")"
exec blood "$@"
