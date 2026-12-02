<script setup lang="ts">
import MiuixText from '../../miuix/text/index.vue'

const components = [
  { name: 'Icon', description: '内置图标图鉴', url: '/pages/icon/index' },
  { name: 'Button', description: '按钮样式与交互状态', url: '/pages/button/index' },
  { name: 'IconButton', description: '图标按钮与按压反馈', url: '/pages/icon-button/index' },
  { name: 'FloatingActionButton', description: '悬浮操作按钮与底部定位', url: '/pages/floating-action-button/index' },
  { name: 'FloatingToolbar', description: '悬浮工具栏与底部定位', url: '/pages/floating-toolbar/index' },
  { name: 'TopAppBar', description: '可随滚动折叠的大标题栏', url: '/pages/top-app-bar/index' },
  { name: 'SmallTopAppBar', description: '紧凑标题栏与导航操作', url: '/pages/small-top-app-bar/index' },
  { name: 'Card', description: '内容容器与卡片按压反馈', url: '/pages/card/index' },
  { name: 'Text', description: '文字样式、换行与省略', url: '/pages/text/index' },
  { name: 'SmallTitle', description: '设置与列表的分组小标题', url: '/pages/small-title/index' },
  { name: 'BasicComponent', description: '设置列表项、操作插槽与按压反馈', url: '/pages/basic-component/index' },
  { name: 'TextField', description: '浮动标签、单行与多行输入', url: '/pages/text-field/index' },
  { name: 'Switch', description: '开关切换、滑动和禁用状态', url: '/pages/switch/index' },
  { name: 'Checkbox', description: '选中、半选与禁用复选框', url: '/pages/checkbox/index' },
  { name: 'RadioButton', description: '勾选样式与单选列表', url: '/pages/radio-button/index' },
  { name: 'Slider', description: '水平、垂直和区间滑块', url: '/pages/slider/index' },
  { name: 'ProgressIndicator', description: '线性、环形和环绕点进度指示器', url: '/pages/progress-indicator/index' },
  { name: 'Snackbar', description: '底部提示、撤销操作和滑动关闭', url: '/pages/snackbar/index' },
  { name: 'Badge', description: '圆点、数字角标和图标叠加', url: '/pages/badge/index' },
]

definePageJson({
  navigationBarTitleText: 'MIUIX',
})
</script>

<template>
  <view class="component-index">
    <view class="component-index__title" aria-role="heading">组件</view>
    <view class="component-index__list">
      <navigator
        v-for="component in components"
        :key="component.name"
        class="component-index__item"
        :url="component.url"
        hover-class="component-index__item--pressed"
      >
        <view class="component-index__summary">
          <MiuixText custom-class="component-index__name" variant="inherit" :text="component.name" />
          <MiuixText custom-class="component-index__description" variant="inherit" :text="component.description" />
        </view>
        <MiuixText custom-class="component-index__arrow" :aria-hidden="true" variant="inherit" text="›" />
      </navigator>
    </view>
  </view>
</template>

<style>
.component-index {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  color: #1a1a1a;
}

.component-index__title {
  margin-bottom: 32rpx;
  font-size: 64rpx;
  font-weight: 700;
  line-height: 1.16;
}

.component-index__list {
  overflow: hidden;
  background: #fff;
  border-radius: 32rpx;
}

.component-index__item {
  display: flex;
  gap: 24rpx;
  align-items: center;
  justify-content: space-between;
  padding: 24rpx 32rpx;
}

.component-index__item + .component-index__item {
  border-top: 1rpx solid #eee;
}

.component-index__item--pressed {
  background: #f0f0f0;
}

.component-index__summary {
  display: flex;
  flex-direction: column;
  gap: 4rpx;
}

.component-index__name {
  font-size: 34rpx;
  line-height: 1.35;
}

.component-index__description {
  font-size: 26rpx;
  color: #595959;
}

.component-index__arrow {
  flex: none;
  font-size: 44rpx;
  line-height: 1;
  color: #767676;
}
</style>
