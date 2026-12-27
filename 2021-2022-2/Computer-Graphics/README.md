# Computer Graphics / 计算机图形学

[Year 2 · Term 2 / 大二下](../README.md) · [All terms / 全部学期](../../README.md)

## Study files / 学习资料

| File / 文件 | Format / 格式 | Source / 来源 |
| --- | --- | --- |
| [Vectors, cameras, shading and projection / 向量、相机、着色与投影笔记](Reports/graphics-notes.pdf) | PDF | Study copy / 公开副本 |
| [Perspective projection and a two-link model / 透视投影与两段式关节模型](camera.pdf) | PDF | Adaptation / 改编 |

The English report covers projection and shading. The bilingual exercise shows a virtual image plane and two connected links. The keyboard table below describes the local robot project.

英文原稿涉及投影和着色。双语练习说明虚拟像平面和两段式关节。下方按键表对应本地机器人项目。

## Course notes / 课程说明

The local July project uses OpenGL and GLUT to animate a jointed robot. These controls come from the keyboard function in the source file.

| Keys / 按键 | Joint or motion / 关节或动作 |
| --- | --- |
| `q` / `a` | Shoulder 2 / 肩关节 2 |
| `w` / `s` | Shoulder 1 / 肩关节 1 |
| `Q` / `A` | Elbow 2 / 肘关节 2 |
| `W` / `S` | Elbow 1 / 肘关节 1 |
| `d` / `g` | Body rotation / 身体旋转 |
| `r` / `f` | Body tilt / 身体倾斜 |

The keys are case-sensitive. Compare the motion of the forearm when you move the shoulder and the elbow separately.

本地七月项目用 OpenGL 和 GLUT 驱动关节机器人。按键区分大小写。分别转动肩部和肘部，比较前臂随上级关节运动的方式。
