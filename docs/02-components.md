# 组件

## 原生布局 · VBox

父容器决定子控件的排列方向。组合横向和纵向布局就能搭出两行菜单。

**动手** 看标题和下方三项的排列

[boxes.vue](../src/demos/boxes.vue)

| 写法 | 说明 |
|---|---|
| `VBox` | 子节点从上到下排列，适合页面、表单和成组的文字。 |
| `HBox` | 子节点从左到右排列，适合一行操作按钮或工具栏。 |
| `spacing` | 直接写 spacing="12" 可以设置相邻项间距，与 gap-3 等效。 |
| `Label` | 显示单行文本。空间不足时会省略，长内容可放进横向滚动区。 |

> 原生标签可以直接使用。局部自定义组件需要在 script setup 中导入。

## 按钮变体 · Button

给操作分出主次，重要的确认动作使用醒目的底色，辅助操作可以只显示文字。

**动手** 移到不同按钮上观察悬停

[buttons.vue](../src/demos/buttons.vue)

| 写法 | 说明 |
|---|---|
| `Primary` | 使用主题强调色，适合最重要的操作。 |
| `Default` | 省略 variant 时使用默认变体，可以承担次要操作。 |
| `Ghost` | 背景透明，悬停时提供反馈，适合工具栏和导航。 |
| `enabled` | 设为 false 后停止响应点击。绑定布尔值即可随状态禁用。 |

> variant 需要静态指定。要跟随状态切换颜色，可以用对象形式的 :class。

## 局部滚动 · ScrollArea

限制一块区域的高度，让长列表自己滚动。外面的标题和操作区会留在原位。

**动手** 在清单上滚动，找到午睡

[scroll_demo.vue](../src/demos/scroll_demo.vue)

| 写法 | 说明 |
|---|---|
| `height` | 82 个逻辑像素限制可见区域。内容不足时滚动条自动隐藏。 |
| `spacing` | 在可见子项之间留出 7 个逻辑像素。 |
| `overflow-x-auto` | 切换横向浏览。overflow-auto 允许横向和纵向同时滚动。 |
| `:reset-key` | 绑定文件名等字符串。标识变化时回到左上角，同一文件保留位置。 |

> 内层滚动到边界后，滚轮会继续传给外层。右边的源码区也使用这个控件。

## 组件基础 · import

把重复的界面拆进一个 .vue 文件。在父组件里使用两次，就能创建两个实例。

**动手** 分别点击左右两只爪子

[instances.vue](../src/demos/instances.vue) · [paw.vue](../src/demos/paw.vue)

| 写法 | 说明 |
|---|---|
| `默认导入` | 用相对路径导入 paw.vue，导入名 Paw 就是模板里的组件名。 |
| `独立状态` | 每个实例都会创建自己的 ref，左边的计数不会修改右边。 |
| `局部样式` | 父组件负责摆放子组件。子组件内部的样式由它自己的 scoped 块控制。 |
| `文件依赖` | yuc 会跟随导入编译子组件，不需要手动把每个文件加进 CMake。 |

> 点右上角的关联文件查看 Paw。复制多文件示例时，请按显示的文件名分别保存。

## 传递属性 · defineProps

父组件拥有等级数据，子组件只读并显示它。升级后，新值会沿着绑定传给子组件。

**动手** 升级后切到关联文件看声明

[props_demo.vue](../src/demos/props_demo.vue) · [badge.vue](../src/demos/badge.vue)

| 写法 | 说明 |
|---|---|
| `defineProps` | 使用内联对象声明属性名和类型，每个组件只声明一次。 |
| `name="橘子"` | 直接传入固定字符串。必需属性漏传时会收到编译诊断。 |
| `:level="level"` | 冒号右侧读取父级数值状态。父级修改后，子组件同步显示新值。 |
| `可选字段` | 用问号声明可选字段，例如 level?: number，缺省使用类型默认值。 |

> 脚本用 props.level，模板可直接写 level。子组件不能给只读属性赋值。

## 解构属性 · toRefs

给属性换一个更贴近使用场景的名字，同时保留它和父组件之间的响应式连接。

**动手** 改变称呼，观察别名跟着更新

[prop_refs.vue](../src/demos/prop_refs.vue) · [nick.vue](../src/demos/nick.vue)

| 写法 | 说明 |
|---|---|
| `toRefs(props)` | 把已声明的属性转换成只读引用，从中解构需要的字段。 |
| `title: nick` | 从 title 读取数据，在当前文件里使用 nick 这个局部名字。 |
| `{{ nick }}` | 模板中按普通 ref 的方式自动解包，脚本中读取 nick.value。 |
| `只读限制` | 解构不会复制成可写状态。需要修改时由父组件处理。 |

> 当前支持顶层 const 解构 toRefs(props)，普通对象解构不能代替这一写法。

## 组件事件 · defineEmits

子组件决定何时发出事件，父组件决定收到事件后更新什么内容。

**动手** 轻摇铃铛，观察父级计数

[emit_demo.vue](../src/demos/emit_demo.vue) · [bell.vue](../src/demos/bell.vue)

| 写法 | 说明 |
|---|---|
| `defineEmits` | 在子组件里声明事件和参数元组，空元组表示没有参数。 |
| `emit('ring')` | 点击后发出 ring 事件。子组件不必知道计数保存在什么地方。 |
| `@ring="hear"` | 父组件收到通知后调用无参函数 hear，把计数加一。 |
| `类型检查` | 事件名、参数数量和参数类型需要与子组件声明一致。 |

> 普通处理器不自动接收 emit 参数。传回数值可用下一节的具名 v-model。

## 组件双向绑定 · v-model

具名 v-model 把一个只读属性和对应的更新事件配成一对，状态仍由父组件保存。

**动手** 点击开关，再对照两个文件

[components.vue](../src/demos/components.vue) · [toggle_chip.vue](../src/demos/toggle_chip.vue)

| 写法 | 说明 |
|---|---|
| `v-model:checked` | 把父组件的 light 引用连接到子组件的 checked 属性。 |
| `checked` | 子组件从 props.checked 读取当前开关状态。 |
| `update:checked` | 事件携带一个新的布尔值。父组件收到后自动写回 light。 |
| `默认名称` | 未指定参数时，对应的属性和事件是 modelValue 和 update:modelValue。 |

> 两份文件里的属性类型和事件参数类型必须一致。需要写入的父级目标必须是可写引用。