<script setup lang="ts">
import { ref } from 'wevu'
import MiuixButton from '../../miuix/button/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'
import MiuixText from '../../miuix/text/index.vue'

const count = ref(0)

function increment() {
  count.value += 1
}

definePageJson({
  navigationBarTitleText: 'Button',
  navigationBarBackgroundColor: '#f7f7f7',
  navigationBarTextStyle: 'black',
  backgroundColor: '#f7f7f7',
})
</script>

<template>
  <view class="button-demo">
    <view class="button-demo__title" aria-role="heading">Button</view>
    <view class="button-demo__card">
      <view class="button-demo__row">
        <MiuixButton variant="primary" text="主要按钮" @click="increment" />
        <MiuixButton text="次要按钮" @click="increment" />
        <MiuixButton variant="text" text="文本按钮" @click="increment" />
      </view>
      <view class="button-demo__row">
        <MiuixButton variant="primary" text="已禁用" disabled @click="increment" />
        <MiuixButton text="加载中" loading @click="increment" />
      </view>
      <MiuixButton block @click="increment">
        <view class="button-demo__label">
          <MiuixIcon name="favorites" :size="20" />
          <MiuixText variant="inherit" text="收藏" />
        </view>
      </MiuixButton>
      <MiuixText custom-class="button-demo__count" variant="inherit" :text="`已点击 ${count} 次`" />
    </view>
  </view>
</template>

<style>
.button-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  color: #1a1a1a;
  background: #f7f7f7;
}

.button-demo__title {
  margin-bottom: 24rpx;
  font-size: 64rpx;
  font-weight: 700;
  line-height: 1.16;
}

.button-demo__card {
  display: flex;
  flex-direction: column;
  gap: 24rpx;
  padding: 24rpx;
  background: #fff;
  border-radius: 32rpx;
}

.button-demo__row {
  display: flex;
  flex-wrap: wrap;
  gap: 16rpx;
}

.button-demo__label {
  display: flex;
  gap: 8px;
  align-items: center;
}

.button-demo__count {
  font-size: 26rpx;
  color: #595959;
}
</style>
