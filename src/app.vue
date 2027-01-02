<script setup lang="ts">
import {ref} from 'yuri-ui'
import {copy_text} from '@app/demo.support'
import Cat from './cat.vue'

// guide:catalog:begin
// 本区块由 tools/sync_guide.py 自动生成，请勿手动修改。请编辑 docs/ 下的章节。
import Counter from './demos/counter.vue'
import counterSource from './demos/counter.vue?raw'
import Basics from './demos/basics.vue'
import basicsSource from './demos/basics.vue?raw'
import Interpolation from './demos/interpolation.vue'
import interpolationSource from './demos/interpolation.vue?raw'
import Binding from './demos/binding.vue'
import bindingSource from './demos/binding.vue?raw'
import ClassBind from './demos/class_bind.vue'
import class_bindSource from './demos/class_bind.vue?raw'
import Conditionals from './demos/conditionals.vue'
import conditionalsSource from './demos/conditionals.vue?raw'
import Branching from './demos/branching.vue'
import branchingSource from './demos/branching.vue?raw'
import ShowHide from './demos/show_hide.vue'
import show_hideSource from './demos/show_hide.vue?raw'
import Lists from './demos/lists.vue'
import listsSource from './demos/lists.vue?raw'
import KeyedList from './demos/keyed_list.vue'
import keyed_listSource from './demos/keyed_list.vue?raw'
import Mapping from './demos/mapping.vue'
import mappingSource from './demos/mapping.vue?raw'
import Events from './demos/events.vue'
import eventsSource from './demos/events.vue?raw'
import Model from './demos/model.vue'
import modelSource from './demos/model.vue?raw'
import ScriptTypes from './demos/script_types.vue'
import script_typesSource from './demos/script_types.vue?raw'
import ResetPaw from './demos/reset_paw.vue'
import reset_pawSource from './demos/reset_paw.vue?raw'
import pawSource from './demos/paw.vue?raw'
import Boxes from './demos/boxes.vue'
import boxesSource from './demos/boxes.vue?raw'
import Buttons from './demos/buttons.vue'
import buttonsSource from './demos/buttons.vue?raw'
import ScrollDemo from './demos/scroll_demo.vue'
import scroll_demoSource from './demos/scroll_demo.vue?raw'
import Instances from './demos/instances.vue'
import instancesSource from './demos/instances.vue?raw'
import PropsDemo from './demos/props_demo.vue'
import props_demoSource from './demos/props_demo.vue?raw'
import badgeSource from './demos/badge.vue?raw'
import PropRefs from './demos/prop_refs.vue'
import prop_refsSource from './demos/prop_refs.vue?raw'
import nickSource from './demos/nick.vue?raw'
import EmitDemo from './demos/emit_demo.vue'
import emit_demoSource from './demos/emit_demo.vue?raw'
import bellSource from './demos/bell.vue?raw'
import Components from './demos/components.vue'
import componentsSource from './demos/components.vue?raw'
import toggle_chipSource from './demos/toggle_chip.vue?raw'
import Stacked from './demos/stacked.vue'
import stackedSource from './demos/stacked.vue?raw'
import MealList from './demos/meal_list.vue'
import meal_listSource from './demos/meal_list.vue?raw'
import MealPopup from './demos/meal_popup.vue'
import meal_popupSource from './demos/meal_popup.vue?raw'
import MealMenu from './demos/meal_menu.vue'
import meal_menuSource from './demos/meal_menu.vue?raw'
import CssScope from './demos/css_scope.vue'
import css_scopeSource from './demos/css_scope.vue?raw'
import CssBox from './demos/css_box.vue'
import css_boxSource from './demos/css_box.vue?raw'
import CssSize from './demos/css_size.vue'
import css_sizeSource from './demos/css_size.vue?raw'
import CssFlex from './demos/css_flex.vue'
import css_flexSource from './demos/css_flex.vue?raw'
import CssText from './demos/css_text.vue'
import css_textSource from './demos/css_text.vue?raw'
import CssPalette from './demos/css_palette.vue'
import css_paletteSource from './demos/css_palette.vue?raw'
import CssColor from './demos/css_color.vue'
import css_colorSource from './demos/css_color.vue?raw'
import CssBorder from './demos/css_border.vue'
import css_borderSource from './demos/css_border.vue?raw'
import CssShadow from './demos/css_shadow.vue'
import css_shadowSource from './demos/css_shadow.vue?raw'
import CssClip from './demos/css_clip.vue'
import css_clipSource from './demos/css_clip.vue?raw'
import CssPseudo from './demos/css_pseudo.vue'
import css_pseudoSource from './demos/css_pseudo.vue?raw'
import CssTransform from './demos/css_transform.vue'
import css_transformSource from './demos/css_transform.vue?raw'
import CssFilter from './demos/css_filter.vue'
import css_filterSource from './demos/css_filter.vue?raw'
import CssPress from './demos/css_press.vue'
import css_pressSource from './demos/css_press.vue?raw'
import CssStates from './demos/css_states.vue'
import css_statesSource from './demos/css_states.vue?raw'
import CssMotion from './demos/css_motion.vue'
import css_motionSource from './demos/css_motion.vue?raw'
import CssReduced from './demos/css_reduced.vue'
import css_reducedSource from './demos/css_reduced.vue?raw'
import CssFile from './demos/css_file.vue'
import css_fileSource from './demos/css_file.vue?raw'
import noteCssSource from './demos/note.css?raw'
import CssScheme from './demos/css_scheme.vue'
import css_schemeSource from './demos/css_scheme.vue?raw'
import CssMove from './demos/css_move.vue'
import css_moveSource from './demos/css_move.vue?raw'
import TailwindVisual from './demos/tailwind_visual.vue'
import tailwind_visualSource from './demos/tailwind_visual.vue?raw'
import TailwindLayout from './demos/tailwind_layout.vue'
import tailwind_layoutSource from './demos/tailwind_layout.vue?raw'
import TwAxis from './demos/tw_axis.vue'
import tw_axisSource from './demos/tw_axis.vue?raw'
import TwFlex from './demos/tw_flex.vue'
import tw_flexSource from './demos/tw_flex.vue?raw'
import TwGap from './demos/tw_gap.vue'
import tw_gapSource from './demos/tw_gap.vue?raw'
import TwSpace from './demos/tw_space.vue'
import tw_spaceSource from './demos/tw_space.vue?raw'
import TwSize from './demos/tw_size.vue'
import tw_sizeSource from './demos/tw_size.vue?raw'
import TwRadius from './demos/tw_radius.vue'
import tw_radiusSource from './demos/tw_radius.vue?raw'
import TwType from './demos/tw_type.vue'
import tw_typeSource from './demos/tw_type.vue?raw'
import TwColors from './demos/tw_colors.vue'
import tw_colorsSource from './demos/tw_colors.vue?raw'
import TwArbitrary from './demos/tw_arbitrary.vue'
import tw_arbitrarySource from './demos/tw_arbitrary.vue?raw'
import TwScroll from './demos/tw_scroll.vue'
import tw_scrollSource from './demos/tw_scroll.vue?raw'
import TwHidden from './demos/tw_hidden.vue'
import tw_hiddenSource from './demos/tw_hidden.vue?raw'
import CssDynamic from './demos/css_dynamic.vue'
import css_dynamicSource from './demos/css_dynamic.vue?raw'
import TwPriority from './demos/tw_priority.vue'
import tw_prioritySource from './demos/tw_priority.vue?raw'
import TwScheme from './demos/tw_scheme.vue'
import tw_schemeSource from './demos/tw_scheme.vue?raw'
import QuickStart from './demos/quick_start.vue'
import quick_startSource from './demos/quick_start.vue?raw'
import PreviewDemo from './demos/preview_demo.vue'
import preview_demoSource from './demos/preview_demo.vue?raw'
import SourceFile from './demos/source_file.vue'
import source_fileSource from './demos/source_file.vue?raw'
import littleSource from './demos/little.vue?raw'
import SplitText from './demos/split_text.vue'
import split_textSource from './demos/split_text.vue?raw'
import Clipboard from './demos/clipboard.vue'
import clipboardSource from './demos/clipboard.vue?raw'
import NativeApi from './demos/native_api.vue'
import native_apiSource from './demos/native_api.vue?raw'
import Diagnosis from './demos/diagnosis.vue'
import diagnosisSource from './demos/diagnosis.vue?raw'

const lessons = ref([
  {
    group: "Vue 基础",
    title: "响应式数据",
    tag: "ref",
    intro: "把会改变的值放进 ref。一次点击就能让所有读取它的文字和控件同步更新。",
    action: "点投喂按钮，看鱼的数量变化",
    rows: "ref(0)|用 0 作为初值，编译器会把 fish 推断成数值引用。\nfish.value++|脚本里通过 .value 修改数据，每次投喂让数量加一。\n{{ fish }}|模板会自动读取当前值，数据改变后这段文字也跟着更新。\nconst|固定引用本身。要清零就写 fish.value = 0。",
    tip: "在脚本里漏写 .value 会报 REF_VALUE_REQUIRED。模板里可以直接写 fish。",
    file: "counter.vue",
    extra: "",
    code: counterSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "单文件组件",
    tag: "SFC",
    intro: "一个 .vue 文件对应一个可复用的界面单元。先写模板，等需要交互时再加脚本。",
    action: "对比标题和普通文字的字号",
    rows: "template|放一个根节点。多个控件可以用 VBox 包成一组。\nscript setup|使用 lang=\"ts\" 声明状态和处理函数，纯展示页可以省略。\nstyle scoped|类名只作用于本文件，组件内部的样式由组件自己定义。\nh1 ～ h6|映射为带字号和字重预设的 Label。普通文本可以写在 span 中。",
    tip: "yuc 把组件编译为 C++ 模块。模板中可以直接使用 VBox、HBox 和原生控件。",
    file: "basics.vue",
    extra: "",
    code: basicsSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "模板语法",
    tag: "插值",
    intro: "双花括号把表达式的结果写进文本。可以取对象字段，也可以在显示前做计算。",
    action: "算算橘子明年几岁",
    rows: "{{ cat.name }}|从对象读取 name，结果会和后面的普通文字连在一起。\n{{ cat.age + 1 }}|只计算本次显示的数字，原来的年龄仍是 2。\na ? b : c|按布尔条件选值。两个分支要返回同一类型。\n纯读表达式|可以比较或取数组下标。写入、调用业务函数要移到事件处理函数里。",
    tip: "文本插值只用于文本位置。要给控件设置数值或布尔属性，请用冒号绑定。",
    file: "interpolation.vue",
    extra: "",
    code: interpolationSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "属性绑定",
    tag: ":enabled",
    intro: "在属性名前加冒号，属性就能跟随表达式更新。这里让按钮在鱼吃完时自动禁用。",
    action: "连续点击三次，观察按钮变灰",
    rows: "enabled=\"false\"|静态属性按元数据转换成布尔值，创建后保持不变。\n:enabled=\"left > 0\"|比较结果从 true 变成 false 时，按钮停止接收点击。\n:width=\"size\"|尺寸绑定接收数值。width=\"120\" 则直接设置固定的期望宽度。\n:visible=\"open\"|隐藏时同时退出布局和命中测试。与 v-show 同时使用时取逻辑与。",
    tip: "动态属性的类型要和控件声明一致。切换文字颜色请用 :class。",
    file: "binding.vue",
    extra: "",
    code: bindingSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "类与样式绑定",
    tag: ":class",
    intro: "把基础样式放在静态 class 中，用对象里的布尔条件增减另一个类。",
    action: "点击开关，观察文字和底色",
    rows: "class=\"lamp\"|基础类一直保留，所以灯亮和熄灭时内边距相同。\n:class=\"{ lit: on }\"|on 为 true 时应用 lit，变为 false 后恢复基础颜色。\n多个条件|可在同一个对象里写多个键。带连字符的类名用引号包起来。\n同名属性|同级动态规则可以覆盖静态值。scoped 规则优先于工具类。",
    tip: "Yuri UI 支持对象形式的 :class。内联 style、:style 和拼接类名暂不支持。",
    file: "class_bind.vue",
    extra: "",
    code: class_bindSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "条件渲染",
    tag: "v-if",
    intro: "用同一个布尔状态选择两段模板。条件切换时，原分支会销毁，新分支才创建。",
    action: "切换饥饿和吃饱两种状态",
    rows: "v-if=\"hungry\"|条件为真才创建第一行标题，初始为假时不会创建这一行。\nv-else|紧接前一个条件分支，不需要再写一次相反的判断。\n分支生命周期|离开分支会释放其中的控件和局部状态，回来时会重新初始化。\n条件类型|表达式必须是布尔值。例如数量用 count > 0 判断。",
    tip: "想临时隐藏并保留控件实例时，用v-show。",
    file: "conditionals.vue",
    extra: "",
    code: conditionalsSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "多分支判断",
    tag: "v-else-if",
    intro: "多个条件从上到下判断。只要一个条件成立，就跳过后面的分支。",
    action: "每次快进六小时，观察时段",
    rows: "v-if|8 点小于 12，第一个条件成立，显示早饭时间。\nv-else-if|14 点不符合第一个条件，再判断是否早于 18 点。\nv-else|20 点时前两个条件都为假，最后一支负责兜底。\n相邻规则|分支间不能插入无关的控件。需要分组时把内容包进一个容器。",
    tip: "条件的顺序会影响结果。先写范围小的条件，再逐步放宽范围。",
    file: "branching.vue",
    extra: "",
    code: branchingSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "显示与隐藏",
    tag: "v-show",
    intro: "用 v-show 控制可见性。首次挂载就会创建节点，之后切换只改变显示状态。",
    action: "拖动滑块，再收起和展开",
    rows: "v-show=\"open\"|open 变为 false 时隐藏滑块，再次展开会使用同一个控件。\n布局|隐藏的节点不占空间，下方按钮会随布局移动。\n选择 v-show|频繁开关、希望保留控件内部状态时适合用它。\n选择 v-if|内容很少打开或创建成本较高时，可以等到条件成立再挂载。",
    tip: "v-show 没有配套的 v-else。要在两个互斥分支间切换，用 v-if。",
    file: "show_hide.vue",
    extra: "",
    code: show_hideSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "列表渲染",
    tag: "v-for",
    intro: "把数组映射为一组重复的控件。即使两行文字完全相同，也能用各自的下标来区分。",
    action: "看看第一餐和第三餐",
    rows: "(item, i) in items|item 是当前元素，i 是从 0 开始的只读下标。in 也可以写成 of。\n:key=\"i\"|每个兄弟节点都要有唯一的键。固定顺序的菜单可以使用下标。\n{{ i + 1 }}|展示时才把下标加一，原始数组没有被添加行号。\n嵌套列表|内层可以访问外层行数据。两个循环用不同的下标名更易读。",
    tip: "v-if 和 v-for 不能放在同一个节点上。可以在循环行内部按条件显示子节点。",
    file: "lists.vue",
    extra: "",
    code: listsSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "列表主键与事件",
    tag: ":key",
    intro: "一行数据有自己的身份。列表插入或重排时，稳定的主键让框架找到原来的控件。",
    action: "点任意玩具，观察选择结果",
    rows: ":key=\"toy.id\"|用业务 ID 标识一行，顺序变化后也能匹配同一件玩具。\ntoy.name|在行内读取当前对象字段，文字相同也可以有不同的 ID。\n@click|点击时把当前行的名字传给 pick，父级显示选中结果。\n键的类型|支持数字、字符串或布尔值。同一列表中不能出现重复键。",
    tip: "可能排序或删除的列表应优先用业务 ID。把下标当键会让状态跟着位置走。",
    file: "keyed_list.vue",
    extra: "",
    code: keyed_listSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "更新数组",
    tag: "map",
    intro: "批量更新时，通过 map 计算每一项的新值，再把整个数组写回 ref。",
    action: "点击加餐，看三碗同时更新",
    rows: "bowls.value|先读取当前数组。元素类型由初值推断为 number。\nmap(n => n + 1)|每个元素都增加一，返回新数组，原数组保持原样。\n整体赋值|把结果写回 bowls.value 后，依赖它的列表重新比较各行。\n对象行|用对象展开更新字段，例如 x => ({ ...x, on: true })。",
    tip: "map 当前支持单参数箭头和表达式函数体。不要在模板里原地修改数组元素。",
    file: "mapping.vue",
    extra: "",
    code: mappingSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "事件处理",
    tag: "@click",
    intro: "同一处理函数可以接收不同参数。让模板负责传值，具体的状态修改留在脚本里。",
    action: "分别点击两个按钮",
    rows: "@click=\"add(1)\"|点击后才调用函数，把数字 1 传给参数 n。\nn: number|参数类型由函数签名约束。传字符串会在编译时收到类型诊断。\nscore.value += n|先读出旧分数，再加上本次分值并通知绑定。\n无参事件|无参函数可写 @click=\"reset\"。模板事件不支持内联赋值。",
    tip: "这里的点击来自 Button 的原生信号。给普通 span 绑定 @click 会报未知事件。",
    file: "events.vue",
    extra: "",
    code: eventsSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "双向绑定",
    tag: "v-model",
    intro: "一个 v-model 把数值属性和变更事件连接起来。滑块和上方的文字共用同一个状态。",
    action: "拖动滑块，留意呼噜声数值",
    rows: "ref(0.5)|先给音量一个初值，滑块会用它设置起始位置。\nv-model=\"volume\"|状态变化时更新滑块，拖动时把新数值写回 volume。\nvalue 与 changed|Slider 通过 value 接收数值，通过 changed 信号通知外部。\n可写目标|需要可写的 ref。只读 props、行变量和计算表达式不能作为写入目标。",
    tip: "组件也可以声明自己的双向绑定。打开组件章节查看 v-model:checked 的实现。",
    file: "model.vue",
    extra: "",
    code: modelSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "数字与表达式",
    tag: "%=",
    intro: "数值状态支持复合赋值。把计数结果对 3 取余，就能让按钮在三个步骤间循环。",
    action: "连点三次，观察数字回到零",
    rows: "step.value++|先把数值加一。自增要写成独立的脚本语句。\nstep.value %= 3|等同于先取余再赋值。0、1、2 每三次循环一次。\nnumber|生成的原生数值是 double。浮点数也可以取余。\n负数|余数的符号跟随被除数，例如 -7.5 % 3 得到 -1.5。",
    tip: "脚本和模板都支持 % 运算。用于循环下标时请保证除数大于零且原值非负。",
    file: "script_types.vue",
    extra: "",
    code: script_typesSource,
    other: ''
  },
  {
    group: "Vue 基础",
    title: "重置组件状态",
    tag: ":key",
    intro: "一轮游戏结束后，换一个键，让下一轮从全新的计数器开始。",
    action: "拍几次爪，再点下一轮",
    rows: ":key=\"round\"|没有 v-for 时也可以给组件绑定字符串、数字或布尔值。\nround.value++|键变化时销毁旧实例，重新创建 Paw，内部的 n 回到 0。\n键不变|保留内部的 ref 和滚动位置。只更新数据时可直接修改 props 的来源。",
    tip: "该用法适用于导入的 Vue 组件和原生工厂组件。列表中的 :key 用来识别每一行。",
    file: "reset_paw.vue",
    extra: "paw.vue",
    code: reset_pawSource,
    other: pawSource
  },
  {
    group: "组件",
    title: "原生布局",
    tag: "VBox",
    intro: "父容器决定子控件的排列方向。组合横向和纵向布局就能搭出两行菜单。",
    action: "看标题和下方三项的排列",
    rows: "VBox|子节点从上到下排列，适合页面、表单和成组的文字。\nHBox|子节点从左到右排列，适合一行操作按钮或工具栏。\nspacing|直接写 spacing=\"12\" 可以设置相邻项间距，与 gap-3 等效。\nLabel|显示单行文本。空间不足时会省略，长内容可放进横向滚动区。",
    tip: "原生标签可以直接使用。局部自定义组件需要在 script setup 中导入。",
    file: "boxes.vue",
    extra: "",
    code: boxesSource,
    other: ''
  },
  {
    group: "组件",
    title: "按钮变体",
    tag: "Button",
    intro: "给操作分出主次，重要的确认动作使用醒目的底色，辅助操作可以只显示文字。",
    action: "移到不同按钮上观察悬停",
    rows: "Primary|使用主题强调色，适合最重要的操作。\nDefault|省略 variant 时使用默认变体，可以承担次要操作。\nGhost|背景透明，悬停时提供反馈，适合工具栏和导航。\nenabled|设为 false 后停止响应点击。绑定布尔值即可随状态禁用。",
    tip: "variant 需要静态指定。要跟随状态切换颜色，可以用对象形式的 :class。",
    file: "buttons.vue",
    extra: "",
    code: buttonsSource,
    other: ''
  },
  {
    group: "组件",
    title: "局部滚动",
    tag: "ScrollArea",
    intro: "限制一块区域的高度，让长列表自己滚动。外面的标题和操作区会留在原位。",
    action: "在清单上滚动，找到午睡",
    rows: "height|82 个逻辑像素限制可见区域。内容不足时滚动条自动隐藏。\nspacing|在可见子项之间留出 7 个逻辑像素。\noverflow-x-auto|切换横向浏览。overflow-auto 允许横向和纵向同时滚动。\n:reset-key|绑定文件名等字符串。标识变化时回到左上角，同一文件保留位置。",
    tip: "内层滚动到边界后，滚轮会继续传给外层。右边的源码区也使用这个控件。",
    file: "scroll_demo.vue",
    extra: "",
    code: scroll_demoSource,
    other: ''
  },
  {
    group: "组件",
    title: "组件基础",
    tag: "import",
    intro: "把重复的界面拆进一个 .vue 文件。在父组件里使用两次，就能创建两个实例。",
    action: "分别点击左右两只爪子",
    rows: "默认导入|用相对路径导入 paw.vue，导入名 Paw 就是模板里的组件名。\n独立状态|每个实例都会创建自己的 ref，左边的计数不会修改右边。\n局部样式|父组件负责摆放子组件。子组件内部的样式由它自己的 scoped 块控制。\n文件依赖|yuc 会跟随导入编译子组件，不需要手动把每个文件加进 CMake。",
    tip: "点右上角的关联文件查看 Paw。复制多文件示例时，请按显示的文件名分别保存。",
    file: "instances.vue",
    extra: "paw.vue",
    code: instancesSource,
    other: pawSource
  },
  {
    group: "组件",
    title: "传递属性",
    tag: "defineProps",
    intro: "父组件拥有等级数据，子组件只读并显示它。升级后，新值会沿着绑定传给子组件。",
    action: "升级后切到关联文件看声明",
    rows: "defineProps|使用内联对象声明属性名和类型，每个组件只声明一次。\nname=\"橘子\"|直接传入固定字符串。必需属性漏传时会收到编译诊断。\n:level=\"level\"|冒号右侧读取父级数值状态。父级修改后，子组件同步显示新值。\n可选字段|用问号声明可选字段，例如 level?: number，缺省使用类型默认值。",
    tip: "脚本用 props.level，模板可直接写 level。子组件不能给只读属性赋值。",
    file: "props_demo.vue",
    extra: "badge.vue",
    code: props_demoSource,
    other: badgeSource
  },
  {
    group: "组件",
    title: "解构属性",
    tag: "toRefs",
    intro: "给属性换一个更贴近使用场景的名字，同时保留它和父组件之间的响应式连接。",
    action: "改变称呼，观察别名跟着更新",
    rows: "toRefs(props)|把已声明的属性转换成只读引用，从中解构需要的字段。\ntitle: nick|从 title 读取数据，在当前文件里使用 nick 这个局部名字。\n{{ nick }}|模板中按普通 ref 的方式自动解包，脚本中读取 nick.value。\n只读限制|解构不会复制成可写状态。需要修改时由父组件处理。",
    tip: "当前支持顶层 const 解构 toRefs(props)，普通对象解构不能代替这一写法。",
    file: "prop_refs.vue",
    extra: "nick.vue",
    code: prop_refsSource,
    other: nickSource
  },
  {
    group: "组件",
    title: "组件事件",
    tag: "defineEmits",
    intro: "子组件决定何时发出事件，父组件决定收到事件后更新什么内容。",
    action: "轻摇铃铛，观察父级计数",
    rows: "defineEmits|在子组件里声明事件和参数元组，空元组表示没有参数。\nemit('ring')|点击后发出 ring 事件。子组件不必知道计数保存在什么地方。\n@ring=\"hear\"|父组件收到通知后调用无参函数 hear，把计数加一。\n类型检查|事件名、参数数量和参数类型需要与子组件声明一致。",
    tip: "普通处理器不自动接收 emit 参数。传回数值可用下一节的具名 v-model。",
    file: "emit_demo.vue",
    extra: "bell.vue",
    code: emit_demoSource,
    other: bellSource
  },
  {
    group: "组件",
    title: "组件双向绑定",
    tag: "v-model",
    intro: "具名 v-model 把一个只读属性和对应的更新事件配成一对，状态仍由父组件保存。",
    action: "点击开关，再对照两个文件",
    rows: "v-model:checked|把父组件的 light 引用连接到子组件的 checked 属性。\nchecked|子组件从 props.checked 读取当前开关状态。\nupdate:checked|事件携带一个新的布尔值。父组件收到后自动写回 light。\n默认名称|未指定参数时，对应的属性和事件是 modelValue 和 update:modelValue。",
    tip: "两份文件里的属性类型和事件参数类型必须一致。需要写入的父级目标必须是可写引用。",
    file: "components.vue",
    extra: "toggle_chip.vue",
    code: componentsSource,
    other: toggle_chipSource
  },
  {
    group: "组件",
    title: "叠放与点击",
    tag: "Layers",
    intro: "把底色和文字叠在同一区域。让外层统一处理点击，再按当前状态给出悬停提示。",
    action: "悬停看提示，点击切换饭碗",
    rows: "Layers|子节点按声明顺序叠放，后写的文字盖在底色上。\n@click|VBox、HBox、Layers 和 ScrollArea 可以直接响应点击。\ntitle 与 :title|title 给出固定提示，:title 绑定字符串表达式，随状态更新。\npointer-events-none|装饰层跳过命中测试。使用 pointer-events-auto 恢复常规行为。",
    tip: "scoped CSS 对应 pointer-events 的 none 和 auto。请在原生应用中检查悬停与点击。",
    file: "stacked.vue",
    extra: "",
    code: stackedSource,
    other: ''
  },
  {
    group: "组件",
    title: "虚拟列表",
    tag: "LazyColumn",
    intro: "固定每行高度，只挂载视口附近的条目。快滚到底时，提前提醒用户补货。",
    action: "向下滚动，观察库存提示",
    rows: "item-height|行高必须是正数常量。没有指定高度或 flex 时，列表默认填充剩余空间。\nv-for 与 :key|只有一个直接子节点，在它上面声明循环和稳定主键。\noverscan|视口上下两侧各额外挂载的行数，默认 3。\nprefetch|剩余行数达到阈值就触发 @reach-end，默认 0。预取不会增加挂载行数。\n@reach-end|取当前视口和滚轮目标位置中更靠后的一处。短页追加后可能再次触发。",
    tip: "overscan 和 prefetch 都是非负整数常量。分页回调要检查是否正在加载、是否还有下一页。",
    file: "meal_list.vue",
    extra: "",
    code: meal_listSource,
    other: ''
  },
  {
    group: "组件",
    title: "锚定弹层",
    tag: "Popup",
    intro: "把加餐说明放在按钮上方。弹层相对父容器定位，打开时周围控件保持原位。",
    action: "点击查看加餐，再按 Esc",
    rows: "v-model=\"open\"|绑定可写的布尔 ref。按 Esc、点击外部或失焦时关闭并回写 false。\nplacement|静态方向可选 top、bottom、left、right，默认 bottom。\ngap|与锚点的距离，使用非负数常量，默认 0。\n内容根节点|一个锚点容器只放一个直接子项 Popup。弹层内部只有一个根节点，样式写在根上。",
    tip: "运行原生应用检查弹层位置。绑定错误、间距为负或有多个根节点时会报 INVALID_POPUP。",
    file: "meal_popup.vue",
    extra: "",
    code: meal_popupSource,
    other: ''
  },
  {
    group: "组件",
    title: "右键菜单",
    tag: "#contextmenu",
    intro: "把操作放进容器的菜单插槽。右键打开菜单时读取标题，选中菜单项才执行回调。",
    action: "右键点击晚餐，改成虾仁",
    rows: "#contextmenu|等价于 v-slot:contextmenu。每个原生容器最多声明一个无参数的菜单插槽。\nMenuItem|标题由文本和插值组成，每项只接受一个 @click。菜单至少要有一项。\nMenuSeparator|空分隔线只能放在两项之间，不能连续使用。\n行内菜单|在 LazyColumn 的行容器中声明插槽，标题和事件都能读取当前行。",
    tip: "菜单不参与布局。按 Esc、失焦、点击外部或滚动所在列表都能关闭它。",
    file: "meal_menu.vue",
    extra: "",
    code: meal_menuSource,
    other: ''
  },
  {
    group: "CSS",
    title: "作用域与层叠",
    tag: "scoped",
    intro: "把样式写在组件自己的 style scoped 中。两个标签共享基础字号，第二个再覆盖文字颜色。",
    action: "对照两行的字号和颜色",
    rows: ".label|类选择器匹配当前组件里带 label 类的控件。\n.label 与 .special|同一个标签可以有多个类。相同属性以样式表中后写的规则为准。\n层叠顺序|常规样式从主题、工具类到 scoped 规则逐层覆盖，显式属性优先。\n组件边界|样式不会穿过子组件。把子组件内部的样式写在子组件里。",
    tip: "可用类、交互状态和装饰伪元素。暂不支持标签、后代和 ID 选择器。",
    file: "css_scope.vue",
    extra: "",
    code: css_scopeSource,
    other: ''
  },
  {
    group: "CSS",
    title: "盒模型",
    tag: "padding",
    intro: "背景铺在内容和内边距下方。文字标签也能独立设置底色、圆角和留白。",
    action: "看文字周围的浅黄色区域",
    rows: "padding|两个值依次控制上下与左右。示例上下 10px，左右 20px。\n四值简写|从上边开始顺时针指定上、右、下、左。单值会作用到全部四边。\nmargin|控制盒子外面的空白。单独调整一边可用 margin-top 或 margin-left。\nbackground-color|可以直接写在 span 和 Label 上，不用为底色再套一个容器。",
    tip: "需要给一组兄弟元素统一留白时，用父容器的 gap 更方便。",
    file: "css_box.vue",
    extra: "",
    code: css_boxSource,
    other: ''
  },
  {
    group: "CSS",
    title: "尺寸与单位",
    tag: "calc()",
    intro: "先计算期望尺寸，再应用上下限。示例的计算结果为 200px，最大宽度把它限制到 180px。",
    action: "算算紫色条最终有多宽",
    rows: "px|代表逻辑像素。长度为零时可以直接写 0。\nrem 与 em|在这里都按根字号换算，默认 1rem 等于 16px。\ncalc()|支持加减乘除和括号。表达式里的 12rem 加 8px 得到 200px。\nmin / max|min-height 保证至少 40px，max-width 限制宽度上限。",
    tip: "主控件的宽高暂不接受百分比。占满剩余空间可以用 flex，百分比可用于伪元素定位。",
    file: "css_size.vue",
    extra: "",
    code: css_sizeSource,
    other: ''
  },
  {
    group: "CSS",
    title: "弹性布局",
    tag: "flex",
    intro: "先为固定宽度的子项和间隙留空间，再让弹性子项按权重分配剩余宽度。",
    action: "比较深紫色和浅紫色的宽度",
    rows: "display: flex|让 div 按横向排列。改为纵向时显式设置 flex-direction 为 column。\ngap|两个子项之间留 8px。row-gap 与 column-gap 在这里都映射到统一间距。\nflex: 1|右边拿到余下的 160px。多个弹性项按非负权重分配。\n对齐|justify-content 沿主轴排列，align-items 控制交叉轴的对齐方式。",
    tip: "当前可用 flex-start、center 和 flex-end。两端分开的布局可以在中间插入弹性空白。",
    file: "css_flex.vue",
    extra: "",
    code: css_flexSource,
    other: ''
  },
  {
    group: "CSS",
    title: "文字排版",
    tag: "font-size",
    intro: "用字号建立层次，用字重强调标题。增加字距时要为整行预留更宽的空间。",
    action: "看字母间距和字重",
    rows: "font-size|这里 1.5rem 等于 24px。也能用 px 或 pt。\nfont-weight|可写 normal、bold 或百位数值。600 及以上会映射为粗体。\nletter-spacing|为相邻字形增加逻辑间距，适合较短的标题和标识。\ncolor|改变前景色。需要控制每一行的颜色时，在对应的文字标签上设置。",
    tip: "Label 使用单行布局。text-align 可静态指定 left、center 或 right，在标签自身宽度内对齐。暂不支持 line-height。",
    file: "css_text.vue",
    extra: "",
    code: css_textSource,
    other: ''
  },
  {
    group: "CSS",
    title: "颜色与透明度",
    tag: "rgba()",
    intro: "右侧把相同的靛蓝色叠在浅紫底上。颜色里的透明度只改变这层填充。",
    action: "比较原色和半透明色",
    rows: "十六进制|支持三位、四位、六位和八位写法。带透明度时最后一段是 alpha。\nrgb()|红、绿、蓝三个通道用逗号分隔，取值为 0 到 255 或百分比。\nrgba()|第四项是 0 到 1 的透明度，示例的 0.35 表示 35% 不透明。\nvar(--color-*)|按名称读取内置色板。这里的 indigo-500 与工具类共享同一颜色。",
    tip: "只支持内置颜色变量。任意自定义属性和运行时变量替换暂不可用。",
    file: "css_palette.vue",
    extra: "",
    code: css_paletteSource,
    other: ''
  },
  {
    group: "CSS",
    title: "渐变背景",
    tag: "linear-gradient",
    intro: "指定方向和至少两个色标，背景会在相邻色标之间连续过渡。",
    action: "沿着色条观察三段颜色",
    rows: "background|把 linear-gradient 写在 background 中，普通底色也可以用这个属性。\n110deg|0 度朝上，90 度朝右。110 度会稍微向右下方倾斜。\n色标位置|可以在颜色后面写 25% 等位置。省略位置时会自动分配。\n关键字方向|也能写 to right、to bottom 等方向，适合横向或纵向色条。",
    tip: "当前支持线性渐变。要控制过渡快慢，可以移动中间色标的位置。",
    file: "css_color.vue",
    extra: "",
    code: css_colorSource,
    other: ''
  },
  {
    group: "CSS",
    title: "边框与圆角",
    tag: "border",
    intro: "边框勾勒控件外形，圆角控制转弯的弧度。把文字内边距留在边框里面。",
    action: "观察白色底和紫色描边",
    rows: "border|依次写宽度、线型和颜色。这里画出 2px 宽的实线。\nborder-width|单独修改统一边框宽度。border-color 只替换颜色。\nborder-radius|四个角共用一个半径。大圆角可以把矮矩形做成胶囊。\nnone|移除边框。当前没有虚线、点线或逐边独立的边框样式。",
    tip: "要让内部图片或色块也沿圆角裁剪，请设置 overflow 为 hidden。",
    file: "css_border.vue",
    extra: "",
    code: css_borderSource,
    other: ''
  },
  {
    group: "CSS",
    title: "多层阴影",
    tag: "box-shadow",
    intro: "叠加一层贴近底部的硬阴影和一层模糊的软阴影，可以让卡片看起来悬在背景上。",
    action: "分辨卡片底下的两层阴影",
    rows: "前两个长度|依次表示水平和垂直偏移。正的垂直偏移让阴影向下移动。\n第三个长度|控制模糊半径。0 保留清晰轮廓，18px 让边缘更柔和。\n第四个长度|可选的扩张量。正值扩大阴影轮廓，负值缩小。\n多层叠加|用逗号分隔阴影。每一层都可以单独设置颜色和透明度。",
    tip: "暂不支持 inset 内阴影。阴影不会推开其他控件，布局里需要另外预留空间。",
    file: "css_shadow.vue",
    extra: "",
    code: css_shadowSource,
    other: ''
  },
  {
    group: "CSS",
    title: "溢出与裁剪",
    tag: "overflow",
    intro: "把一个直角的色块放进胶囊形容器。父节点沿圆角裁剪，边缘就能贴合。",
    action: "观察色块上方的两个圆角",
    rows: "visible|默认允许溢出。只有 border-radius 时，子项不会自动沿圆角裁剪。\nhidden|裁掉超出宿主轮廓的内容与 ::before，保留宿主外侧阴影。\nauto 与 scroll|内容超出时出现滚动条，当前两个值的行为相同。\noverflow-x / y|用 overflow-x 或 overflow-y 单独开启某一方向的滚动。",
    tip: "内部装饰适合用 ::before。需要越过边界的光晕可用 ::after，它不受宿主裁剪。",
    file: "css_clip.vue",
    extra: "",
    code: css_clipSource,
    other: ''
  },
  {
    group: "CSS",
    title: "装饰伪元素",
    tag: "::after",
    intro: "用一个不参与布局的小圆点表示在线状态。标签的右内边距为圆点预留位置。",
    action: "观察右上角的绿色状态点",
    rows: "content|用空字符串创建装饰层，写 none 可以关闭。当前不支持用它添加文字。\nright 与 top|相对宿主右边和上边定位。尺寸和偏移都能按宿主宽高使用百分比。\ninset|写 0 会让装饰层贴住四边。圆角设为 inherit 可以跟随宿主。\n交互|装饰层始终不参与命中，鼠标操作传给真实控件。",
    tip: "::before 在内容下方，::after 在内容上方。它们都不会挤占旁边控件的空间。",
    file: "css_pseudo.vue",
    extra: "",
    code: css_pseudoSource,
    other: ''
  },
  {
    group: "CSS",
    title: "变换",
    tag: "transform",
    intro: "移动和旋转可以改变绘制位置。标签原来的布局空间会保留，周围的控件不会跟着重排。",
    action: "观察标签的倾斜角度",
    rows: "translateY|负值向上移动。也可以用 translateX 或同时指定两个方向。\nrotate|围绕控件中心旋转。示例中的负角度让右侧稍微抬起。\nscale|1 表示原始大小。scaleX 和 scaleY 可以只缩放一个方向。\n组合|用空格分隔多个变换。交换顺序可能改变最终的位置。",
    tip: "适合用变换做悬停反馈。需要改变邻近控件的位置时，应调整布局属性。",
    file: "css_transform.vue",
    extra: "",
    code: css_transformSource,
    other: ''
  },
  {
    group: "CSS",
    title: "亮度与不透明度",
    tag: "brightness",
    intro: "亮度改变颜色，透明度影响背景能透过多少。两个效果可以在悬停时一起切换。",
    action: "把指针移入紫色块，再移开",
    rows: "opacity|取值从 0 到 1。示例平时使用 0.7，悬停后恢复为 1。\nbrightness(1.2)|把亮度提高到原来的 1.2 倍。小于 1 会变暗。\nfilter: none|清除滤镜，当前只提供亮度滤镜。\n作用范围|这里的不透明度只影响控件自身绘制，不会递归传给子控件。",
    tip: "透明度降为零后控件仍会占位。需要退出布局时使用 v-show。",
    file: "css_filter.vue",
    extra: "",
    code: css_filterSource,
    other: ''
  },
  {
    group: "CSS",
    title: "交互状态",
    tag: ":active",
    intro: "同一个按钮可以有默认、悬停和按下三种外观。状态由指针事件驱动。",
    action: "移入按钮，按住然后松开",
    rows: ":hover|指针进入按钮区域后替换底色，离开时恢复。\n:active|按住按钮时把控件缩小到原来的 92%，松开恢复。\n:disabled|禁用规则优先于按下和悬停。可配合 enabled 属性测试。\ncursor|pointer 表示可点击，还可用 default、text、move 和 not-allowed。",
    tip: ":focus 还没有键盘焦点状态驱动。需要即时反馈时，优先选择悬停和按下。",
    file: "css_press.vue",
    extra: "",
    code: css_pressSource,
    other: ''
  },
  {
    group: "CSS",
    title: "悬停过渡",
    tag: "transition",
    intro: "状态规则给出目标样式，过渡负责补齐中间的画面。移开指针时会反向过渡。",
    action: "移入文字，再快速移开",
    rows: "属性名|指定要变化的绘制属性。示例分别对缩放和阴影做过渡。\n持续时间|0.2s 和 200ms 等价。可以给不同属性设置不同的时长。\n缓动与延迟|时长后可写 ease-out 等缓动，再写一个时间作为延迟。\n切换途中|状态再次变化时从当前显示值继续，减少突然跳动。",
    tip: "布局尺寸变化会直接重新布局。要做轻微放大或位移，优先过渡 transform。",
    file: "css_states.vue",
    extra: "",
    code: css_statesSource,
    other: ''
  },
  {
    group: "CSS",
    title: "关键帧动画",
    tag: "@keyframes",
    intro: "把一次起伏拆成起点、最高点和终点。动画会在这些时刻之间连续插值。",
    action: "观察文字在两秒内的起伏",
    rows: "float|动画名称要和 @keyframes 后的名称一致。\n0% 与 100%|首尾都回到原始位置，这样重复播放时不会跳变。\n50%|在第 1 秒向上移动 12px。负值表示向上。\nease-in-out|起点和终点较慢。infinite 表示持续循环，也能写具体次数。",
    tip: "同一属性以正在播放的关键帧为准。暂停后，状态样式可以接管。",
    file: "css_motion.vue",
    extra: "",
    code: css_motionSource,
    other: ''
  },
  {
    group: "CSS",
    title: "暂停与减少动效",
    tag: "paused",
    intro: "为循环动画提供暂停方式。打开系统减少动效偏好时，可以把连续动画关闭。",
    action: "移到呼吸文字上暂停动画",
    rows: "animation-play-state|运行时为 running。悬停时改为 paused，离开会继续计时。\n暂停与恢复|暂停时释放动画对属性的控制，恢复时从原来的时间点继续。\n减少动效|用 prefers-reduced-motion 的 reduce 条件声明适配规则。\nanimation: none|在减少动效的规则内关闭动画。过渡也可以用 transition: none 禁用。",
    tip: "@media 还支持 prefers-color-scheme。暂不支持按窗口宽度切换布局。",
    file: "css_reduced.vue",
    extra: "",
    code: css_reducedSource,
    other: ''
  },
  {
    group: "CSS",
    title: "引入外部样式",
    tag: "style src",
    intro: "把值日表的外观单独放进 CSS 文件，其他组件也可以引用这份样式。",
    action: "在关联文件中修改底色",
    rows: "style scoped src|src 指向相对路径。带 src 的样式块要留空，追加规则请另写一个样式块。\nimport './note.css'|也可在脚本中引入。先展开脚本导入，再按文件顺序处理各个 style 块。\n@import|CSS 开头可写 @import \"./note.css\"; 或 @import url(\"./note.css\");，相对当前文件解析。\n编译依赖|UTF-8 的 .css 文件在编译时展开，按组件隔离。build、watch 和 CMake 会跟踪间接依赖。",
    tip: "各种方式可按需选用。出现 CSS_IMPORT_CYCLE 时，请按诊断定位文件，去掉循环引用。",
    file: "css_file.vue",
    extra: "note.css",
    code: css_fileSource,
    other: noteCssSource
  },
  {
    group: "CSS",
    title: "明暗主题",
    tag: "prefers-color-scheme",
    intro: "默认使用暖色卡片。在应用切换到暗色主题后，同一个标签改用深色背景和浅色文字。",
    action: "对照默认规则与暗色规则",
    rows: "dark 与 light|根据框架当前主题选择样式。主题切换时更新匹配的颜色。\n单类选择器|查询内使用 .card 这样的普通类，限制为 color、background 和 background-color 颜色声明。\nset_theme|原生端用 ui::theme::set_theme 切换 light_theme()、dark_theme() 或自定义主题。",
    tip: "自定义主题通过 Theme::dark 表明明暗。也可以用 Tailwind 章节的 dark: 颜色工具类。",
    file: "css_scheme.vue",
    extra: "",
    code: css_schemeSource,
    other: ''
  },
  {
    group: "CSS",
    title: "动态类过渡",
    tag: ":class",
    intro: "把过渡定义在基础类中，再用布尔状态同时控制毛线球的位置、亮度和透明度。",
    action: "连续点击，让毛线球往返",
    rows: "transform|far 生效时向右平移 56px，移除时回到基础位置。\ntransition|基础类上的过渡在两次切换之间一直有效。\nopacity|在动态类中单独改变不透明度，未设置的样式沿用基础规则。\nfilter|brightness(1.2) 调亮颜色。状态变化时只更新对应的样式属性。",
    tip: "过渡会同时用于进入和退出。示例只为位移设置了过渡，所以亮度和透明度立即改变。",
    file: "css_move.vue",
    extra: "",
    code: css_moveSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "工具类入门",
    tag: "class",
    intro: "把每种视觉选择写成一个短类名，直接组合在模板中。常用工具类由 yuc 内置解析。",
    action: "从左到右读出标签的四种样式",
    rows: "bg-emerald-100|用浅绿色填充文字周围的区域。\ntext-emerald-700|用同一色系的深色阶保证文字在浅底色上清晰。\nrounded-xl|把圆角半径设置为 12px。圆角不会裁剪子节点。\npx-4 与 py-2|左右各留 16px，上下各留 8px。多个类之间用空白分隔。",
    tip: "无需安装 Tailwind CLI。这里只实现一组原生工具类，未知类名会触发 UNKNOWN_CLASS。",
    file: "tailwind_visual.vue",
    extra: "",
    code: tailwind_visualSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "排列方向",
    tag: "flex",
    intro: "同一组元素可以排成行或列。方向决定了哪个轴分配剩余空间，哪个轴控制侧向对齐。",
    action: "对比三块积木的垂直中心",
    rows: "flex|把 div 切成横向弹性容器，相当于使用 HBox。\nflex-row|显式指定横向。默认的 div 和 VBox 通常按纵向排列。\nflex-col|把子项排成一列。与 flex 一起使用时将方向类写在后面。\nitems-center|让不同高度的方块沿交叉轴居中。gap-3 给它们留出 12px。",
    tip: "排列方向控制内容布局。需要横向滚动时，还要指定 overflow-x-auto。",
    file: "tailwind_layout.vue",
    extra: "",
    code: tailwind_layoutSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "两轴对齐",
    tag: "items-*",
    intro: "先找出容器的主轴，再选择对齐工具。纵向容器的交叉轴是水平方向。",
    action: "观察两根色条对齐在哪一边",
    rows: "items-start / end|在交叉轴上靠起点或终点。示例的 items-end 让两条色块右对齐。\nitems-center|沿交叉轴居中。items-stretch 使直接子节点沿交叉轴拉伸。\njustify-center|把整组内容沿主轴居中，前提是容器还有可分配的空间。\njustify-start / end|让整组内容沿主轴靠起点或终点排列。",
    tip: "justify-between 当前不可用。左右分组时可以在两组中间放入一个 flex-1 元素。",
    file: "tw_axis.vue",
    extra: "",
    code: tw_axisSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "剩余空间",
    tag: "flex-1",
    intro: "有些元素需要保持固定宽度，另一些要随容器伸缩。把 flex 类写在需要分配空间的子项上。",
    action: "比较固定块和后两块的宽度",
    rows: "w-52|父容器的宽度是 208px。先扣除两段 gap-2，共 16px。\nflex-none|不分配额外主轴空间，第一项按 w-10 占 40px。\nflex-1|两个子项分配剩下的 152px，各得到 76px。\nflex-auto|在当前实现中与 flex-1 一样，伸缩权重为 1。",
    tip: "需要其他权重时可以显式写 flex=\"2\"。未写弹性权重的子项默认不参与额外空间分配。",
    file: "tw_flex.vue",
    extra: "",
    code: tw_flexSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "间距刻度",
    tag: "gap",
    intro: "gap 只控制相邻子项之间的距离，容器边缘的空白由 padding 控制。",
    action: "比较色块之间和外侧的空白",
    rows: "gap-2|数字乘以 4px，这里产生两段 8px 的内部间隙。\np-3|外圈四边各留出 12px。子项本身的尺寸保持不变。\ngap-0.5|允许小数。0.5 对应 2px，gap-px 表示 1px，gap-0 取消间距。\ngap-[10px]|方括号可以直接指定长度，适合刻度之间的数值。",
    tip: "这里使用统一的间距。space-x-*、space-y-* 和 divide-* 暂不支持。",
    file: "tw_gap.vue",
    extra: "",
    code: tw_gapSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "内外边距",
    tag: "p-*",
    intro: "内边距在底色里面，外边距在底色外面。用一对相同底色的文字就能看出差别。",
    action: "看哪一块黄色背景更宽",
    rows: "p-* / m-*|分别设置四边内边距与外边距，数字都使用 4px 刻度。\npx-* / py-*|x 对应左右，y 对应上下。示例第一行左右各留 12px。\nmt-* / ml-*|第二行的 mt-2 向上留 8px，ml-3 向左留 12px。\n单边与双边|t、r、b、l 对应上、右、下、左。mx 和 my 可以一次设置两边。",
    tip: "先写四边简写，再按需要覆盖指定边。负数工具类暂不支持，外边距可改用 scoped CSS。",
    file: "tw_space.vue",
    extra: "",
    code: tw_spaceSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "宽与高",
    tag: "w-*",
    intro: "尺寸和间距沿用相同的数字刻度。方括号内的值则按写出的单位解析。",
    action: "算出三条横线的长度",
    rows: "w-20|20 个间距单位等于 80px。h-4 把每一条的高度固定为 16px。\nw-[120px]|使用显式长度。对应的高度写法为 h-[120px]。\nw-[10rem]|默认根字号为 16px，因此最下面的横线宽 160px。\n最小与最大值|用 min-width、max-width、min-height 和 max-height 属性限制范围。",
    tip: "w-full、w-1/2 和 h-screen 暂不可用。铺满剩余空间可以用 flex-1。",
    file: "tw_size.vue",
    extra: "",
    code: tw_sizeSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "圆角刻度",
    tag: "rounded",
    intro: "用同样大小的正方形比较圆角。宽高相等时，rounded-full 会得到圆形。",
    action: "从左到右观察三个角的弧度",
    rows: "rounded-none|半径为 0，rounded-sm 为 2px，rounded 默认为 4px。\nrounded-md|对应 6px。rounded-lg 对应 8px，rounded-xl 对应 12px。\nrounded-2xl|半径为 16px，rounded-3xl 为 24px。自定义可写 rounded-[14px]。\nrounded-full|使用足够大的半径。方形变圆形，长方形变胶囊。",
    tip: "需要把子元素也裁到圆角边界内时，再加上 overflow-hidden。",
    file: "tw_radius.vue",
    extra: "",
    code: tw_radiusSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "字号刻度",
    tag: "text-*",
    intro: "同一组 text 工具类既能指定字号，也能指定颜色。一个控件上可以同时使用这两种类。",
    action: "对比标题、正文和说明",
    rows: "text-xs / sm|对应 12px 和 14px，适合短标签与辅助说明。\ntext-base / lg|对应 16px 和 18px，适合正文与小标题。\ntext-xl / 2xl|对应 20px 和 24px。text-3xl、4xl、5xl 依次为 30、36、48px。\ntext-[17px]|带长度单位会识别为字号。text-[#334155] 会识别为文字颜色。\n水平对齐|text-left、text-center 和 text-right 分别在标签内左对齐、居中和右对齐。",
    tip: "字重和字距可以用 scoped CSS 的 font-weight 和 letter-spacing 补充。",
    file: "tw_type.vue",
    extra: "",
    code: tw_typeSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "色板与色阶",
    tag: "bg-*",
    intro: "同一色系从浅到深排列。把浅色放在大面积背景上，把深色留给文字和操作入口。",
    action: "观察 rose 的五个色阶",
    rows: "bg-rose-100|设置浅色背景。文字颜色使用相同色名配合 text- 前缀。\n50 ～ 950|可选 50、100 至 900 的整百值和 950，数字越大通常颜色越深。\n中性色|提供 slate、gray、white 和 black，白色与黑色不用附带色阶。\n彩色|常用 rose、amber、sky、indigo、violet、emerald 和 teal 等色系。",
    tip: "没有透明度后缀 /50。需要透明色可以使用八位十六进制颜色或 CSS 的 rgba()。",
    file: "tw_colors.vue",
    extra: "",
    code: tw_colorsSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "自定义值",
    tag: "[value]",
    intro: "当预设刻度不合适时，可以把带单位的长度或颜色写进方括号，保持工具类的组合方式。",
    action: "对照深色底和浅色字",
    rows: "bg-[#262344]|十六进制颜色直接用作背景。文字颜色同样可以写 text-[#ffe19a]。\ntext-[18px]|长度用于字号。rounded-[11px] 则只改变外形。\npx-[18px]|左右各留 18px，py-[7px] 让上下空白独立于水平留白。\ncalc()|可用 gap-[calc(0.25rem*3)] 做长度计算，类名中不要插入空格。",
    tip: "方括号只对已支持的工具类生效。复杂阴影、渐变和边框请写进 scoped CSS。",
    file: "tw_arbitrary.vue",
    extra: "",
    code: tw_arbitrarySource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "横向与纵向滚动",
    tag: "overflow",
    intro: "当所有子项的宽度之和超过可见区域时，横向滚动可以保留它们的自然尺寸。",
    action: "在色块上滚动，找到绿色",
    rows: "overflow-x-auto|只允许横向滚动。只有横向溢出时，普通鼠标滚轮也能浏览长行。\noverflow-y-auto|限制高度后只允许纵向滚动，适合清单和文章。\noverflow-auto|按需启用两个方向。工具类中的 auto 也可以换成 scroll。\nhidden / visible|overflow-hidden 用于裁剪。overflow-visible 允许内容超出边界。",
    tip: "滚动方向需要静态指定。HBox 负责横向排列，overflow-x-auto 负责横向浏览。",
    file: "tw_scroll.vue",
    extra: "",
    code: tw_scrollSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "显示与隐藏",
    tag: "hidden",
    intro: "让类名也能由状态控制。命中 hidden 时，文字会退出布局，按钮会自动移到空白位置。",
    action: "切换静音，留意按钮的位置",
    rows: "hidden|对应 display 为 none。控件保留实例，但不占空间，也不会被点击。\nblock|使用普通布局显示。需要横向排列时用 flex。\n:class|对象的键必须能在编译时确定，值是决定是否启用该类的条件。\nv-show|只控制显示和隐藏时，可以直接用 v-show 表达正向条件。",
    tip: "hidden 隐藏整个节点。overflow-hidden 只裁剪超出节点轮廓的内容。",
    file: "tw_hidden.vue",
    extra: "",
    code: tw_hiddenSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "动态颜色",
    tag: ":class",
    intro: "在静态颜色之上放两个互斥条件，同一个属性可以根据当前心情选中不同的工具类。",
    action: "切换心情，观察两种文字颜色",
    rows: "text-slate-500|提供默认颜色。没有任何动态条件生效时会恢复它。\ntext-emerald-600|awake 为真时使用绿色。带连字符的类名需要用引号括起。\ntext-rose-500|awake 为假时使用玫红色。两个条件都参与计算。\n同级覆盖|动态规则可以覆盖同级静态值。多个条件为真时取最后一条。",
    tip: "运行时不能拼接类名。请把可选类完整写在对象里，确保编译器能够识别。",
    file: "css_dynamic.vue",
    extra: "",
    code: css_dynamicSource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "样式优先级",
    tag: "scoped",
    intro: "同一个元素可以同时使用工具类与组件样式。冲突时逐项判断，其他属性仍会保留。",
    action: "先猜颜色，再对照实际效果",
    rows: "text-blue-600|工具类提供蓝色，组件样式又覆盖了它，最终显示玫红色。\ntext-xl|没有对应的字号覆盖规则，所以 20px 的字号仍然有效。\n.badge|scoped 规则比工具类优先。多个本地规则冲突时按样式表顺序处理。\n显式属性|控件直接设置的属性优先，例如静态 color 属性可以指定最终文字颜色。",
    tip: "hover:、md: 等变体语法未实现。需要悬停反馈时请使用 scoped CSS 的 :hover。",
    file: "tw_priority.vue",
    extra: "",
    code: tw_prioritySource,
    other: ''
  },
  {
    group: "Tailwind",
    title: "暗色配色",
    tag: "dark:",
    intro: "在默认配色旁写上暗色主题的前景色与背景色。可同时使用色板和自定义颜色。",
    action: "找出读书灯的两对颜色",
    rows: "dark:text-indigo-100|暗色主题下用浅色文字，亮色主题仍用 text-indigo-900。\ndark:bg-[#312951]|暗色主题下背景使用指定的十六进制颜色。\ndark: 的范围|仅支持 text-*、bg-* 中的颜色值。不能用来切换字号或布局。",
    tip: "要同时控制多条规则，可在 scoped 样式内使用 @media (prefers-color-scheme: dark)。",
    file: "tw_scheme.vue",
    extra: "",
    code: tw_schemeSource,
    other: ''
  },
  {
    group: "工程实践",
    title: "启动项目",
    tag: "yuc",
    intro: "从一份小模板开始。先检查源文件，再用预览器观察布局，最后构建原生程序。",
    action: "把示例另存为 src/hello.vue",
    rows: "yuc create demo|设置 YURI_UI_ROOT 后，新项目的 libs/yuri-ui 默认链接该目录，输出会显示目标路径。\nyuc check|在项目根目录运行 yuc check src/hello.vue --root src 检查组件。\nyuc watch|运行 yuc watch src/hello.vue --root src --preview，保存后刷新。\nyuc types|扫描 C++ 模块导出，更新 generated/types。正常构建也会增量更新。\nyuri_add_views|用 MAIN 链接自动生成的入口。保留手写 main.cpp 时省略 MAIN。",
    tip: "仅 app.vue 可带一个独立的应用配置块。窗口标题、尺寸、原生窗口和服务的完整示例见 docs/native.md。",
    file: "quick_start.vue",
    extra: "",
    code: quick_startSource,
    other: ''
  },
  {
    group: "工程实践",
    title: "预览与快照",
    tag: "preview",
    intro: "为单独预览一个组件指定窗口尺寸和标题。嵌进其他页面后，尺寸仍由父布局控制。",
    action: "单独预览此文件查看窗口尺寸",
    rows: "preview|使用 lang=\"json\"。内容必须是合法 JSON，键和字符串都要用双引号。\nwidth 和 height|分别表示预览的逻辑宽高，两者必须为正数。\nprops|可以在预览数据中为子组件提供测试值，属性名和类型要与声明匹配。\n--time-ms|抓取动画快照时可以指定毫秒数。例如 1000 会把动画推进一秒。",
    tip: "在项目根目录试试 yuc snapshot src/demos/preview_demo.vue --out preview.png。",
    file: "preview_demo.vue",
    extra: "",
    code: preview_demoSource,
    other: ''
  },
  {
    group: "工程实践",
    title: "导入源码",
    tag: "?raw",
    intro: "给相对路径加上 ?raw，编译器会把文件作为文本嵌入组件。右侧代码区也采用这种方式。",
    action: "查看关联文件，对照左侧源码",
    rows: "默认导入|用 import text from './little.vue?raw' 读取同目录文件。\n文本内容|按 UTF-8 读取，换行统一为 LF，缩进和空行会保留。\n增量更新|修改被引用文件后，Ninja 和 yuc watch 都会重新生成受影响的视图。\n用途|适合内置源码与说明文字。普通的 .vue 导入用于创建组件。",
    tip: "文件内容会进入生成模块与预览数据。只导入可以随程序一起分发的文本。",
    file: "source_file.vue",
    extra: "little.vue",
    code: source_fileSource,
    other: littleSource
  },
  {
    group: "工程实践",
    title: "拆分文本",
    tag: "split",
    intro: "把一段文字按换行拆成数组，一行对应一个 Label。行号来自循环下标，不会混进原文。",
    action: "检查第二行是否保留",
    rows: "split('\\n')|传入非空的字符串字面量作为分隔符，返回字符串数组。\n连续换行|两个相邻的换行符会产生一行空字符串。示例因此显示三行。\n末尾换行|最后一个分隔符后面没有文字时，仍然会保留末尾空行。\n:key=\"i\"|第一行和第三行相同。固定文本用下标作键，避免重复文字共用一个键。",
    tip: "当前不接受正则表达式或空分隔符。需要横向阅读长行时配合 overflow-x-auto。",
    file: "split_text.vue",
    extra: "",
    code: split_textSource,
    other: ''
  },
  {
    group: "工程实践",
    title: "系统剪贴板",
    tag: "clipboard_set_text",
    intro: "在事件处理函数里调用框架命令。根据布尔返回值显示反馈，避免复制失败时仍然提示成功。",
    action: "点击复制问候，查看按钮反馈",
    rows: "@yuri/platform|从 yuri.platform 导入 clipboard_set_text，函数接收一个字符串。\n返回值|系统接收成功时返回 true，剪贴板忙或后端没有实现时返回 false。\n原生运行|Windows 应用把 UTF-8 文本转换为 Unicode 文本后交给系统。\n预览模式|模拟成功并记录复制事件，避免预览脚本改动系统剪贴板。",
    tip: "左边按钮复制问候语，右边按钮复制当前示例的完整源码。两者使用同一平台能力。",
    file: "clipboard.vue",
    extra: "",
    code: clipboardSource,
    other: ''
  },
  {
    group: "工程实践",
    title: "调用原生命令",
    tag: "@app/demo.support",
    intro: "在 C++ 模块中导出函数，Vue 就能通过模块名导入。这个示例调用应用封装的复制函数。",
    action: "点击左侧按钮复制 Yuri UI",
    rows: "模块名|export module demo.support 对应 @app/demo.support。函数名保留 C++ 拼写。\n函数签名|yuc 从 copy_text 的声明推导出 source 为 string，返回值为 boolean。\n原生实现|src/support/demo_support.cppm 调用平台提供的剪贴板接口。\n@preview copyText|这条可选的 C++ 注释让预览器模拟复制。原生程序直接调用函数。",
    tip: "属性引用、记录类型、原生组件和默认插槽的 C++ 与 Vue 示例见 docs/native.md。",
    file: "native_api.vue",
    extra: "",
    code: native_apiSource,
    other: ''
  },
  {
    group: "工程实践",
    title: "排查编译错误",
    tag: "yuc-check",
    intro: "从诊断给出的文件、行号和列号开始，先核对数据声明，再对照模板中的属性与指令。",
    action: "逐行检查数组、主键和类名",
    rows: "REF_VALUE_REQUIRED|在脚本里读取或修改 ref 时需要写 .value，模板内直接用名字。\nUNKNOWN_CLASS|检查工具类拼写和当前组件的 scoped 规则，不能运行时拼接类名。\nINVALID_ATTRIBUTE|对照控件元数据核对属性类型。动态数值和布尔表达式要用冒号绑定。\n主键诊断|v-for 要提供唯一的 :key。示例中的三个步骤名称恰好互不相同。",
    tip: "可以先单独运行 yuc check src/demos/diagnosis.vue --root src，再校验整个入口。",
    file: "diagnosis.vue",
    extra: "",
    code: diagnosisSource,
    other: ''
  }
])
const group = ref("Vue 基础")
// guide:catalog:end

const page = ref(0)
const child = ref(false)
const copyLabel = ref('复制代码')

function select(i: number): void {
  if (i < 0 || i >= lessons.value.length) {
    return
  }
  child.value = false
  group.value = lessons.value[i].group
  page.value = i
  copyLabel.value = '复制代码'
}

function switchFile(): void {
  child.value = !child.value
  copyLabel.value = '复制代码'
}

function copy(): void {
  const lesson = lessons.value[page.value]
  copyLabel.value = copy_text(child.value ? lesson.other : lesson.code) ? '已复制' : '复制失败'
}
</script>

<template>
  <VBox class="page">
    <HBox class="bar items-center">
      <span class="logo">Y</span>
      <span class="brand">Yuri UI</span>
      <span class="sub">开发指南</span>
      <div flex="1"/>
      <HBox class="tabs items-center">
        <!-- guide:tabs:begin -->
        <!-- 本区块由 tools/sync_guide.py 自动生成，请勿手动修改。请编辑 docs/ 下的章节。 -->
        <Button variant="Ghost" class="tab" :class="{ active: group === 'Vue 基础' }"
                @click="select(0)">Vue 基础
        </Button>
        <Button variant="Ghost" class="tab" :class="{ active: group === '组件' }"
                @click="select(15)">组件
        </Button>
        <Button variant="Ghost" class="tab" :class="{ active: group === 'CSS' }"
                @click="select(27)">CSS
        </Button>
        <Button variant="Ghost" class="tab" :class="{ active: group === 'Tailwind' }"
                @click="select(47)">Tailwind
        </Button>
        <Button variant="Ghost" class="tab" :class="{ active: group === '工程实践' }"
                @click="select(63)">工程实践
        </Button>
        <!-- guide:tabs:end -->
      </HBox>
    </HBox>

    <HBox flex="1">
      <VBox class="rail">
        <HBox class="railTitle items-center">
          <span class="chapter">{{ group }}</span>
          <div flex="1"/>
          <span class="directory">目录</span>
        </HBox>
        <ScrollArea flex="1" height="0" width="0" :reset-key="group">
          <Button v-for="(lesson, i) in lessons" :key="lesson.file"
                  v-show="lesson.group === group" variant="Ghost" class="topic"
                  :class="{ current: page === i }" @click="select(i)">
            {{ lesson.title }}
          </Button>
        </ScrollArea>
        <HBox class="progress items-center">
          <span class="chapter" width="26">{{ page + 1 }}</span>
          <span class="directory"> / {{ lessons.length }} 节</span>
          <div flex="1"/>
          <div class="meter">
            <div class="meterFill" :width="58 * (page + 1) / lessons.length"/>
          </div>
        </HBox>
      </VBox>
      <div class="divider"/>
      <ScrollArea flex="1" width="0" height="0" :reset-key="lessons[page].file">
        <VBox class="workspace">
          <HBox class="items-center gap-3">
            <span class="heading">{{ lessons[page].title }}</span>
            <span class="tagName">{{ lessons[page].tag }}</span>
            <div flex="1"/>
            <Button class="step" variant="Ghost" v-show="page > 0" @click="select(page - 1)">上一节</Button>
            <Button class="next" variant="Ghost" v-show="page + 1 < lessons.length" @click="select(page + 1)">下一节
            </Button>
          </HBox>
          <span class="hint">{{ lessons[page].intro }}</span>

          <HBox class="sheet">
            <VBox class="stage">
              <HBox class="items-center gap-2">
                <div class="dot"/>
                <span class="live">实时效果</span>
              </HBox>
              <VBox flex="1" class="items-center justify-center">
                <HBox class="portrait items-center justify-center">
                  <VBox class="sparkle items-center">
                    <div class="gem" width="6" height="6"/>
                    <div class="gem" width="18" height="6"/>
                    <div class="gem" width="6" height="6"/>
                  </VBox>
                  <Cat/>
                  <VBox class="star items-center">
                    <div class="gem" width="4" height="4"/>
                    <div class="gem" width="12" height="4"/>
                    <div class="gem" width="4" height="4"/>
                  </VBox>
                </HBox>
                <div class="shadow"/>
                <VBox class="controls items-center justify-center">
                  <!-- guide:demos:begin -->
                  <!-- 本区块由 tools/sync_guide.py 自动生成，请勿手动修改。请编辑 docs/ 下的章节。 -->
                  <Counter v-if="page === 0"/>
                  <Basics v-if="page === 1"/>
                  <Interpolation v-if="page === 2"/>
                  <Binding v-if="page === 3"/>
                  <ClassBind v-if="page === 4"/>
                  <Conditionals v-if="page === 5"/>
                  <Branching v-if="page === 6"/>
                  <ShowHide v-if="page === 7"/>
                  <Lists v-if="page === 8"/>
                  <KeyedList v-if="page === 9"/>
                  <Mapping v-if="page === 10"/>
                  <Events v-if="page === 11"/>
                  <Model v-if="page === 12"/>
                  <ScriptTypes v-if="page === 13"/>
                  <ResetPaw v-if="page === 14"/>
                  <Boxes v-if="page === 15"/>
                  <Buttons v-if="page === 16"/>
                  <ScrollDemo v-if="page === 17"/>
                  <Instances v-if="page === 18"/>
                  <PropsDemo v-if="page === 19"/>
                  <PropRefs v-if="page === 20"/>
                  <EmitDemo v-if="page === 21"/>
                  <Components v-if="page === 22"/>
                  <Stacked v-if="page === 23"/>
                  <MealList v-if="page === 24"/>
                  <MealPopup v-if="page === 25"/>
                  <MealMenu v-if="page === 26"/>
                  <CssScope v-if="page === 27"/>
                  <CssBox v-if="page === 28"/>
                  <CssSize v-if="page === 29"/>
                  <CssFlex v-if="page === 30"/>
                  <CssText v-if="page === 31"/>
                  <CssPalette v-if="page === 32"/>
                  <CssColor v-if="page === 33"/>
                  <CssBorder v-if="page === 34"/>
                  <CssShadow v-if="page === 35"/>
                  <CssClip v-if="page === 36"/>
                  <CssPseudo v-if="page === 37"/>
                  <CssTransform v-if="page === 38"/>
                  <CssFilter v-if="page === 39"/>
                  <CssPress v-if="page === 40"/>
                  <CssStates v-if="page === 41"/>
                  <CssMotion v-if="page === 42"/>
                  <CssReduced v-if="page === 43"/>
                  <CssFile v-if="page === 44"/>
                  <CssScheme v-if="page === 45"/>
                  <CssMove v-if="page === 46"/>
                  <TailwindVisual v-if="page === 47"/>
                  <TailwindLayout v-if="page === 48"/>
                  <TwAxis v-if="page === 49"/>
                  <TwFlex v-if="page === 50"/>
                  <TwGap v-if="page === 51"/>
                  <TwSpace v-if="page === 52"/>
                  <TwSize v-if="page === 53"/>
                  <TwRadius v-if="page === 54"/>
                  <TwType v-if="page === 55"/>
                  <TwColors v-if="page === 56"/>
                  <TwArbitrary v-if="page === 57"/>
                  <TwScroll v-if="page === 58"/>
                  <TwHidden v-if="page === 59"/>
                  <CssDynamic v-if="page === 60"/>
                  <TwPriority v-if="page === 61"/>
                  <TwScheme v-if="page === 62"/>
                  <QuickStart v-if="page === 63"/>
                  <PreviewDemo v-if="page === 64"/>
                  <SourceFile v-if="page === 65"/>
                  <SplitText v-if="page === 66"/>
                  <Clipboard v-if="page === 67"/>
                  <NativeApi v-if="page === 68"/>
                  <Diagnosis v-if="page === 69"/>
                  <!-- guide:demos:end -->
                </VBox>
              </VBox>
              <HBox class="justify-center">
                <span class="action">{{ lessons[page].action }}</span>
              </HBox>
            </VBox>

            <VBox flex="1">
              <HBox class="tools items-center">
                <span class="fileIcon">{{ child && lessons[page].extra.split('.css').length > 1 ? 'CSS' : 'Vue' }}</span>
                <span class="filename">{{ child ? lessons[page].extra : lessons[page].file }}</span>
                <div flex="1"/>
                <Button variant="Ghost" class="copy" v-show="lessons[page].extra !== ''"
                        @click="switchFile">{{ child ? '主文件' : '关联文件' }}
                </Button>
                <Button class="copy" variant="Ghost" @click="copy">{{ copyLabel }}</Button>
              </HBox>
              <div class="rule"/>
              <ScrollArea class="overflow-auto" flex="1" width="0" height="0"
                          :reset-key="child ? lessons[page].extra : lessons[page].file">
                <HBox v-for="(line, i) in (child ? lessons[page].other : lessons[page].code).split('\n')"
                      :key="i" class="line items-center">
                  <span class="number">{{ i + 1 }}</span>
                  <span class="code" :class="{ tag: line.split('>').length > 1 }">{{ line }}</span>
                </HBox>
              </ScrollArea>
            </VBox>
          </HBox>

          <VBox class="reference">
            <HBox class="refHeading items-center gap-3">
              <div class="accent"/>
              <span class="refTitle">用法详解</span>
            </HBox>
            <HBox v-for="(row, i) in lessons[page].rows.split('\n')" :key="i" class="refRow items-center">
              <span class="key">{{ row.split('|')[0] }}</span>
              <span class="value">{{ row.split('|')[1] }}</span>
            </HBox>
            <HBox class="tip items-center gap-4">
              <span class="tipTitle">提示</span>
              <span class="value">{{ lessons[page].tip }}</span>
            </HBox>
          </VBox>
        </VBox>
      </ScrollArea>
    </HBox>
  </VBox>
</template>

<style scoped>
.page {
  background: #f6f7fc;
}

.bar {
  background: #fff;
  padding: 0 34px;
  height: 72px;
  gap: 12px;
}

.logo {
  padding-top: 4px;
  background: #6449e8;
  color: #fff;
  width: 34px;
  height: 34px;
  border-radius: 10px;
  font-size: 22px;
  font-weight: bold;
  justify-content: center;
  align-items: center;
}

.brand {
  font-size: 22px;
  font-weight: bold;
  color: #242142;
}

.sub {
  color: #777792;
  font-size: 15px;
}

.tabs {
  background: #f2f2fa;
  padding: 4px;
  gap: 2px;
  border-radius: 12px;
}

.tab {
  font-size: 14px;
  background: #f2f2fa;
  color: #60607b;
  padding: 0 19px;
  height: 34px;
  border-radius: 9px;
}

.active {
  background: #6449e8;
  color: #fff;
}

.rail {
  width: 208px;
  padding: 26px 14px 22px;
  background: #fff;
}

.divider {
  width: 1px;
  background: #eceef6;
}

.railTitle {
  padding: 0 14px 17px;
}

.chapter {
  color: #322c55;
  font-size: 17px;
  font-weight: bold;
}

.directory {
  color: #80819a;
  font-size: 13px;
}

.topic {
  height: 36px;
  margin-bottom: 2px;
  color: #686981;
  font-size: 14px;
  border-radius: 9px;
}

.current {
  background: #edeaff;
  color: #5334ce;
}

.progress {
  padding: 16px 8px 0;
  gap: 3px;
}

.meter {
  width: 58px;
  height: 5px;
  border-radius: 3px;
  background: #eeedf8;
  align-items: flex-start;
}

.meterFill {
  height: 5px;
  background: #8264fa;
  border-radius: 3px;
}

.workspace {
  padding: 22px 32px 14px;
}

.heading {
  font-size: 29px;
  font-weight: bold;
  color: #24223e;
}

.tagName {
  color: #624bd1;
  font-size: 14px;
  padding: 4px 10px;
  border-radius: 7px;
  background: #ebe7ff;
}

.step {
  background: #fff;
  color: #6a6985;
  font-size: 14px;
  border-radius: 9px;
  height: 34px;
}

.next {
  background: #6349e6;
  color: #fff;
  font-size: 14px;
  border-radius: 9px;
  height: 34px;
}

.hint {
  font-size: 15px;
  margin: 5px 0 20px;
  color: #64667f;
}

.sheet {
  height: 396px;
  border-radius: 20px;
  overflow: hidden;
  background: #fff;
  box-shadow: 0 4px 18px rgba(38, 32, 90, 0.05);
}

.stage {
  width: 318px;
  min-width: 306px;
  background: #e9e6ff;
  padding: 22px 18px;
}

.live {
  color: #5949af;
  font-size: 14px;
  font-weight: bold;
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: 4px;
  background: #785af3;
}

.portrait {
  height: 130px;
}

.gem {
  background: #937bff;
}

.sparkle {
  width: 24px;
  margin-bottom: 56px;
}

.star {
  width: 24px;
  margin-top: 30px;
}

.shadow {
  height: 8px;
  width: 140px;
  border-radius: 4px;
  background: #d2cafb;
}

.controls {
  height: 130px;
}

.action {
  color: #66549a;
  font-size: 13px;
}

.tools {
  padding: 0 20px 0 26px;
  height: 58px;
  gap: 9px;
}

.fileIcon {
  font-weight: bold;
  color: #6449e8;
  font-size: 17px;
}

.filename {
  font-weight: bold;
  font-size: 15px;
  color: #353350;
}

.copy {
  color: #553bd3;
  background: #f0edff;
  padding: 0 14px;
  height: 32px;
  border-radius: 9px;
  font-size: 14px;
}

.rule {
  height: 1px;
  background: #eeeff7;
  margin-bottom: 12px;
}

.line {
  height: 22px;
  padding: 0 22px;
  gap: 16px;
}

.number {
  width: 24px;
  color: #9699b3;
  font-size: 13px;
}

.code {
  font-size: 15px;
  color: #333451;
}

.tag {
  color: #5842bd;
}

.reference {
  margin-top: 20px;
  background: #fff;
  padding: 18px 24px;
  border-radius: 18px;
}

.refHeading {
  margin-bottom: 10px;
}

.accent {
  width: 4px;
  height: 17px;
  background: #7356f1;
  border-radius: 2px;
}

.refTitle {
  font-size: 18px;
  font-weight: bold;
  color: #272244;
}

.refRow {
  height: 32px;
  gap: 12px;
}

.key {
  color: #5944c3;
  width: 182px;
  font-size: 14px;
  font-weight: bold;
}

.value {
  color: #494960;
  font-size: 14px;
}

.tip {
  margin-top: 12px;
  padding: 10px 14px;
  border-radius: 9px;
  background: #f6f5ff;
}

.tipTitle {
  font-size: 14px;
  font-weight: bold;
  color: #674cce;
}
</style>

<preview lang="json">
{ "width": 1280, "height": 862, "title": "Yuri UI · 开发指南" }
</preview>
