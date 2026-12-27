# Windows directory copy / Windows 目录复制

Read the source as a historical example. The program can write to an existing file. It may leave bytes from an older, longer destination file. Compare the order of enumeration and the checks on read and write results.

下方保留原始实验代码，供阅读。程序可能写入已有文件。若旧目标文件较长，末尾可能残留原有内容。请比较目录枚举顺序，检查读写结果的处理。

## Archived listing / 原代码

~~~cpp
#include <bits/stdc++.h>

#include<windows.h>
#include<cstdio>
#include<cstdlib>
#include<cstring>
#include<iostream>
#include<windowsx.h>
#include <winnt.h>

using namespace std;

#define PATH_SIZE 512
#define BUFSIZE 1024

void CopyFile(char* OldPath, char* NewPath) {

	WIN32_FIND_DATA lpFindData;
	HANDLE hFind = FindFirstFile(OldPath, &lpFindData);

	HANDLE hOldFile = CreateFile(
		OldPath,
		GENERIC_READ | GENERIC_WRITE,
		FILE_SHARE_READ,
		NULL,
		OPEN_ALWAYS,
		FILE_ATTRIBUTE_NORMAL,
		NULL);

	HANDLE hNewFile = CreateFile(
		NewPath,
		GENERIC_READ | GENERIC_WRITE,
		FILE_SHARE_READ,
		NULL,
		OPEN_ALWAYS,
		FILE_ATTRIBUTE_NORMAL,
		NULL);

	if (hNewFile != INVALID_HANDLE_VALUE && hOldFile != INVALID_HANDLE_VALUE) {
		char buffer[BUFSIZE];
		DWORD dwxfer(0);

		while (true) {
			ReadFile(
				hOldFile,
				buffer,
				BUFSIZE,
				&dwxfer,
				NULL);

			WriteFile(
				hNewFile,
				buffer,
				dwxfer,
				&dwxfer,
				NULL);
			if (dwxfer != BUFSIZE) break;
		}

		SetFileTime(
			hNewFile,
			&lpFindData.ftCreationTime,
			&lpFindData.ftLastAccessTime,
			&lpFindData.ftLastWriteTime);
		SetFileAttributes(NewPath, lpFindData.dwFileAttributes);
	}
	CloseHandle(hNewFile);
	CloseHandle(hOldFile);
	hOldFile = INVALID_HANDLE_VALUE;
	hNewFile = INVALID_HANDLE_VALUE;
}

BOOL IsChildDir(WIN32_FIND_DATA& lpFindData) {
	return (
		((lpFindData.dwFileAttributes &
			FILE_ATTRIBUTE_DIRECTORY) != 0) &&
		(lstrcmp(lpFindData.cFileName, __TEXT(".")) != 0) &&
		(lstrcmp(lpFindData.cFileName, __TEXT("..")) != 0));
}

void MyCp(char* OldPath, char* NewPath) {
	char old_path[PATH_SIZE], new_path[PATH_SIZE];
	WIN32_FIND_DATA lpFindData;
	lstrcpy(old_path, OldPath);
	lstrcpy(new_path, NewPath);
	strcat(old_path, "/*.*");
	HANDLE hFindData;
	BOOL hFound = 0;
	hFindData = FindFirstFile(old_path, &lpFindData);
	if (hFindData != INVALID_HANDLE_VALUE) {

		while ((hFound = FindNextFile(hFindData, &lpFindData)) != 0) {

			lstrcpy(old_path, OldPath);
			lstrcpy(new_path, NewPath);
			lstrcat(old_path, "/");;
			lstrcat(new_path, "/");
			lstrcat(old_path, lpFindData.cFileName);
			lstrcat(new_path, lpFindData.cFileName);

			if (IsChildDir(lpFindData)) {
				printf("Child directory:%s begain copy\n", lpFindData.cFileName);
				CreateDirectory(new_path, NULL);
				MyCp(old_path, new_path);

				HANDLE hDirFile = CreateFile(
					new_path,
					GENERIC_WRITE | GENERIC_READ,
					FILE_SHARE_READ,
					NULL,
					OPEN_EXISTING,
					FILE_FLAG_BACKUP_SEMANTICS,
					NULL);
				SetFileTime(
					hDirFile,
					&lpFindData.ftCreationTime,
					&lpFindData.ftLastAccessTime,
					&lpFindData.ftLastWriteTime);
				SetFileAttributes(new_path, lpFindData.dwFileAttributes);
				CloseHandle(hDirFile);
				hDirFile = INVALID_HANDLE_VALUE;
				printf("Child directory:%s copy finished.\n", lpFindData.cFileName);
			}
			else {
				CopyFile(old_path, new_path);
				cout << "Filename:" << lpFindData.cFileName << "Copy finished!" << endl;
			}
		}
	}
	else {
		cout << "Finding file ERROR!" << endl;
		exit(-1);
	}
	CloseHandle(hFindData);
	hFindData = INVALID_HANDLE_VALUE;
}

int main(int argc, char* argv[]) {
	WIN32_FIND_DATA lpFindData, lpFindNewData;
	HANDLE hFindFile;

	if (argc != 3) {
		cout << "Input parameters are ERROR!" << endl;
		exit(-1);
	}

	if ((hFindFile = FindFirstFile(argv[1], &lpFindData)) == INVALID_HANDLE_VALUE) {
		cout << "Finding source file ERROR!" << endl;
		exit(-1);
	}

	if (FindFirstFile(argv[2], &lpFindNewData) == INVALID_HANDLE_VALUE) {
		CreateDirectory(argv[2], NULL);
		cout << "Creating directory successfully" << endl;
	}
	MyCp(argv[1], argv[2]);
	HANDLE hDirFile = CreateFile(
		argv[2],
		GENERIC_WRITE | GENERIC_READ,
		FILE_SHARE_READ,
		NULL,
		OPEN_EXISTING,
		FILE_FLAG_BACKUP_SEMANTICS,
		NULL);
	SetFileTime(
		hDirFile,
		&lpFindData.ftCreationTime,
		&lpFindData.ftLastAccessTime,
		&lpFindData.ftLastWriteTime);
	SetFileAttributes(argv[2], lpFindData.dwFileAttributes);
	CloseHandle(hDirFile);
	CloseHandle(hFindFile);
	hFindFile = INVALID_HANDLE_VALUE;
	hDirFile = INVALID_HANDLE_VALUE;
	cout << "Copy finished!" << endl;
	return 0;
}
~~~
