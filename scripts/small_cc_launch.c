/* Blood starts its C compiler as a program whose name must contain "clang". This one runs
   `python small_cc.py ARGS...`; scripts/build_small.py compiles it. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <windows.h>

/* Blood keys its object cache on this program's bytes, so they must change with small_cc.py. */
const char *volatile rev = "small_cc " REV;

int main(void) {
    static char line[32768];
    const char *rest = GetCommandLineA();
    if (*rest == '"') rest = strchr(rest + 1, '"') + 1;
    else while (*rest && *rest != ' ') rest++;
    if (snprintf(line, sizeof line, "\"%s\" \"%s\"%s", getenv("SMALL_CC_PYTHON"), getenv("SMALL_CC_PY"), rest) >= (int)sizeof line) return 98;
    if (!*rev) return 97;
    STARTUPINFOA si = {sizeof si};
    PROCESS_INFORMATION pi;
    if (!CreateProcessA(NULL, line, NULL, NULL, TRUE, 0, NULL, NULL, &si, &pi)) return 99;
    WaitForSingleObject(pi.hProcess, INFINITE);
    DWORD code = 1;
    GetExitCodeProcess(pi.hProcess, &code);
    return (int)code;
}
