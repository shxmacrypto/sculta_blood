# Blood toolchain for Git Bash on Windows: `source env.sh`
_lad="${LOCALAPPDATA:-$HOME/AppData/Local}"
export PATH="$(cygpath -u "$_lad")/Programs/Blood/bin:$PATH"
export BLOOD_CC="$(cygpath -w "$_lad")\\Programs\\LLVM\\bin\\clang.exe"
export BLOOD_LLVM_BIN="$(cygpath -w "$_lad")\\Programs\\LLVM\\bin"
unset _lad
