<script setup lang="ts">
import MiuixCard from '../../miuix/card/index.vue'
import MiuixSmallTitle from '../../miuix/small-title/index.vue'
import MiuixText from '../../miuix/text/index.vue'

definePageJson({
  navigationBarTitleText: 'SmallTitle',
  navigationBarBackgroundColor: '#f7f7f7',
  navigationBarTextStyle: 'black',
  backgroundColor: '#f7f7f7',
})
</script>

<template>
  <view class="small-title-demo">
    <view class="small-title-demo__groups">
      <view>
        <MiuixSmallTitle text="常规设置" />
        <MiuixCard :inside-margin="16">
          <MiuixText text="显示与亮度" />
        </MiuixCard>
      </view>
      <view>
        <MiuixSmallTitle text="高级设置" text-color="#3482ff" inside-margin="4px 16px" />
        <MiuixCard :inside-margin="16">
          <MiuixText text="开发者选项" />
        </MiuixCard>
      </view>
    </view>
  </view>
</template>

<style>
.small-title-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  background: #f7f7f7;
}

.small-title-demo__groups {
  display: flex;
  flex-direction: column;
  gap: 24rpx;
  max-width: 600px;
  margin: 0 auto;
}
</style>
