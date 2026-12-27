// Lab 2. Bounded queues on Windows / 实验 2 Windows 有界队列
// Study version. Each producer adds 12 items. Each consumer removes 8 items.
#include <windows.h>
#include <cstdio>
#include <queue>

constexpr int producers = 2;
constexpr int consumers = 3;
constexpr int poolSize = 6;
constexpr int queueSize = 10;
constexpr int producedPerThread = 12;
constexpr int consumedPerThread = 8;
static_assert(producers * producedPerThread == consumers * consumedPerThread,
              "The two item counts must agree.");

std::queue<int> items[poolSize];
CRITICAL_SECTION locks[poolSize], outputLock;
HANDLE emptySlots[poolSize], fullSlots[poolSize];
volatile LONG nextId = 0;
volatile LONG count = 0;

void check(BOOL ok) {
    if (!ok) {
        std::fprintf(stderr, "Windows error %lu\n", GetLastError());
        ExitProcess(1);
    }
}

int take(HANDLE* slots) {
    const DWORD result = WaitForMultipleObjects(poolSize, slots, FALSE, INFINITE);
    check(result < WAIT_OBJECT_0 + poolSize);
    return static_cast<int>(result - WAIT_OBJECT_0);
}

DWORD WINAPI produce(void*) {
    for (int n = 0; n < producedPerThread; ++n) {
        const int i = take(emptySlots);
        EnterCriticalSection(&locks[i]);
        items[i].push(InterlockedIncrement(&nextId));
        LeaveCriticalSection(&locks[i]);
        check(ReleaseSemaphore(fullSlots[i], 1, nullptr));
    }
    return 0;
}

DWORD WINAPI consume(void*) {
    for (int n = 0; n < consumedPerThread; ++n) {
        const int i = take(fullSlots);
        EnterCriticalSection(&locks[i]);
        const int value = items[i].front();
        items[i].pop();
        LeaveCriticalSection(&locks[i]);
        check(ReleaseSemaphore(emptySlots[i], 1, nullptr));
        InterlockedIncrement(&count);
        EnterCriticalSection(&outputLock);
        std::printf("queue=%d item=%d\n", i, value);
        LeaveCriticalSection(&outputLock);
    }
    return 0;
}

int main() {
    InitializeCriticalSection(&outputLock);
    for (int i = 0; i < poolSize; ++i) {
        InitializeCriticalSection(&locks[i]);
        emptySlots[i] = CreateSemaphore(nullptr, queueSize, queueSize, nullptr);
        check(emptySlots[i] != nullptr);
        fullSlots[i] = CreateSemaphore(nullptr, 0, queueSize, nullptr);
        check(fullSlots[i] != nullptr);
    }

    HANDLE threads[producers + consumers];
    for (int i = 0; i < producers + consumers; ++i) {
        const auto worker = i < producers ? produce : consume;
        threads[i] = CreateThread(nullptr, 0, worker, nullptr, 0, nullptr);
        check(threads[i] != nullptr);
    }
    check(WaitForMultipleObjects(producers + consumers, threads, TRUE, INFINITE)
          == WAIT_OBJECT_0);
    for (auto thread : threads) {
        check(CloseHandle(thread));
    }
    for (int i = 0; i < poolSize; ++i) {
        check(CloseHandle(emptySlots[i]));
        check(CloseHandle(fullSlots[i]));
        DeleteCriticalSection(&locks[i]);
        if (!items[i].empty()) {
            return 1;
        }
    }
    DeleteCriticalSection(&outputLock);
    std::printf("produced=%ld consumed=%ld\n", nextId, count);
    return count == producers * producedPerThread && count == nextId ? 0 : 1;
}
