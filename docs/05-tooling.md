# 工程实践

## 启动项目 · yuc

从一份小模板开始。先检查源文件，再用预览器观察布局，最后构建原生程序。

**动手** 把示例另存为 src/hello.vue

[quick_start.vue](../src/demos/quick_start.vue)

| 写法 | 说明 |
|---|---|
| `yuc create demo` | 设置 YURI_UI_ROOT 后，新项目的 libs/yuri-ui 默认链接该目录，输出会显示目标路径。 |
| `yuc check` | 在项目根目录运行 yuc check src/hello.vue --root src 检查组件。 |
| `yuc watch` | 运行 yuc watch src/hello.vue --root src --preview，保存后刷新。 |
| `yuc types` | 扫描 C++ 模块导出，更新 generated/types。正常构建也会增量更新。 |
| `yuri_add_views` | 用 MAIN 链接自动生成的入口。保留手写 main.cpp 时省略 MAIN。 |

> 仅 app.vue 可带一个独立的应用配置块。窗口标题、尺寸、原生窗口和服务的完整示例见 docs/native.md。

## 预览与快照 · preview

为单独预览一个组件指定窗口尺寸和标题。嵌进其他页面后，尺寸仍由父布局控制。

**动手** 单独预览此文件查看窗口尺寸

[preview_demo.vue](../src/demos/preview_demo.vue)

| 写法 | 说明 |
|---|---|
| `preview` | 使用 lang="json"。内容必须是合法 JSON，键和字符串都要用双引号。 |
| `width 和 height` | 分别表示预览的逻辑宽高，两者必须为正数。 |
| `props` | 可以在预览数据中为子组件提供测试值，属性名和类型要与声明匹配。 |
| `--time-ms` | 抓取动画快照时可以指定毫秒数。例如 1000 会把动画推进一秒。 |

> 在项目根目录试试 yuc snapshot src/demos/preview_demo.vue --out preview.png。

## 导入源码 · ?raw

给相对路径加上 ?raw，编译器会把文件作为文本嵌入组件。右侧代码区也采用这种方式。

**动手** 查看关联文件，对照左侧源码

[source_file.vue](../src/demos/source_file.vue) · [little.vue](../src/demos/little.vue)

| 写法 | 说明 |
|---|---|
| `默认导入` | 用 import text from './little.vue?raw' 读取同目录文件。 |
| `文本内容` | 按 UTF-8 读取，换行统一为 LF，缩进和空行会保留。 |
| `增量更新` | 修改被引用文件后，Ninja 和 yuc watch 都会重新生成受影响的视图。 |
| `用途` | 适合内置源码与说明文字。普通的 .vue 导入用于创建组件。 |

> 文件内容会进入生成模块与预览数据。只导入可以随程序一起分发的文本。

## 拆分文本 · split

把一段文字按换行拆成数组，一行对应一个 Label。行号来自循环下标，不会混进原文。

**动手** 检查第二行是否保留

[split_text.vue](../src/demos/split_text.vue)

| 写法 | 说明 |
|---|---|
| `split('\n')` | 传入非空的字符串字面量作为分隔符，返回字符串数组。 |
| `连续换行` | 两个相邻的换行符会产生一行空字符串。示例因此显示三行。 |
| `末尾换行` | 最后一个分隔符后面没有文字时，仍然会保留末尾空行。 |
| `:key="i"` | 第一行和第三行相同。固定文本用下标作键，避免重复文字共用一个键。 |

> 当前不接受正则表达式或空分隔符。需要横向阅读长行时配合 overflow-x-auto。

## 系统剪贴板 · clipboard_set_text

在事件处理函数里调用框架命令。根据布尔返回值显示反馈，避免复制失败时仍然提示成功。

**动手** 点击复制问候，查看按钮反馈

[clipboard.vue](../src/demos/clipboard.vue)

| 写法 | 说明 |
|---|---|
| `@yuri/platform` | 从 yuri.platform 导入 clipboard_set_text，函数接收一个字符串。 |
| `返回值` | 系统接收成功时返回 true，剪贴板忙或后端没有实现时返回 false。 |
| `原生运行` | Windows 应用把 UTF-8 文本转换为 Unicode 文本后交给系统。 |
| `预览模式` | 模拟成功并记录复制事件，避免预览脚本改动系统剪贴板。 |

> 左边按钮复制问候语，右边按钮复制当前示例的完整源码。两者使用同一平台能力。

## 调用原生命令 · @app/demo.support

在 C++ 模块中导出函数，Vue 就能通过模块名导入。这个示例调用应用封装的复制函数。

**动手** 点击左侧按钮复制 Yuri UI

[native_api.vue](../src/demos/native_api.vue)

| 写法 | 说明 |
|---|---|
| `模块名` | export module demo.support 对应 @app/demo.support。函数名保留 C++ 拼写。 |
| `函数签名` | yuc 从 copy_text 的声明推导出 source 为 string，返回值为 boolean。 |
| `原生实现` | src/support/demo_support.cppm 调用平台提供的剪贴板接口。 |
| `@preview copyText` | 这条可选的 C++ 注释让预览器模拟复制。原生程序直接调用函数。 |

> 属性引用、记录类型、原生组件和默认插槽的 C++ 与 Vue 示例见 docs/native.md。

## 排查编译错误 · yuc-check

从诊断给出的文件、行号和列号开始，先核对数据声明，再对照模板中的属性与指令。

**动手** 逐行检查数组、主键和类名

[diagnosis.vue](../src/demos/diagnosis.vue)

| 写法 | 说明 |
|---|---|
| `REF_VALUE_REQUIRED` | 在脚本里读取或修改 ref 时需要写 .value，模板内直接用名字。 |
| `UNKNOWN_CLASS` | 检查工具类拼写和当前组件的 scoped 规则，不能运行时拼接类名。 |
| `INVALID_ATTRIBUTE` | 对照控件元数据核对属性类型。动态数值和布尔表达式要用冒号绑定。 |
| `主键诊断` | v-for 要提供唯一的 :key。示例中的三个步骤名称恰好互不相同。 |

> 可以先单独运行 yuc check src/demos/diagnosis.vue --root src，再校验整个入口。
