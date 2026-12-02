<script setup lang="ts">
import { ref } from 'wevu'
import MiuixCard from '../../miuix/card/index.vue'

const taps = ref(0)
const longPresses = ref(0)
const held = ref(false)

function onTap() {
  taps.value += 1
}

function onLongPress() {
  longPresses.value += 1
}

function toggleHold() {
  held.value = !held.value
  onLongPress()
}

definePageJson({
  navigationBarTitleText: 'Card',
  navigationBarBackgroundColor: '#f7f7f7',
  navigationBarTextStyle: 'black',
  backgroundColor: '#f7f7f7',
})
</script>

<template>
  <view class="card-demo">
    <view class="card-demo__title" aria-role="heading">Card</view>
    <view class="card-demo__examples">
      <MiuixCard :inside-margin="16" background-color="#3482ff" content-color="#fff">
        <text class="card-demo__theme-title">Card</text>
        <text class="card-demo__theme-description">This is a Card</text>
      </MiuixCard>
      <view class="card-demo__row">
        <view class="card-demo__cell">
          <MiuixCard
            clickable
            :inside-margin="16"
            content-description="下沉反馈，长按切换保持按压"
            press-feedback-type="sink"
            :hold-down-state="held"
            show-indication
            @click="onTap"
            @longpress="toggleHold"
          >
            <text class="card-demo__heading">下沉反馈</text>
            <text class="card-demo__description">长按{{ held ? '解除' : '保持' }}按压</text>
          </MiuixCard>
        </view>
        <view class="card-demo__cell">
          <MiuixCard
            clickable
            :inside-margin="16"
            content-description="倾斜反馈"
            press-feedback-type="tilt"
            @click="onTap"
            @longpress="onLongPress"
          >
            <text class="card-demo__heading">倾斜反馈</text>
            <text class="card-demo__description">轻触卡片四角</text>
          </MiuixCard>
        </view>
      </view>
      <text class="card-demo__count">点击 {{ taps }} 次 · 长按 {{ longPresses }} 次</text>
      <MiuixCard :inside-margin="16">
        <text class="card-demo__heading">基础卡片</text>
        <text class="card-demo__description">可在默认插槽中放入文字、图标或操作按钮。</text>
      </MiuixCard>
    </view>
  </view>
</template>

<style>
.card-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  color: #1a1a1a;
  background: #f7f7f7;
}

.card-demo__title {
  margin-bottom: 24rpx;
  font-size: 64rpx;
  font-weight: 700;
  line-height: 1.16;
}

.card-demo__examples {
  display: flex;
  flex-direction: column;
  gap: 24rpx;
}

.card-demo__row {
  display: flex;
  gap: 24rpx;
}

.card-demo__cell {
  flex: 1;
  min-width: 0;
}

.card-demo__theme-title {
  font-size: 38rpx;
  font-weight: 600;
  line-height: 1.2;
}

.card-demo__theme-description {
  font-size: 34rpx;
  line-height: 1.25;
  color: #aecdff;
}

.card-demo__heading {
  font-size: 36rpx;
  font-weight: 600;
  line-height: 1.3;
}

.card-demo__description {
  margin-top: 8rpx;
  font-size: 28rpx;
  line-height: 1.45;
  opacity: 0.72;
}

.card-demo__count {
  font-size: 26rpx;
  color: #595959;
}
</style>
