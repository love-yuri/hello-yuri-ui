# Tailwind

## 工具类入门 · class

把每种视觉选择写成一个短类名，直接组合在模板中。常用工具类由 yuc 内置解析。

**动手** 从左到右读出标签的四种样式

[tailwind_visual.vue](../src/demos/tailwind_visual.vue)

| 写法 | 说明 |
|---|---|
| `bg-emerald-100` | 用浅绿色填充文字周围的区域。 |
| `text-emerald-700` | 用同一色系的深色阶保证文字在浅底色上清晰。 |
| `rounded-xl` | 把圆角半径设置为 12px。圆角不会裁剪子节点。 |
| `px-4 与 py-2` | 左右各留 16px，上下各留 8px。多个类之间用空白分隔。 |

> 无需安装 Tailwind CLI。这里只实现一组原生工具类，未知类名会触发 UNKNOWN_CLASS。

## 排列方向 · flex

同一组元素可以排成行或列。方向决定了哪个轴分配剩余空间，哪个轴控制侧向对齐。

**动手** 对比三块积木的垂直中心

[tailwind_layout.vue](../src/demos/tailwind_layout.vue)

| 写法 | 说明 |
|---|---|
| `flex` | 把 div 切成横向弹性容器，相当于使用 HBox。 |
| `flex-row` | 显式指定横向。默认的 div 和 VBox 通常按纵向排列。 |
| `flex-col` | 把子项排成一列。与 flex 一起使用时将方向类写在后面。 |
| `items-center` | 让不同高度的方块沿交叉轴居中。gap-3 给它们留出 12px。 |

> 排列方向控制内容布局。需要横向滚动时，还要指定 overflow-x-auto。

## 两轴对齐 · items-*

先找出容器的主轴，再选择对齐工具。纵向容器的交叉轴是水平方向。

**动手** 观察两根色条对齐在哪一边

[tw_axis.vue](../src/demos/tw_axis.vue)

| 写法 | 说明 |
|---|---|
| `items-start / end` | 在交叉轴上靠起点或终点。示例的 items-end 让两条色块右对齐。 |
| `items-center` | 沿交叉轴居中。items-stretch 使直接子节点沿交叉轴拉伸。 |
| `justify-center` | 把整组内容沿主轴居中，前提是容器还有可分配的空间。 |
| `justify-start / end` | 让整组内容沿主轴靠起点或终点排列。 |

> justify-between 当前不可用。左右分组时可以在两组中间放入一个 flex-1 元素。

## 剩余空间 · flex-1

有些元素需要保持固定宽度，另一些要随容器伸缩。把 flex 类写在需要分配空间的子项上。

**动手** 比较固定块和后两块的宽度

[tw_flex.vue](../src/demos/tw_flex.vue)

| 写法 | 说明 |
|---|---|
| `w-52` | 父容器的宽度是 208px。先扣除两段 gap-2，共 16px。 |
| `flex-none` | 不分配额外主轴空间，第一项按 w-10 占 40px。 |
| `flex-1` | 两个子项分配剩下的 152px，各得到 76px。 |
| `flex-auto` | 在当前实现中与 flex-1 一样，伸缩权重为 1。 |

> 需要其他权重时可以显式写 flex="2"。未写弹性权重的子项默认不参与额外空间分配。

## 间距刻度 · gap

gap 只控制相邻子项之间的距离，容器边缘的空白由 padding 控制。

**动手** 比较色块之间和外侧的空白

[tw_gap.vue](../src/demos/tw_gap.vue)

| 写法 | 说明 |
|---|---|
| `gap-2` | 数字乘以 4px，这里产生两段 8px 的内部间隙。 |
| `p-3` | 外圈四边各留出 12px。子项本身的尺寸保持不变。 |
| `gap-0.5` | 允许小数。0.5 对应 2px，gap-px 表示 1px，gap-0 取消间距。 |
| `gap-[10px]` | 方括号可以直接指定长度，适合刻度之间的数值。 |

> 这里使用统一的间距。space-x-*、space-y-* 和 divide-* 暂不支持。

## 内外边距 · p-*

内边距在底色里面，外边距在底色外面。用一对相同底色的文字就能看出差别。

**动手** 看哪一块黄色背景更宽

[tw_space.vue](../src/demos/tw_space.vue)

| 写法 | 说明 |
|---|---|
| `p-* / m-*` | 分别设置四边内边距与外边距，数字都使用 4px 刻度。 |
| `px-* / py-*` | x 对应左右，y 对应上下。示例第一行左右各留 12px。 |
| `mt-* / ml-*` | 第二行的 mt-2 向上留 8px，ml-3 向左留 12px。 |
| `单边与双边` | t、r、b、l 对应上、右、下、左。mx 和 my 可以一次设置两边。 |

> 先写四边简写，再按需要覆盖指定边。负数工具类暂不支持，外边距可改用 scoped CSS。

## 宽与高 · w-*

尺寸和间距沿用相同的数字刻度。方括号内的值则按写出的单位解析。

**动手** 算出三条横线的长度

[tw_size.vue](../src/demos/tw_size.vue)

| 写法 | 说明 |
|---|---|
| `w-20` | 20 个间距单位等于 80px。h-4 把每一条的高度固定为 16px。 |
| `w-[120px]` | 使用显式长度。对应的高度写法为 h-[120px]。 |
| `w-[10rem]` | 默认根字号为 16px，因此最下面的横线宽 160px。 |
| `最小与最大值` | 用 min-width、max-width、min-height 和 max-height 属性限制范围。 |

> w-full、w-1/2 和 h-screen 暂不可用。铺满剩余空间可以用 flex-1。

## 圆角刻度 · rounded

用同样大小的正方形比较圆角。宽高相等时，rounded-full 会得到圆形。

**动手** 从左到右观察三个角的弧度

[tw_radius.vue](../src/demos/tw_radius.vue)

| 写法 | 说明 |
|---|---|
| `rounded-none` | 半径为 0，rounded-sm 为 2px，rounded 默认为 4px。 |
| `rounded-md` | 对应 6px。rounded-lg 对应 8px，rounded-xl 对应 12px。 |
| `rounded-2xl` | 半径为 16px，rounded-3xl 为 24px。自定义可写 rounded-[14px]。 |
| `rounded-full` | 使用足够大的半径。方形变圆形，长方形变胶囊。 |

> 需要把子元素也裁到圆角边界内时，再加上 overflow-hidden。

## 字号刻度 · text-*

同一组 text 工具类既能指定字号，也能指定颜色。一个控件上可以同时使用这两种类。

**动手** 对比标题、正文和说明

[tw_type.vue](../src/demos/tw_type.vue)

| 写法 | 说明 |
|---|---|
| `text-xs / sm` | 对应 12px 和 14px，适合短标签与辅助说明。 |
| `text-base / lg` | 对应 16px 和 18px，适合正文与小标题。 |
| `text-xl / 2xl` | 对应 20px 和 24px。text-3xl、4xl、5xl 依次为 30、36、48px。 |
| `text-[17px]` | 带长度单位会识别为字号。text-[#334155] 会识别为文字颜色。 |
| `水平对齐` | text-left、text-center 和 text-right 分别在标签内左对齐、居中和右对齐。 |

> 字重和字距可以用 scoped CSS 的 font-weight 和 letter-spacing 补充。

## 色板与色阶 · bg-*

同一色系从浅到深排列。把浅色放在大面积背景上，把深色留给文字和操作入口。

**动手** 观察 rose 的五个色阶

[tw_colors.vue](../src/demos/tw_colors.vue)

| 写法 | 说明 |
|---|---|
| `bg-rose-100` | 设置浅色背景。文字颜色使用相同色名配合 text- 前缀。 |
| `50 ～ 950` | 可选 50、100 至 900 的整百值和 950，数字越大通常颜色越深。 |
| `中性色` | 提供 slate、gray、white 和 black，白色与黑色不用附带色阶。 |
| `彩色` | 常用 rose、amber、sky、indigo、violet、emerald 和 teal 等色系。 |

> 没有透明度后缀 /50。需要透明色可以使用八位十六进制颜色或 CSS 的 rgba()。

## 自定义值 · [value]

当预设刻度不合适时，可以把带单位的长度或颜色写进方括号，保持工具类的组合方式。

**动手** 对照深色底和浅色字

[tw_arbitrary.vue](../src/demos/tw_arbitrary.vue)

| 写法 | 说明 |
|---|---|
| `bg-[#262344]` | 十六进制颜色直接用作背景。文字颜色同样可以写 text-[#ffe19a]。 |
| `text-[18px]` | 长度用于字号。rounded-[11px] 则只改变外形。 |
| `px-[18px]` | 左右各留 18px，py-[7px] 让上下空白独立于水平留白。 |
| `calc()` | 可用 gap-[calc(0.25rem*3)] 做长度计算，类名中不要插入空格。 |

> 方括号只对已支持的工具类生效。复杂阴影、渐变和边框请写进 scoped CSS。

## 横向与纵向滚动 · overflow

当所有子项的宽度之和超过可见区域时，横向滚动可以保留它们的自然尺寸。

**动手** 在色块上滚动，找到绿色

[tw_scroll.vue](../src/demos/tw_scroll.vue)

| 写法 | 说明 |
|---|---|
| `overflow-x-auto` | 只允许横向滚动。只有横向溢出时，普通鼠标滚轮也能浏览长行。 |
| `overflow-y-auto` | 限制高度后只允许纵向滚动，适合清单和文章。 |
| `overflow-auto` | 按需启用两个方向。工具类中的 auto 也可以换成 scroll。 |
| `hidden / visible` | overflow-hidden 用于裁剪。overflow-visible 允许内容超出边界。 |

> 滚动方向需要静态指定。HBox 负责横向排列，overflow-x-auto 负责横向浏览。

## 显示与隐藏 · hidden

让类名也能由状态控制。命中 hidden 时，文字会退出布局，按钮会自动移到空白位置。

**动手** 切换静音，留意按钮的位置

[tw_hidden.vue](../src/demos/tw_hidden.vue)

| 写法 | 说明 |
|---|---|
| `hidden` | 对应 display 为 none。控件保留实例，但不占空间，也不会被点击。 |
| `block` | 使用普通布局显示。需要横向排列时用 flex。 |
| `:class` | 对象的键必须能在编译时确定，值是决定是否启用该类的条件。 |
| `v-show` | 只控制显示和隐藏时，可以直接用 v-show 表达正向条件。 |

> hidden 隐藏整个节点。overflow-hidden 只裁剪超出节点轮廓的内容。

## 动态颜色 · :class

在静态颜色之上放两个互斥条件，同一个属性可以根据当前心情选中不同的工具类。

**动手** 切换心情，观察两种文字颜色

[css_dynamic.vue](../src/demos/css_dynamic.vue)

| 写法 | 说明 |
|---|---|
| `text-slate-500` | 提供默认颜色。没有任何动态条件生效时会恢复它。 |
| `text-emerald-600` | awake 为真时使用绿色。带连字符的类名需要用引号括起。 |
| `text-rose-500` | awake 为假时使用玫红色。两个条件都参与计算。 |
| `同级覆盖` | 动态规则可以覆盖同级静态值。多个条件为真时取最后一条。 |

> 运行时不能拼接类名。请把可选类完整写在对象里，确保编译器能够识别。

## 样式优先级 · scoped

同一个元素可以同时使用工具类与组件样式。冲突时逐项判断，其他属性仍会保留。

**动手** 先猜颜色，再对照实际效果

[tw_priority.vue](../src/demos/tw_priority.vue)

| 写法 | 说明 |
|---|---|
| `text-blue-600` | 工具类提供蓝色，组件样式又覆盖了它，最终显示玫红色。 |
| `text-xl` | 没有对应的字号覆盖规则，所以 20px 的字号仍然有效。 |
| `.badge` | scoped 规则比工具类优先。多个本地规则冲突时按样式表顺序处理。 |
| `显式属性` | 控件直接设置的属性优先，例如静态 color 属性可以指定最终文字颜色。 |

> hover:、md: 等变体语法未实现。需要悬停反馈时请使用 scoped CSS 的 :hover。

## 暗色配色 · dark:

在默认配色旁写上暗色主题的前景色与背景色。可同时使用色板和自定义颜色。

**动手** 找出读书灯的两对颜色

[tw_scheme.vue](../src/demos/tw_scheme.vue)

| 写法 | 说明 |
|---|---|
| `dark:text-indigo-100` | 暗色主题下用浅色文字，亮色主题仍用 text-indigo-900。 |
| `dark:bg-[#312951]` | 暗色主题下背景使用指定的十六进制颜色。 |
| `dark: 的范围` | 仅支持 text-*、bg-* 中的颜色值。不能用来切换字号或布局。 |

> 要同时控制多条规则，可在 scoped 样式内使用 @media (prefers-color-scheme: dark)。
