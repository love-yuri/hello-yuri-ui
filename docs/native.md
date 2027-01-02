# 应用入口与原生组件

用三份文件做一张备餐单。食物清单来自 C++，Vue 负责排版。点击任一行，原生按钮触发 Vue 回调，清单上方的备餐状态随之更新。

## 创建工程

在新目录中运行 `yuc create demo`，然后进入 `demo`。把下文三个文件放进 `src/`，替换脚手架生成的 `app.vue`。本指南自身使用手写窗口，示例工程使用 yuc 生成的入口。

多个项目共用框架时，将 `YURI_UI_ROOT` 设为已有框架源码的绝对路径。Windows 上可以在创建项目前运行以下命令。

```powershell
[Environment]::SetEnvironmentVariable('YURI_UI_ROOT', 'C:\love-yuri\pixel-journey', 'User')
yuc create demo
cd demo
```

成功后，输出中会有 `依赖目录：libs/yuri-ui（链接 -> C:\love-yuri\pixel-journey）`。联接中的修改会影响所有使用它的工程，请在各自的应用目录中构建。无效的共享目录会让创建命令以状态码 1 退出，并在错误输出中提示修正 `YURI_UI_ROOT`。

单次使用其他来源可指定 `--repo` 或 `--framework-dir`。本地目录默认创建链接，`--copy` 建立独立副本。指定 `--ref` 时克隆并检出指定版本。未指定来源且未配置共享目录时从 [Yuri UI](https://github.com/love-yuri/yuri-ui) 克隆。已有工程优先使用自身依赖，单独校验组件时也能用共享目录查找元数据。

## src/catalog.cppm

```cpp
export module catalog;
import std;
import yuri.ui;

export namespace catalog {
  struct Meal {
    std::string id;
    std::string name;
    bool operator==(const Meal &) const = default;
  };

  const yuri::ui::Property<std::vector<Meal>> &meals() {
    static const yuri::ui::Property<std::vector<Meal>> items(
      std::vector<Meal>{{"fish", "鳕鱼"}, {"shrimp", "虾仁"}}
    );
    return items;
  }

  yuri::ui::Property<bool> &packed() {
    static yuri::ui::Property<bool> ready(false);
    return ready;
  }

  yuri::ui::dsl::Create Dish(yuri::ui::Expression<std::string> hint,
                              std::function<void()> onClick,
                              yuri::ui::dsl::Create content) {
    return yuri::ui::dsl::Button("").tooltip(hint)
      .content(std::move(content)).on_click(std::move(onClick)).take();
  }
}
```

从模块导出的零参函数返回 `const Property<T>&` 时，`yuc types` 声明只读的 `ReadonlyRef<T>`。返回 `Property<T>&` 时得到可写的 `Ref<T>`。在模板里直接读 `meals` 和 `packed`，脚本读写用 `.value`。记录类型向模板公开字符串、数值和布尔字段。

## src/row.vue

```vue
<script setup lang="ts">
import { type Meal, Dish, packed } from '@app/catalog'
const props = defineProps<{ item: Meal }>()
function toggle(): void { packed.value = !packed.value }
</script>

<template>
  <Dish :hint="props.item.name" @click="toggle">
    <Label>{{ props.item.name }}</Label>
  </Dish>
</template>
```

仅导入类型时也能用别名，例如 `import type { Meal as RowData } from '@app/catalog'`，相应地写成 `defineProps<{ item: RowData }>()`。相同字段名不能让两种不同的原生记录互换。

原生工厂的名称以大写字母开头，返回 `ui::dsl::Create`。参数按以下顺序声明。

| C++ 参数 | 模板中的写法 |
|---|---|
| `Expression<std::string> hint` | `:hint="props.item.name"` 传入必填属性。还支持 `Expression<bool>` 和 `Expression<double>`。 |
| `std::function<void()> onClick` | `@click="toggle"` 绑定无参事件。其他事件也按 `onXxx` 命名。 |
| 末尾可选的 `ui::dsl::Create content` | 声明后必须提供一个默认插槽根节点。多个控件可用 `VBox` 包裹。 |

事件和插槽也会写入类型声明。独立预览器不会加载应用自定义的 C++ 实现，请在原生程序中检查点击和内容挂载。

## src/app.vue

```vue
<app lang="json">
{ "title": "备餐单", "width": 480, "height": 320 }
</app>

<script setup lang="ts">
import { meals, packed } from '@app/catalog'
import Row from './row.vue'
</script>

<template>
  <VBox class="gap-3 p-4">
    <Label>{{ packed ? '已备好' : '准备中' }}</Label>
    <Row v-for="meal in meals" :key="meal.id" :item="meal" />
  </VBox>
</template>
```

普通列表把整行原生记录作为唯一的只读 prop 传给 Vue 子组件时，yuc 可以按键复用实例。保持行上没有额外的索引、事件和条件，数据变化时会更新记录，重排时状态跟随主键。`LazyColumn` 只保留视口和 `overscan` 范围内的行快照。

## 构建和核对输出

```powershell
yuc check src/app.vue --root src
yuc build src/app.vue --root src
yuc plan src/app.vue --root src
yuc types --check
cmake -S . -B build -G Ninja
cmake --build build --target demo
.\build\demo.exe
```

- `check` 成功时退出码为 0。`build` 的摘要包含「入口 main.cpp」，`generated/cppm/` 下有 `app.cppm`、`row.cppm`、`main.cpp` 和 `manifest.json`。首次构建时还会写入 `generated/types/app-catalog.d.ts`。
- `plan` 向标准输出写入 JSON。它和清单中的 `main` 指向生成的入口，`modules` 只列两个视图模块。`types --check` 成功时显示「类型声明已同步」。
- `yuc create` 生成的 CMake 使用 `yuri_add_views(demo MAIN FILES src/app.vue ROOT "${CMAKE_CURRENT_SOURCE_DIR}/src")`。单配置生成器未指定构建类型时默认使用 Release。已有手写入口时省略 `MAIN`，只链接视图。
- `build`、`plan` 和写出源码的 `watch` 可用 `--no-main` 跳过入口。`--single` 或只间接导入 `app.vue` 也跳过入口。换用空的输出目录检查结果，旧文件不会被这个开关删除。

## 自定义窗口和服务

只有 `app.vue` 可声明一个 `<app lang="json">`，它与独立的 `<preview>` 配置互不影响。省略窗口配置时，生成入口会创建 720 × 480 的普通窗口并挂载根组件。宽高必须是正整数。

如果应用已有原生窗口和服务，可用下面的配置替换备餐单的 `<app>` 块。先提供两个模块的实现，再编译应用。

```vue
<app lang="json">
{
  "window": { "module": "main_window", "type": "MainWindow" },
  "services": [{ "module": "demo.store", "type": "demo::Store" }]
}
</app>
```

`module` 是模块名，`type` 是该模块导出的限定类型名。入口按声明顺序注册不重复的单例服务，窗口销毁后逆序移除。自定义窗口需要无参构造，自行设置标题、尺寸并挂载视图。此时同时填写 `title`、`width` 或 `height` 会在 `check` 阶段触发 `INVALID_APP`。
