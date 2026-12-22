// LD_PRELOAD shim: the graphics driver moves its own threads to whichever cores share a cache with the caller, outside the cores we were given.
// Refusing those requests keeps every thread on the affinity inherited from taskset.
#define _GNU_SOURCE
#include <pthread.h>
#include <sched.h>
int pthread_setaffinity_np(pthread_t t, size_t n, const cpu_set_t *s) { (void)t; (void)n; (void)s; return 0; }
int sched_setaffinity(pid_t p, size_t n, const cpu_set_t *s) { (void)p; (void)n; (void)s; return 0; }
