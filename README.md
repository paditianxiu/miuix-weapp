# MIUIX Weapp

基于 `weapp-vite` 和 `wevu` 的 MIUIX 微信小程序组件库。

## Icon

从首页进入 **Icon** 页面，可按首字母浏览全部内置图标或按名称搜索。组件在 Wevu SFC 中可直接导入：

```vue
<script setup lang="ts">
import MiuixIcon from '@/miuix/icon/index.vue'
</script>

<template>
  <MiuixIcon name="settings" content-description="设置" />
  <MiuixIcon name="edit" size="64rpx" tint="#0d84ff" />
  <MiuixIcon name="favorites-fill" :tint="null" />
  <MiuixIcon src="/logo.png" content-description="项目标志" />
</template>
```

| 属性 | 行为 |
| --- | --- |
| `name` | 内置图标名，类型 `MiuixIconName` 定义于 `src/miuix/icon/symbols.ts`。空值和未知名称会留空。 |
| `src` | 图片路径，优先于 `name`，按比例放入图标区域并保留原色。 |
| `size` | 图标区域的宽高，默认 `24`（px）。数字按 `px` 处理，字符串可指定单位，如 `"48rpx"`。 |
| `tint` | 仅用于内置图标。省略时继承父级文字颜色，传入 CSS 颜色可覆盖，传入 `null` 使用图标原色。 |
| `content-description` | 可选的无障碍描述。省略、`null` 或空白字符串会将图标标记为装饰性。 |

内置图标覆盖 Android Miuix Symbol（`593e74a4`）的全部 581 个默认字重轮廓。图标名使用小写短横线（如 `home-screen`、`close-1`），`home` 和 `close` 也可继续使用。
字体随组件离线打包。原始轮廓和转换脚本的许可见 `licenses/miuix-symbols-Apache-2.0.txt`。
生成脚本会扫描本地 Android MIUIX 中的所有 `MiuixIcons.Symbol` 定义。更新源项目后，安装 `fonttools==4.61.1` 并运行：

```powershell
py scripts/generate-icon-font.py 'C:\Code\android\miuix'
```

## Button

从首页进入 **Button** 页面，可预览各状态和点击反馈。

```vue
<script setup lang="ts">
import MiuixButton from '@/miuix/button/index.vue'
</script>

<template>
  <MiuixButton variant="primary" text="保存" @click="save" />
  <MiuixButton variant="text">取消</MiuixButton>
  <MiuixButton block loading text="保存中" />
</template>
```

| 属性 | 说明 |
| --- | --- |
| `variant` | `secondary`（默认）、`primary`、`text`（透明背景）。 |
| `text` | 按钮文案。留空时使用默认插槽，可放入图标和文字。 |
| `disabled` | 禁用按钮，应用禁用配色。 |
| `loading` | 显示加载指示并拦截点击。 |
| `block` | 占满可用宽度。 |
| `content-description` | 可选的无障碍标签，可用于只有图标的按钮。 |

按钮可用时触发 `click`，事件无业务参数。

## IconButton

从首页进入 **IconButton** 页面，可体验默认、禁用、自定义背景和常驻按压状态。

```vue
<script setup lang="ts">
import MiuixIcon from '@/miuix/icon/index.vue'
import MiuixIconButton from '@/miuix/icon-button/index.vue'
</script>

<template>
  <MiuixIconButton name="more" content-description="更多" @click="openMenu" />
  <MiuixIconButton background-color="#3482ff" content-description="添加" @click="addItem">
    <MiuixIcon name="add" tint="#fff" />
  </MiuixIconButton>
</template>
```

| 属性 | 说明 |
| --- | --- |
| `name` | 内置图标名。省略时使用默认插槽，可放入自定义图标。 |
| `icon-size` | 内置图标的宽高，默认 `24`（px）。也可传入带单位的字符串，如 `48rpx`。 |
| `content-description` | 按钮的无障碍标签，例如「搜索」或「删除」。 |
| `disabled` | 禁用按钮，停止按压反馈和 `click` 事件。 |
| `hold-down-state` | 保持按压高亮，用于菜单打开等状态。 |
| `background-color` | CSS 背景色，默认透明。 |
| `min-width`、`min-height` | 按钮的最小宽高，默认均为 `40`（px）。 |
| `corner-radius` | CSS 圆角半径，默认 `40`（px），默认尺寸下呈圆形。 |

按钮可用时触发 `click`，事件无业务参数。

## Card

从首页进入 **Card** 页面，可试用基础容器、自定义样式和交互反馈。

```vue
<script setup lang="ts">
import MiuixCard from '@/miuix/card/index.vue'
import MiuixText from '@/miuix/text/index.vue'
</script>

<template>
  <MiuixCard :inside-margin="16">
    <MiuixText text="卡片内容" />
  </MiuixCard>
  <MiuixCard clickable :inside-margin="16" press-feedback-type="sink" show-indication @click="openDetails">
    <MiuixText text="查看详情" />
  </MiuixCard>
</template>
```

| 属性 | 说明 |
| --- | --- |
| `corner-radius` | CSS 圆角半径，默认 `16`（px）。 |
| `inside-margin` | 内边距，默认 `0`。数字按 px 处理，也支持 CSS `padding` 字符串，如 `12px 16px`。 |
| `background-color`、`content-color` | 背景色和内容文字颜色，默认分别为白色和黑色。 |
| `clickable` | 启用整卡交互，默认关闭。内容通过默认插槽纵向排列。 |
| `content-description` | 可交互卡片的可选无障碍标签。 |
| `press-feedback-type` | `none`（默认）、`sink`（缩小）或 `tilt`（朝触点方向倾斜）。 |
| `show-indication` | 按压时显示半透明底色，默认关闭。 |
| `hold-down-state` | 保持可交互卡片的按压效果，默认关闭。 |

可交互卡片支持 `click` 和 `longpress` 事件，均无业务参数。

## Text

从首页进入 **Text** 页面，可预览字号预设、颜色、换行和省略效果。

```vue
<script setup lang="ts">
import MiuixText from '@/miuix/text/index.vue'
</script>

<template>
  <MiuixText variant="title2">标题</MiuixText>
  <MiuixText :max-lines="2" overflow="ellipsis" text="最多显示两行文字" />
  <MiuixText selectable text="长按可选择文本" />
</template>
```

| 属性 | 说明 |
| --- | --- |
| `text` | 接受字符串或数字。省略或传 `null` 时渲染默认插槽。 |
| `variant` | 默认 `main`（17 px），另有 `paragraph`、`body1`、`body2`、`button`、`footnote1`、`footnote2`、`headline1`、`headline2`、`subtitle` 和 `title1` 至 `title4`。`inherit` 继承字号和行高，适合沿用上下文样式。 |
| `color` | 文字颜色，省略时继承父级。 |
| `font-size`、`line-height`、`letter-spacing` | 数字按 px 处理，也支持 CSS 长度字符串，例如 `34rpx` 或 `1.4em`。 |
| `font-weight`、`font-style`、`font-family`、`text-align`、`text-decoration` | 覆盖对应的 CSS 文字样式。 |
| `max-lines`、`min-lines` | 限制最多显示行数或预留最少行数。 |
| `overflow` | `clip` 为默认裁切方式。`ellipsis` 可配合 `max-lines` 或 `:soft-wrap="false"` 显示末尾省略号。`visible` 允许内容完整显示。 |
| `soft-wrap` | 默认自动换行。设为 `false` 后保留显式换行。 |
| `block`、`selectable` | `block` 启用块级显示。通过 `text` 传入内容时，`selectable` 启用长按选中文字。 |
| `custom-class` | 给渲染节点应用调用方的样式类，可配合 `inherit` 沿用原有排版。 |

## SmallTitle

用于设置页、列表和卡片的分组标题，使用 Text 的 `subtitle` 样式（14 px、粗体）。

```vue
<script setup lang="ts">
import MiuixSmallTitle from '@/miuix/small-title/index.vue'
</script>

<template>
  <MiuixSmallTitle text="常规设置" />
  <MiuixSmallTitle text="高级设置" text-color="#3482ff" inside-margin="4px 16px" />
</template>
```

| 属性 | 说明 |
| --- | --- |
| `text` | 标题文案，必填。 |
| `text-color` | 标题颜色，默认 `#8c93b0`。 |
| `inside-margin` | 内边距，默认垂直 `8 px`、水平 `28 px`。数字统一按 px 处理，也接受 CSS `padding` 字符串。 |

## BasicComponent

用于设置页与列表的通用行。从首页进入 **BasicComponent** 页面可查看普通行、可点击行、带首部图标的行和禁用行。

```vue
<script setup lang="ts">
import MiuixBasicComponent from '@/miuix/basic-component/index.vue'
import MiuixIcon from '@/miuix/icon/index.vue'
</script>

<template>
  <MiuixBasicComponent title="无线网络" summary="已连接" clickable @click="openNetworkSettings">
    <template #startAction>
      <MiuixIcon name="wifi-73-bars" />
    </template>
    <template #endActions>
      <MiuixIcon name="chevron-forward" :size="16" />
    </template>
  </MiuixBasicComponent>
</template>
```

| 属性或插槽 | 说明 |
| --- | --- |
| `title`、`summary` | 可分别省略。默认使用 `Text` 的 `headline1` 和 `body2` 样式。 |
| `title-color`、`summary-color` | 标题和摘要的正常颜色，默认为黑色和 60% 不透明度的黑色。 |
| `disabled-title-color`、`disabled-summary-color` | 禁用时的文字颜色，默认均为 `#b2b2b2`。 |
| `inside-margin` | 默认四周 `16 px`。数字按 px 处理，也接受 CSS `padding` 字符串。 |
| `clickable`、`enabled` | 开启 `clickable` 后，整行提供按压反馈并触发 `click` 事件。`enabled` 默认为 `true`，设为 `false` 时禁用整行点击。 |
| `hold-down-state` | 在 `enabled` 为 `true` 时保持按下外观，可独立于 `clickable` 使用。 |
| `on-click-label`、`role` | 无障碍标签和角色。开启 `clickable` 后默认角色为 `button`。 |
| `startAction`、`endActions`、`bottomAction` | 首部、尾部和底部的可选插槽。 |
| 默认插槽 | 替换标题和摘要所在的中间区域。 |

在可点击行的插槽中嵌套独立操作时，可在操作外层的原生 `view` 上使用 `@tap.stop`，分别处理操作与整行点击。

## TextField

设置 `label` 后，输入文字时标签会上移。使用 `use-label-as-placeholder` 将标签作为普通占位符。首页的 **TextField** Gallery 展示浮动标签、多行占位符、禁用和只读状态。

```vue
<script setup lang="ts">
import { ref } from 'wevu'
import MiuixTextField from '@/miuix/text-field/index.vue'

const username = ref('')
</script>

<template>
  <MiuixTextField v-model="username" label="Username" :maxlength="20" />
</template>
```

| 属性或插槽 | 说明 |
| --- | --- |
| `v-model`、`label` | 输入值与浮动标签。 |
| `placeholder`、`use-label-as-placeholder` | 无浮动标签时显示占位符。设置 `use-label-as-placeholder` 后，默认使用 `label` 作为占位符。 |
| `enabled`、`read-only` | `enabled` 默认为 `true`。只读模式可长按选择文字，密码以圆点显示。 |
| `multiline`、`type`、`password` | 默认单行。多行模式随内容增长。键盘类型 `type` 和密码遮盖适用于单行。 |
| `maxlength`、`confirm-type` | 字符数限制与键盘确认键类型，默认 `-1`（不限长度）和 `done`。 |
| `corner-radius`、`background-color`、`border-color`、`label-color`、`text-color` | 圆角、背景、聚焦描边、标签和文字颜色。 |
| `leadingIcon`、`trailingIcon` | 首尾图标插槽。 |

`focus`、`blur` 和 `confirm` 事件传出当前输入值。

## Switch

点击或水平拖动开关，使用 `v-model` 绑定布尔值。首页的 **Switch** Gallery 展示开启、关闭和两种禁用状态。

```vue
<script setup lang="ts">
import { ref } from 'wevu'
import MiuixSwitch from '@/miuix/switch/index.vue'

const notifications = ref(false)
</script>

<template>
  <MiuixSwitch v-model="notifications" content-description="通知" />
</template>
```

`enabled` 默认为 `true`。可以通过 `colors` 覆盖轨道和滑块颜色，例如 `{ checkedTrackColor: '#1b9a6e' }`。颜色键为 `checked`、`unchecked`、`disabledChecked` 或 `disabledUnchecked` 加上 `TrackColor` 或 `ThumbColor`。`change` 事件传出切换后的布尔值。

## Checkbox

`v-model` 接受 `false`、`true` 和 `'indeterminate'`，分别表示未选中、选中和半选。点击半选状态会选中。开启 `cycle-indeterminate` 后，点击会在未选中、半选、选中三态间循环。

```vue
<script setup lang="ts">
import { ref } from 'wevu'
import MiuixCheckbox from '@/miuix/checkbox/index.vue'

const selected = ref<boolean | 'indeterminate'>('indeterminate')
</script>

<template>
  <MiuixCheckbox v-model="selected" cycle-indeterminate content-description="全选" />
</template>
```

`enabled` 控制交互，默认启用。`colors` 可覆盖圆形底色和标记颜色，`change` 事件传出新的状态。

## RadioButton

同一组 RadioButton 绑定同一个 `v-model`，各自使用不同的字符串或数字 `value`。带 `label` 时，整个选项行均可点击。

```vue
<script setup lang="ts">
import { ref } from 'wevu'
import MiuixRadioButton from '@/miuix/radio-button/index.vue'

const selected = ref<string | number>('a')
</script>

<template>
  <MiuixRadioButton v-model="selected" value="a" label="Option A" />
  <MiuixRadioButton v-model="selected" value="b" label="Option B" />
</template>
```

`enabled` 默认为 `true`，`colors` 支持 `selectedColor` 和 `disabledSelectedColor`。`change` 事件在选中不同的选项时传出该项的 `value`。

## Slider / VerticalSlider / RangeSlider

从首页进入 **Slider** Gallery，可在同一页体验三个滑块组件。`Slider` 默认从左到右递增，`VerticalSlider` 默认从下到上递增，`RangeSlider` 的两个滑块可独立拖动并在重合时向两侧分开。

```vue
<script setup lang="ts">
import { ref } from 'wevu'
import MiuixRangeSlider from '@/miuix/range-slider/index.vue'
import MiuixSlider from '@/miuix/slider/index.vue'
import MiuixVerticalSlider from '@/miuix/vertical-slider/index.vue'

const volume = ref(50)
const brightness = ref(0.5)
const limits = ref<[number, number]>([20, 80])
</script>

<template>
  <MiuixSlider v-model="volume" :value-range="[0, 100]" content-description="音量" />
  <MiuixVerticalSlider v-model="brightness" content-description="亮度" />
  <MiuixRangeSlider v-model="limits" :value-range="[0, 100]" content-description="数值区间" />
</template>
```

| 属性或事件 | 说明 |
| --- | --- |
| `v-model`、`value-range` | 单值滑块绑定数字，区间滑块绑定 `[下限, 上限]`。`value-range` 默认 `[0, 1]`。 |
| `steps`、`show-key-points` | 默认连续。`steps` 表示在两端之间增加多少个等距步进位置。启用 `show-key-points` 后显示刻度。 |
| `key-points`、`magnet-threshold` | 自定义关键点。连续模式下，距离关键点不超过整个量程的 `magnet-threshold` 倍时自动吸附，默认 `0.02`。 |
| `enabled`、`reverse-direction` | `enabled` 默认开启，设为 `false` 进入禁用状态。`reverse-direction` 反转递增方向。 |
| `thickness`、`length`、`colors` | 轨道默认厚 `28px`。水平轨道默认占满可用宽度，垂直轨道默认长 `200px`。`colors` 可覆盖 `foregroundColor`、`backgroundColor`、`thumbColor` 等配色。 |
| `change`、`change-end` | 数值变化时触发 `change`，一次点击或拖动完成时触发 `change-end`，两者分别传出当前数字或区间。 |

## LinearProgressIndicator / CircularProgressIndicator / InfiniteProgressIndicator

从首页进入 **ProgressIndicator** Gallery，拖动滑块可同时调整线性和环形进度。

```vue
<script setup lang="ts">
import MiuixCircularProgressIndicator from '@/miuix/circular-progress-indicator/index.vue'
import MiuixInfiniteProgressIndicator from '@/miuix/infinite-progress-indicator/index.vue'
import MiuixLinearProgressIndicator from '@/miuix/linear-progress-indicator/index.vue'
</script>

<template>
  <MiuixLinearProgressIndicator :progress="0.65" content-description="上传进度" />
  <MiuixCircularProgressIndicator :size="40" content-description="同步中" />
  <MiuixInfiniteProgressIndicator color="#3482ff" content-description="正在加载" />
</template>
```

- `LinearProgressIndicator` 和 `CircularProgressIndicator` 的 `progress` 取值为 `0` 到 `1`，省略或传 `null` 时播放循环加载动画。`colors` 可覆盖 `foregroundColor` 和 `backgroundColor`。
- 线性进度条默认高 `6px`，通过 `height` 调整。环形进度默认直径 `30px`、描边 `4px`，通过 `size` 和 `stroke-width` 调整。
- `InfiniteProgressIndicator` 显示环内旋转的圆点，默认直径 `20px`、描边 `2px`、圆点半径 `2px`，分别通过 `size`、`stroke-width`、`orbiting-dot-size` 调整。`color` 同时控制圆环和圆点。


## Snackbar

从首页进入 **Snackbar** Gallery，体验普通提示、撤销操作和常驻提示。消息在页面底部叠放，最新一条出现在最下方。

```vue
<script setup lang="ts">
import MiuixButton from '@/miuix/button/index.vue'
import MiuixSnackbar from '@/miuix/snackbar/index.vue'
import { useSnackbar } from '@/miuix/snackbar/use-snackbar'

const { snackbars, showSnackbar, performAction, dismissSnackbar } = useSnackbar()

async function removeItem() {
  const result = await showSnackbar('项目已移除', {
    actionLabel: '撤销',
    withDismissAction: true,
    duration: 'long',
  })
  if (result === 'action') {
    void showSnackbar('已撤销移除')
  }
}
</script>

<template>
  <MiuixButton text="移除" @click="removeItem" />
  <MiuixSnackbar :snackbars="snackbars" @action="performAction" @dismiss="dismissSnackbar" />
</template>
```

- `showSnackbar(message, options)` 支持 `actionLabel`、`withDismissAction` 和 `duration`。时长默认为 `'short'`（4 秒），可设为 `'long'`（10 秒）、`'indefinite'` 或正数毫秒值。
- 点击操作按钮返回 `'action'`。超时、点关闭按钮、左右滑动或调用 `dismissSnackbar()` 后返回 `'dismissed'`。无参 `dismissSnackbar()` 关闭最新一条可见提示。
- `MiuixSnackbar` 支持 `:can-swipe-to-dismiss="false"`、`bottom-offset`（额外底部间距，单位 px）和 `colors`（覆盖容器、正文、操作按钮及关闭图标配色）。

## 使用方式

### 开发

- `pnpm dev`

- `pnpm dev --open` 可以打包并直接启动微信开发者工具

### 推荐写法

- 页面/组件优先使用 Vue `<script setup>`（编译宏）写法
- 配置使用 `<json>` 自定义块
- `app.json` 里的 `pages` 通过 `weapp-vite/auto-routes` 自动生成
- layout、分包、router 等验证性示例在 `e2e-apps/template-wevu-regression`

### 构建

`pnpm build`

### Web 预览与构建

- `pnpm dev:web`
- `pnpm build:web`

### 打开微信开发者工具

`pnpm open`

## 文档地址

0. `weapp-vite`: https://vite.weapp.dev/
1. `wevu`: https://vite.weapp.dev/wevu/
