# 原来在动漫社真的能邂逅美少女！

> **Morinote** · A galgame demo produced by Aoikaze, HUST

![Ren'Py](https://img.shields.io/badge/Ren%27Py-8.5.3-ff69b4)
![Version](https://img.shields.io/badge/version-test__demo-blue)
![Language](https://img.shields.io/badge/language-简体中文-brightgreen)
![Resolution](https://img.shields.io/badge/1920×1080-informational)
![Status](https://img.shields.io/badge/status-开发中-orange)

**当前试玩入口：第二章第一节。** 点击「开始游戏」会按 `C2a → C2b → C2c` 的顺序进入第二章前三节。第一章脚本仍在工程中，可从 IDE 单独预览。第二章目前是静音演出稿，部分立绘、背景和特写使用临时素材。

---

## 目录

- [原来在动漫社真的能邂逅美少女！](#原来在动漫社真的能邂逅美少女)
  - [目录](#目录)
  - [游戏简介](#游戏简介)
  - [已实现系统](#已实现系统)
  - [快速开始](#快速开始)
    - [获取完整工程](#获取完整工程)
    - [使用 Ren'Py Launcher（推荐）](#使用-renpy-launcher推荐)
    - [构建发行版](#构建发行版)
  - [项目结构](#项目结构)
    - [关于仓库内容](#关于仓库内容)
  - [开发进度](#开发进度)
  - [制作人员](#制作人员)
  - [素材与授权说明](#素材与授权说明)
  - [免责声明](#免责声明)
  - [可视化 IDE](#可视化-ide)
    - [Word 剧本导入](#word-剧本导入)

---

## 游戏简介

大一新生风落鸢加入了青枫动漫社的组织部。从第一次在群里打招呼，到跟进萌歌会海报、旁听乐队排练，再到带高中生参观校园，他渐渐认识了社团里的伙伴，也遇到了一个似乎很了解他的女孩。

| 项目 | 内容 |
|---|---|
| 类型 | 日常 / 校园 / 恋爱喜剧，视觉小说 |
| 开发环境 | [Ren'Py](https://www.renpy.org/) 8.5.3 |
| 分辨率 | 1920 × 1080 |
| 语言 | 简体中文 |
| 当前版本 | `test_demo`（开发中，脚本进度至第二章第三节） |
| 平台 | Windows |

---

## 已实现系统

- **手机与通讯录**：点击左上角的手机图标可查看好友、群聊和已发生的对话。剧情聊天与回看共用界面，点击头像可查看名片。个性签名和群公告会随剧情更新，落鸢的主号和小号分别记录消息。
- **社团答题**：第一章的招新摊位接入了随机抽题、翻页、作答和计分，独立预览入口为 `test_quiz`。
- **OVA 与成就**：独立的 OVA 阅读界面可记录完成状态。成就表包含 7 个成就，预留 Steam 对接。
- **音频设置**：音乐、语音和音效可独立调节。界面按钮已预留悬停和点击音效，当前未启用。

---

## 快速开始

### 获取完整工程

图片、音频、字体和 IDE 免安装包由 Git LFS 管理。安装 Git 和 Git LFS 后运行：

```powershell
git lfs install
git clone https://github.com/Kelina-Hertz/Morinote.git
cd Morinote
git lfs pull
```

已经克隆过的工程可在更新后运行 `git lfs pull`。直接下载 GitHub 源码 ZIP 可能只拿到 LFS 指针文件。

### 使用 Ren'Py Launcher（推荐）

1. 从 [Ren'Py 官网](https://www.renpy.org/) 下载 SDK 并解压，建议使用与项目一致的 **8.5.3**。
2. 运行 `renpy.exe`（macOS 为 `renpy.app`）打开 Launcher。
3. 将 Launcher 的「偏好设置 → 项目目录」指向本工程的上一级文件夹。
4. 选择工程文件夹对应的项目，点击「启动项目」。

### 构建发行版

Launcher 中选中项目 → **构建发行版（Build Distributions）** → 勾选目标平台 → **构建**。
发行包的文件筛选规则见 [game/options.rpy](game/options.rpy)。

---

## 项目结构

以下列出常用的脚本入口和素材目录。

```text
Morinote/
├── game/
│   ├── script_c1a.rpy、script_c1b.rpy、script_c1c.rpy  第一章
│   ├── script_c2a.rpy、script_c2b.rpy、script_c2c.rpy  第二章前三节
│   ├── c2b_inserts.rpy、c2c_inserts.rpy               特写与过场动画
│   ├── message.rpy                                    剧情聊天与会话切换
│   ├── message_system.rpy                             消息播放与回复选项
│   ├── contact_system.rpy、contact_ui.rpy              通讯录、聊天记录和人物名片
│   ├── compet_choice.rpy                              答题逻辑及游戏内题库
│   ├── creator_assets/asset_bindings.rpy              素材需求与临时替代映射
│   ├── achievements.rpy                               成就
│   ├── ova.rpy、ova_script.rpy                        OVA 目录与正文
│   ├── screens.rpy、qingfeng_ui.rpy、gui.rpy          界面与样式
│   ├── options.rpy、settings.rpy                       游戏配置与图像定义
│   ├── audio/                                         音乐、配音和音效
│   ├── gui/                                           立绘、场景、头像和界面资源
│   ├── phone/emoji/                                   聊天表情
│   └── scene_photo/                                   校园取景原图
├── compet_choice.xlsx                                 答题题库表格
├── creator/                                           可视化 IDE 与 Windows 免安装包
├── docs/                                              校园背景和界面接入说明
├── tools/                                             资源检查和界面测试工具
└── project.json                                       Ren'Py 工程描述
```

### 关于仓库内容

- 游戏运行时读取 [脚本内题库](game/compet_choice.rpy)，修改 [题库表格](compet_choice.xlsx) 后需要同步更新脚本。
- 校园背景的取景编号和文件对应关系见 [校园背景接入说明](docs/campus-backgrounds.md)。待补素材在 [素材映射表](game/creator_assets/asset_bindings.rpy) 和各节脚本的 `TODO` 中标注。
- 按 [.gitignore](.gitignore) 排除本机存档、运行缓存、日志、编辑器恢复记录和一般编译产物。两个缺少对应源码的 `phone_main` 编译文件作为例外保留。

---

## 开发进度

| 章节 | 剧情与演出 | 脚本入口 |
|---|---|---|
| 第一章 | 三节脚本已完成，含百团招新、答题和社员大会；演出及文字继续打磨 | [C1a](game/script_c1a.rpy) → [C1b1](game/script_c1b.rpy) → [C1c1](game/script_c1c.rpy) |
| 第二章第一节 | 嘉年华筹备、手书对接与例会，已按日期编排 | [C2a](game/script_c2a.rpy) |
| 第二章第二节 | 萌歌会海报、乐队排练与蓝雪视角，已加入手机和演奏特写 | [C2b](game/script_c2b.rpy) |
| 第二章第三节 | 附中研学、楚婕视角与夜间私聊，已加入名单、回忆和车窗镜头 | [C2c](game/script_c2c.rpy) |

当前 [开始游戏入口](game/script_c1a.rpy#L73) 直接跳到第二章。第二章按日期拆分场景，例如 `C2b_0307` 和 `C2c_0413`。预览时可在 IDE 中选择对应的场景标签。

- [x] 第一章三节脚本、第二章前三节演出稿
- [x] 剧情聊天、通讯录、好友申请、群聊、人物名片及消息回看
- [x] 招新答题、成就系统、OVA 阅读模块
- [ ] 补齐第二章的正式立绘、动作差分、背景和特写，接入音乐、音效及配音
- [ ] 完成第一章与第二章的连续流程联调和全程试玩
- [ ] 完成正式 OVA 篇章，替换当前测试篇目

---

## 制作人员

| 职位 | 成员 |
|---|---|
| 总策划 | 小野寺日向 |
| 原案 & 编剧 | HUST基米 |
| 脚本 | 洛鸢羽、HUST基米 |
| 作画 | 枝冬 |
| 美术设计 | Ela |
| 背景 CG | Venwil |
| 音乐 | 洛鸢羽、柯良、ハサミ |
| 制作 | 洛鸢羽、Ela、框 |


---

## 素材与授权说明

- `game/audio/` 下的 BGM 、`game/gui/` 下的美术资源归对应的音乐制作人员与作画人员所有。
- 引擎与运行库版权归 [Ren'Py](https://www.renpy.org/) 项目及其贡献者所有。

---

## 免责声明

本作品纯属虚构。游戏中一切人名、地名、组织名等均为架空设计，与现实无任何关联，如有雷同纯属巧合。
本作品适合 **14 周岁以上**人群，所有登场人物均已年满十八周岁。
制作组保留对游戏内容的最终解释权。

---

## 可视化 IDE

[Morinote IDE](creator/README.md) 支持剧情总图、三轨编辑、角色构图、素材替换和片段试玩。当前 Windows x64 免安装包为 **0.4.3**，版本和校验信息见 [安装包清单](creator/portable/manifest.json)。

按上方步骤获取完整工程后，双击 [启动IDE.cmd](creator/启动IDE.cmd)。首次启动会校验并解压安装包。免安装包内含 Electron、Python 和 Ren’Py 8.5.3。

开发构建说明见 [creator/README.md](creator/README.md#从源码构建)。免安装 ZIP 与校验清单进入 Git；解压缓存、开发依赖和构建目录不提交。

IDE 独立于游戏：可继续使用 Ren’Py Launcher 启动和构建。添加开发工具不会改写游戏文件；之后在 IDE 中保存的剧情和素材配置会写入对应源码。

### Word 剧本导入

提供共享 Skill：[morinote-word-import](.agents/skills/morinote-word-import/SKILL.md)。在 Codex 中打开本仓库并提供 Word 文件，可说：

> 使用 $morinote-word-import 将这个 Word 剧本导入 IDE，保留原文和分支，缺素材使用占位或临时差分

Codex 负责理解剧本和生成原生 RPY；附带工具提取 Word、核对段落来源并刷新 IDE 索引。详细流程见 [IDE README](creator/README.md#使用-codex-导入-word-剧本)。
