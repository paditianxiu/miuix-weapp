<script setup lang="ts">
import { ref } from 'wevu'
import MiuixIconButton from '../../miuix/icon-button/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'
import MiuixText from '../../miuix/text/index.vue'

const count = ref(0)
const favorited = ref(false)

function increment() {
  count.value += 1
}

function toggleFavorite() {
  favorited.value = !favorited.value
  increment()
}

definePageJson({
  navigationBarTitleText: 'IconButton',
  navigationBarBackgroundColor: '#f7f7f7',
  navigationBarTextStyle: 'black',
  backgroundColor: '#f7f7f7',
})
</script>

<template>
  <view class="icon-button-demo">
    <view class="icon-button-demo__title" aria-role="heading">IconButton</view>
    <view class="icon-button-demo__card">
      <view class="icon-button-demo__group">
        <MiuixText custom-class="icon-button-demo__label" variant="inherit" text="默认与禁用" />
        <view class="icon-button-demo__row">
          <MiuixIconButton name="more" content-description="更多" @click="increment" />
          <MiuixIconButton
            :name="favorited ? 'favorites-fill' : 'favorites'"
            :content-description="favorited ? '取消收藏' : '收藏'"
            @click="toggleFavorite"
          />
          <MiuixIconButton name="more" content-description="更多" disabled @click="increment" />
          <MiuixIconButton name="favorites" content-description="收藏" disabled @click="toggleFavorite" />
        </view>
      </view>
      <view class="icon-button-demo__group">
        <MiuixText custom-class="icon-button-demo__label" variant="inherit" text="背景、圆角与常驻按压态" />
        <view class="icon-button-demo__row">
          <MiuixIconButton name="search" background-color="#eaf2ff" content-description="搜索" @click="increment" />
          <MiuixIconButton
            :min-width="48"
            :min-height="48"
            :corner-radius="16"
            background-color="#3482ff"
            content-description="添加"
            @click="increment"
          >
            <MiuixIcon name="add" tint="#fff" />
          </MiuixIconButton>
          <MiuixIconButton name="edit" hold-down-state content-description="编辑" @click="increment" />
        </view>
      </view>
      <MiuixText custom-class="icon-button-demo__label" variant="inherit" :text="`已点击 ${count} 次`" />
    </view>
  </view>
</template>

<style>
.icon-button-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  color: #1a1a1a;
  background: #f7f7f7;
}

.icon-button-demo__title {
  margin-bottom: 24rpx;
  font-size: 64rpx;
  font-weight: 700;
  line-height: 1.16;
}

.icon-button-demo__card,
.icon-button-demo__group {
  display: flex;
  flex-direction: column;
}

.icon-button-demo__card {
  gap: 32rpx;
  padding: 24rpx;
  background: #fff;
  border-radius: 32rpx;
}

.icon-button-demo__group {
  gap: 12rpx;
}

.icon-button-demo__row {
  display: flex;
  flex-wrap: wrap;
  gap: 24rpx;
  align-items: center;
}

.icon-button-demo__label {
  font-size: 26rpx;
  color: #595959;
}
</style>
