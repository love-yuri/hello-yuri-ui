# Yuri UI 开发指南

打开应用，试着给橘子喂几条小鱼。每点一次“投喂 +1”，左侧的计数就会加一，对应右侧 [counter.vue](src/demos/counter.vue) 里的 `fish.value++`。

![Vue 响应式数据示例，橘子吃了 3 条小鱼，右侧展示投喂按钮和计数器的源码](docs/images/vue-counter.png)

## 章节导航

从顶部切换章节，在左侧目录选择示例。目录、正文和代码区可以分别滚动。

| 章节 | 可以查到什么 |
|---|---|
| [Vue 基础](docs/01-vue.md) | 响应式数据、模板语法、类与样式绑定、条件渲染、列表、事件和双向绑定 |
| [组件](docs/02-components.md) | 属性、事件、双向绑定、叠放、虚拟列表、锚定弹层和右键菜单 |
| [CSS](docs/03-css.md) | 布局、文字、伪元素、过渡、关键帧、外部样式和主题 |
| [Tailwind](docs/04-tailwind.md) | 间距、字号、对齐、圆角、明暗配色、滚动和覆盖顺序 |
| [工程实践](docs/05-tooling.md) | 校验、预览、导入文本、复制、应用命令和常见诊断 |

[应用入口与原生组件](docs/native.md) 是工程实践的补充，包含需要在独立工程里编译的 C++ 模块、Vue 组件和入口配置。

在 CSS 章节选择“渐变背景”，对照 [css_color.vue](src/demos/css_color.vue) 里的 `linear-gradient`。其中 `110deg` 决定渐变方向，三个色标分别对应色条上的橙色、粉色和紫色。

![CSS 渐变背景示例，左侧展示三色渐变，右侧展示渐变角度和色标，下方解释各参数的用法](docs/images/css-gradient.png)

**复制示例**　点“复制代码”会复制当前文件，保留缩进和空行。遇到“关联文件”按钮时，切换过去另存第二个文件，两者放在同一目录。示例文件都在 [src/demos](src/demos)。预览器会模拟复制操作，Windows 原生应用使用系统剪贴板。

## 运行

工程从 `libs/yuri-ui` 读取框架源码、元数据和类型声明。首次克隆后用 `git submodule update --init libs/yuri-ui` 获取 [Yuri UI](https://github.com/love-yuri/yuri-ui)。如果该路径已经联接到本机共享库，请直接使用现有联接，避免对子模块执行版本切换。在 PATH 已包含 yuc 且已配置 MSVC、CMake 4 和 Ninja 的开发者终端中运行以下命令。

```powershell
yuc check src/app.vue --root src
cmake -S . -B build -G Ninja
cmake --build build
.\build\hello-yuri-ui.exe
```

`yuc build src/app.vue --root src` 或 CMake 构建会把 Vue 生成的模块放到项目根目录的 `generated/cppm/`，把手写 C++ 模块的导出声明放到 `generated/types/`。本指南通过 [src/main.cpp](src/main.cpp) 设置窗口最小尺寸，CMake 省略了 `MAIN`，不会链接自动生成的入口。单独生成视图可运行 `yuc build src/app.vue --root src --no-main`。只更新编辑器提示可以运行 `yuc types`。例如 `src/support/test_export.cppm` 的 `export module test_export` 对应 `import { test } from '@app/test_export'`。框架的 `yuri.platform` 对应 `@yuri/platform`。

只看一个例子时可以直接启动预览。预览器需要已编译的 `yuri-ui-preview`，也可以用环境变量 `YURI_PREVIEW_EXECUTABLE` 指定路径。独立预览器与原生应用的实现范围有差异，文字对齐、悬停提示、组件重建、弹层和原生工厂请在编译后的应用中验证。

```powershell
cmake --build build --target yuri-ui-preview
yuc watch src/demos/counter.vue --root src --preview
yuc snapshot src/app.vue --root src --out build/guide.png
```

## 维护章节

章节正文以 `docs/NN-*.md` 为准，顺序取自文件名和二级标题顺序。每节使用一个标题和短标签、一句介绍、动手提示、一到两个源码链接、说明表格和末尾提示。可复制 [响应式数据](docs/01-vue.md) 的第一节改写。表格两列之间用竖线分隔，内容中请避免竖线。

1. 在 `src/demos/` 新建短小的 Vue 组件。推荐单个文件不超过 16 行，每个文件聚焦一个知识点。
2. 把示例链接写进章节，第一份是可以直接运行的 Vue 主文件，第二份可选，可以是 Vue 或 CSS 文件。保持文件名与导入路径一致。
3. 运行下面的命令，使用 Python 3.9 或更高版本，无需安装第三方包。

```powershell
python tools/sync_guide.py
python tools/sync_guide.py --check
yuc check src/app.vue --root src
```

同步工具只更新 [src/app.vue](src/app.vue) 的三个 `guide:…` 标记区，分别负责目录数据、章节按钮和示例挂载。提交时保留同步结果，日常构建与预览不需要 Python。只修改已登记的示例时不用同步，`?raw` 会让代码区和复制内容跟随真实文件更新。

## 与 Web 版本的区别

章节划分参考 [Vue 官方指南](https://vuejs.org/guide/essentials/class-and-style.html)。Yuri UI 通过 yuc 把组件编译成 C++，文中的支持范围以本地框架和编译器为准。

- 支持 `ref`、对象形式的 `:class`、`v-model` 和局部组件。可在原生容器使用 `#contextmenu`，也可为声明内容参数的原生工厂提供默认插槽。暂不提供通用 Vue 插槽、浏览器 DOM、`:style`、`computed` 或 `watch`。
- CSS 和 Tailwind 只实现原生可用的子集。具体用法见 [CSS](docs/03-css.md) 和 [Tailwind](docs/04-tailwind.md)。

## 许可证

本项目采用 [MIT + NO CLAUDE License (MITNC-1.0)](LICENSE)。许可证第 2 条将 Anthropic、其关联方及为其利益运行的 Claude、Claude Code 等系统排除在授权范围外。第三方组件沿用各自的许可证。
