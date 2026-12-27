# The original bounded queues / 有界队列原稿

Compare this source with the [tested study version](../producer-consumer.cpp). Locate the shared counters and messages. Check which lock or semaphore covers each operation. Use the study version for the run instructions.

请与[验证过的学习版](../producer-consumer.cpp)对读。找出共享计数和输出语句，核对各操作对应的锁或信号量。运行步骤适用于学习版。

## Archived listing / 原代码

~~~cpp
#include <bits/stdc++.h>
#include <iostream>
#include <queue>
#include <Windows.h>
#include <unordered_map>

using namespace std;

static const int PRODUCER_SIZE =  2;
static const int CONSUMER_SIZE =  3;
static const int QUEUE_SIZE    = 10;
static const int POOL_SIZE     =  6;

static HANDLE event = NULL;
static queue<int> bufferQueuePool[POOL_SIZE];
static CRITICAL_SECTION queueMutex[POOL_SIZE];
static CRITICAL_SECTION coutMutex;
static HANDLE semEmpty[POOL_SIZE];
static HANDLE semFull[POOL_SIZE];
static int goodsNum = 0;
unordered_map <DWORD, int> id;

DWORD WINAPI ProducerThread() {

	for (int i = 0; i < 12; i++) {
		if (WAIT_TIMEOUT != WaitForSingleObject(event, 0))
			break;

		DWORD emptyPoolId = WaitForMultipleObjects(POOL_SIZE,semEmpty, false, INFINITE);

		EnterCriticalSection(&queueMutex[emptyPoolId - WAIT_OBJECT_0]);
		bufferQueuePool[emptyPoolId - WAIT_OBJECT_0].push(goodsNum++);

		EnterCriticalSection(&coutMutex);
		SetConsoleTextAttribute(GetStdHandle(STD_OUTPUT_HANDLE), FOREGROUND_INTENSITY | FOREGROUND_RED);
		cout << "\n【 生产者 】 " << id[GetCurrentThreadId()] << " 正在生产 " << bufferQueuePool[emptyPoolId - WAIT_OBJECT_0].back() << " 号商品\n放在了 "<<emptyPoolId - WAIT_OBJECT_0 << " 号缓冲区 " << endl;
		LeaveCriticalSection(&coutMutex);

		LeaveCriticalSection(&queueMutex[emptyPoolId - WAIT_OBJECT_0]);
		ReleaseSemaphore(semFull[emptyPoolId - WAIT_OBJECT_0], 1, NULL);
	}

	return 0;
}

DWORD WINAPI ConsumerThread() {

	for (int i = 0; i < 8; i++) {

		if (WAIT_TIMEOUT != WaitForSingleObject(event, 0))
			break;

		DWORD fullPoolId = WaitForMultipleObjects(POOL_SIZE, semFull, false, INFINITE);

		EnterCriticalSection(&queueMutex[fullPoolId - WAIT_OBJECT_0]);

		EnterCriticalSection(&coutMutex);

		  SetConsoleTextAttribute(GetStdHandle(STD_OUTPUT_HANDLE),FOREGROUND_INTENSITY | FOREGROUND_GREEN);
		cout << "\n【 消费者 】 " << id[GetCurrentThreadId()] << " 正在消费 " << bufferQueuePool[fullPoolId - WAIT_OBJECT_0].front() << " 号商品\n该商品从 " << fullPoolId - WAIT_OBJECT_0 << " 号缓冲区取得 " << endl;
		LeaveCriticalSection(&coutMutex);

		bufferQueuePool[fullPoolId - WAIT_OBJECT_0].pop();
		LeaveCriticalSection(&queueMutex[fullPoolId - WAIT_OBJECT_0]);
		ReleaseSemaphore(semEmpty[fullPoolId - WAIT_OBJECT_0], 1, NULL);
	}

	return 0;
}

int main(void) {
	HANDLE ThreadArray[CONSUMER_SIZE + PRODUCER_SIZE];
	InitializeCriticalSection(&coutMutex);
	event = CreateEvent(NULL, true, false, NULL);

	for (int i = 0; i < POOL_SIZE; i++) {
		InitializeCriticalSection(&queueMutex[i]);
		semEmpty[i] = CreateSemaphore(NULL, QUEUE_SIZE, QUEUE_SIZE, NULL);
		semFull[i] = CreateSemaphore(NULL, 0, QUEUE_SIZE, NULL);
	}

	for (int i = 0; i < PRODUCER_SIZE; i++) {
		DWORD tid;
		ThreadArray[i] = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)ProducerThread, NULL, 0, &tid);
		pair <DWORD, int> pa;
		pa.first = tid;
		pa.second = i + 1;
		id.insert(pa);
	}

	for (int i = 0; i < CONSUMER_SIZE; i++) {
		DWORD tid;
		ThreadArray[PRODUCER_SIZE + i] = CreateThread(NULL, 0, (LPTHREAD_START_ROUTINE)ConsumerThread, NULL, 0, &tid);
		pair <DWORD, int> pa;
		pa.first = tid;
		pa.second = i + 1;
		id.insert(pa);
	}

	Sleep(6000);
	SetEvent(event);
	WaitForMultipleObjects(PRODUCER_SIZE + CONSUMER_SIZE, ThreadArray, TRUE, INFINITE);

	for (int i = 0; i < PRODUCER_SIZE + CONSUMER_SIZE; i++)
		CloseHandle(ThreadArray[i]);

	CloseHandle(semEmpty);
	CloseHandle(semFull);
	CloseHandle(event);
	for (int i = 0; i < POOL_SIZE; i++) {

		DeleteCriticalSection(&queueMutex[i]);
	}

	SetConsoleTextAttribute(GetStdHandle(STD_OUTPUT_HANDLE),FOREGROUND_INTENSITY | FOREGROUND_RED | FOREGROUND_GREEN | FOREGROUND_BLUE);
	system("pause");
	return 0;
}
~~~
