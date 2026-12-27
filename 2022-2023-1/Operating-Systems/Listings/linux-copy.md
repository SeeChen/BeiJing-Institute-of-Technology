# Linux directory copy / Linux 目录复制

Read the source as a historical example. The destination can be truncated. The fixed path buffers and the write loop need additional checks. Keep this listing separate from any file backup procedure.

下方保留原始实验代码，供阅读。目标文件可能被截断。固定长度的路径缓冲区和写入循环需要补充检查。请勿用于真实备份。

## Archived listing / 原代码

~~~cpp
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include<sys/types.h>
#include<sys/stat.h>
#include<sys/time.h>
#include<fcntl.h>
#include<string.h>
#include<dirent.h>
#include<utime.h>

#define READSIZE 1024
#define LINKPATHLEN 1024

void copyFile(char* oldPath, char* newPath) {
	struct stat statbuf;
	struct utimbuf uTime;
	int oldFD;
	int newFD;
	int dataSize = 0;
	char buffer[READSIZE];

	memset(buffer, 0, sizeof(buffer));

	stat(oldPath, &statbuf);
	newFD = creat(newPath, statbuf.st_mode);

	if((oldFD = open(oldPath,O_RDONLY)) < 0) {
		printf("Open file: %s ERROR!\n", oldPath);
		exit(-1);
	}

	while((dataSize = read(oldFD, buffer, READSIZE)) > 0) {

		write(newFD,&buffer,dataSize);
	}

	uTime.actime = statbuf.st_atime;
	uTime.modtime = statbuf.st_mtime;
	utime(newPath, &uTime);

	close(oldFD);
	close(newFD);
}

void copyLinkFile(char* linkPath, char* newPath) {
	struct stat statbuf;
	struct timeval tv[2];
	char path_buf[LINKPATHLEN];
	memset(path_buf, 0, sizeof(path_buf));
	lstat(linkPath, &statbuf);
	readlink(linkPath, path_buf, LINKPATHLEN);
	if(symlink(path_buf,newPath) == -1) {
		printf("创建链接失败！\n");
		_exit(-1);
	}
	printf("软连接文件复制成功！\n");

	chmod(newPath, statbuf.st_mode);
	tv[0].tv_sec = statbuf.st_atime;
	tv[0].tv_usec=0;
	tv[1].tv_sec=statbuf.st_mtime;
	tv[1].tv_usec=0;
	lutimes(newPath, tv);
}

void myCopy(char *oldPath, char *newPath) {

	struct stat statbuf;
	struct stat copybuf;
	struct utimbuf uTime;
	struct dirent* entry = NULL;
	DIR* dirptr = NULL;
	char old_path[128], new_path[128];

	strcpy(old_path, oldPath);
	strcpy(new_path, newPath);
	dirptr = opendir(old_path);

	while((entry=readdir(dirptr)) != NULL) {

		if(strcmp(entry -> d_name, ".") == 0 || strcmp(entry -> d_name, "..") == 0)
			continue;
		strcpy(new_path, newPath);
		strcpy(old_path, oldPath);
		strcat(old_path, "/");
		strcat(new_path, "/");
		strcat(old_path, entry -> d_name);
		strcat(new_path, entry -> d_name);
		lstat(old_path, &statbuf);

		if(S_ISDIR(statbuf.st_mode)) {
			printf("Director: %s，正在拷贝中...\n", old_path);
			stat(old_path, &copybuf);
			mkdir(new_path, copybuf.st_mode);
			myCopy(old_path, new_path);

			uTime.actime = copybuf.st_atime;
			uTime.modtime = copybuf.st_mtime;
			utime(new_path, &uTime);
			printf("Directory: %s，拷贝完成。n", old_path);
		} else if(S_ISLNK(statbuf.st_mode)) {

			printf("LinkFileName: %s，正在拷贝中...\n", old_path);
			copyLinkFile(old_path,new_path);
		} else {
			printf("FileName: %s，正在拷贝中...\n", old_path);
			copyFile(old_path, new_path);
			printf("FileName: %s，拷贝完成。\n", old_path);
		}
	}
	closedir(dirptr);
}

int main(int arcg,char* argv[]) {

	if(arcg!=3) {
		printf("arcg ERROR!\n");
		exit(-1);
	}

	struct stat statbuf;
	struct utimbuf uTime;
	struct dirent *DR;
	DIR *dirptr_1 = NULL;
	DIR *dirptr_2 = NULL;

	if((dirptr_1 = opendir(argv[1])) == NULL) {
		printf("Open dir ERROR!\n");
		exit(-1);
	}

	if((dirptr_2 = opendir(argv[2])) == NULL) {

		stat(argv[1], &statbuf);
		uTime.actime = statbuf.st_atime;
		uTime.modtime = statbuf.st_mtime;

		if(mkdir(argv[2], statbuf.st_mode) < 0) {
			printf("Create dir ERROR!\n");
			exit(-1);
		}
	} else {
		printf("Filename duplication!\n");
		exit(-1);
	}

	myCopy(argv[1], argv[2]);
	utime(argv[2], &uTime);
	printf("Copy finished!\n");
	closedir(dirptr_1);
	closedir(dirptr_2);
	return 0;
}
~~~
