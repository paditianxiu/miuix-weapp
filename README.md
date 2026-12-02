# MIUIX Weapp

基于 `weapp-vite` 和 `wevu` 的 MIUIX 微信小程序组件库。

## Icon

首页的 Icon Gallery 按首字母展示全部内置图标，可连续滚动浏览、按名称搜索。组件在 Wevu SFC 中可直接导入：

```vue
<script setup lang="ts">
import MiuixIcon from '@/components/miuix-icon/index.vue'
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
| `name` | 内置图标名，类型 `MiuixIconName` 定义于 `src/components/miuix-icon/symbols.ts`。空值和未知名称会留空。 |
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
