/*
 * The part of the WebAssembly interface that Blood cannot write itself: Blood has no mutable
 * globals, and the exports keep the C signatures of the old module, which take no state handle.
 * A native build keeps the `@export` functions of the package too, so elsewhere it only defines
 * stubs that let them link.
 */
#ifdef __wasm__
typedef __SIZE_TYPE__ size_t;
typedef unsigned int u32;
typedef unsigned long long u64;

/* The allocator of the Blood runtime. */
void *blood_alloc(size_t len, size_t align);
void blood_free(void *ptr, size_t len);

/* Handle of the Blood state that holds the sessions; zero before the first use. */
static u64 root;
/* The last result, which the caller reads through `sculta_result_*`. */
static unsigned char *result;
static u32 result_len;
static u32 result_is_err;

u64 sc_root(void) { return root; }
void sc_set_root(u64 handle) { root = handle; }

/* Copies `bytes` into the result buffer and returns its length. */
u32 sc_reply(const unsigned char *bytes, size_t len, u32 is_err) {
    if (result) blood_free(result, result_len ? result_len : 1);
    result = blood_alloc(len ? len : 1, 16);
    if (!result) __builtin_trap();
    if (len) __builtin_memcpy(result, bytes, len);
    result_len = (u32)len;
    result_is_err = is_err;
    return result_len;
}

__attribute__((export_name("sculta_alloc"))) void *sculta_alloc(size_t len) {
    void *ptr = blood_alloc(len ? len : 1, 16);
    if (!ptr) __builtin_trap();
    return ptr;
}

__attribute__((export_name("sculta_dealloc"))) void sculta_dealloc(void *ptr, size_t len) {
    if (ptr) blood_free(ptr, len ? len : 1);
}

__attribute__((export_name("sculta_result_ptr"))) const unsigned char *sculta_result_ptr(void) { return result; }
__attribute__((export_name("sculta_result_len"))) u32 sculta_result_len(void) { return result_len; }
__attribute__((export_name("sculta_result_is_err"))) u32 sculta_result_is_err(void) { return result_is_err; }
#else
/* Nothing calls these: the exports are only reachable from a WebAssembly host. */
unsigned long long sc_root(void) { return 0; }
void sc_set_root(unsigned long long handle) { (void)handle; }
unsigned sc_reply(const unsigned char *bytes, __SIZE_TYPE__ len, unsigned is_err) {
    (void)bytes, (void)is_err;
    return (unsigned)len;
}
#endif
