<script setup lang="ts">
import { computed, ref } from 'wevu'
import MiuixCircularProgressIndicator from '../../miuix/circular-progress-indicator/index.vue'
import MiuixInfiniteProgressIndicator from '../../miuix/infinite-progress-indicator/index.vue'
import MiuixLinearProgressIndicator from '../../miuix/linear-progress-indicator/index.vue'
import MiuixSlider from '../../miuix/slider/index.vue'
import MiuixText from '../../miuix/text/index.vue'

const progress = ref(0.5)
const percentLabel = computed(() => `${Math.round(progress.value * 100)}%`)

definePageJson({
  navigationBarTitleText: 'ProgressIndicator',
})
</script>

<template>
  <view class="progress-demo">
    <view class="progress-demo__sections">
      <view class="progress-demo__section">
        <MiuixText :text="`调整进度 · ${percentLabel}`" variant="body1" />
        <MiuixSlider v-model="progress" content-description="调整进度" />
      </view>

      <view class="progress-demo__section">
        <view aria-role="heading">
          <MiuixText text="LinearProgressIndicator" variant="title4" />
        </view>
        <MiuixLinearProgressIndicator :progress="progress" content-description="线性进度" />
        <view class="progress-demo__loading">
          <MiuixText text="加载中" variant="body2" />
          <MiuixLinearProgressIndicator content-description="线性加载动画" />
        </view>
      </view>

      <view class="progress-demo__section">
        <view aria-role="heading">
          <MiuixText text="CircularProgressIndicator" variant="title4" />
        </view>
        <view class="progress-demo__row">
          <view class="progress-demo__sample">
            <MiuixCircularProgressIndicator :progress="progress" content-description="环形进度" />
            <MiuixText :text="percentLabel" variant="body2" />
          </view>
          <view class="progress-demo__sample">
            <MiuixCircularProgressIndicator content-description="环形加载动画" />
            <MiuixText text="加载中" variant="body2" />
          </view>
        </view>
      </view>

      <view class="progress-demo__section">
        <view aria-role="heading">
          <MiuixText text="InfiniteProgressIndicator" variant="title4" />
        </view>
        <view class="progress-demo__row">
          <MiuixInfiniteProgressIndicator />
          <MiuixInfiniteProgressIndicator color="#3482ff" :size="28" :stroke-width="3" :orbiting-dot-size="2.5" content-description="蓝色环绕点加载动画" />
        </view>
      </view>
    </view>
  </view>
</template>

<style>
.progress-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24px;
}

.progress-demo__sections {
  display: flex;
  flex-direction: column;
  gap: 24px;
  max-width: 600px;
  margin: 0 auto;
}

.progress-demo__section {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.progress-demo__section + .progress-demo__section {
  padding-top: 24px;
  border-top: 1px solid rgb(0 0 0 / 8%);
}

.progress-demo__loading {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.progress-demo__row {
  display: flex;
  gap: 32px;
  align-items: center;
}

.progress-demo__sample {
  display: flex;
  flex-direction: column;
  gap: 8px;
  align-items: center;
  min-width: 48px;
}
</style>
