#if defined(_WIN64)
/* The load configuration of the program, in place of the one of the C library. Windows gives freed
 * heap pages back to the system from 64 KB on, and the next buffer pays to get them again: 11 to 15%
 * of the time of a boolean. Here they stay with the heap: blocks below 16 MB, 64 MB in all. */
extern unsigned long long __security_cookie;
struct load_config {
    unsigned int size, time_date_stamp, version, flags_clear, flags_set, critical_section_timeout;
    unsigned long long decommit_free_block, decommit_total_free;
    unsigned long long unused[4]; /* lock prefixes, allocation size, virtual memory, affinity */
    unsigned int heap_flags;
    unsigned short service_pack, dependent_load_flags;
    unsigned long long edit_list;
    unsigned long long *security_cookie;
    unsigned char rest[320 - 96];
};
const struct load_config _load_config_used = {
    .size = sizeof(struct load_config),
    .decommit_free_block = 16ull << 20,
    .decommit_total_free = 64ull << 20,
    .security_cookie = &__security_cookie,
};
_Static_assert(sizeof(struct load_config) == 320, "size of IMAGE_LOAD_CONFIG_DIRECTORY64");
#endif
