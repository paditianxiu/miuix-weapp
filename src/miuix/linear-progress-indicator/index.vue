<script setup lang="ts">
import type { ProgressIndicatorColors } from '../progress-indicator/defaults'
import { computed } from 'wevu'
import { normalizeProgress, positiveSize, progressIndicatorColors } from '../progress-indicator/defaults'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  progress?: number | null
  height?: number
  colors?: ProgressIndicatorColors
  contentDescription?: string
}>(), {
  progress: null,
  height: 6,
})

defineComponentJson({
  component: true,
})

const indeterminate = computed(() => props.progress == null)
const value = computed(() => normalizeProgress(props.progress ?? 0))
const height = computed(() => positiveSize(props.height, 6))
const trackStyle = computed(() => ({
  'height': `${height.value}px`,
  'backgroundColor': props.colors?.backgroundColor ?? progressIndicatorColors.backgroundColor,
  '--miuix-linear-progress-fill': props.colors?.foregroundColor ?? progressIndicatorColors.foregroundColor,
}))
const fillStyle = computed(() => ({
  // At zero the reference still draws one round cap.
  width: `calc(${value.value * 100}% + ${height.value * (1 - value.value)}px)`,
}))
</script>

<template>
  <view
    class="miuix-linear-progress"
    :style="trackStyle"
    aria-role="progressbar"
    :aria-label="contentDescription ?? (indeterminate ? '加载中' : '进度')"
    :aria-valuemin="0"
    :aria-valuemax="100"
    :aria-valuenow="indeterminate ? null : Math.round(value * 100)"
  >
    <view v-if="indeterminate" class="miuix-linear-progress__loop">
      <view class="miuix-linear-progress__segment" />
      <view class="miuix-linear-progress__segment miuix-linear-progress__segment--wrap" />
    </view>
    <view v-else class="miuix-linear-progress__fill" :style="fillStyle" />
  </view>
</template>

<style>
.miuix-linear-progress {
  position: relative;
  width: 100%;
  overflow: hidden;
  border-radius: 999px;
}

.miuix-linear-progress__fill,
.miuix-linear-progress__segment {
  height: 100%;
  background-color: var(--miuix-linear-progress-fill);
  border-radius: inherit;
}

.miuix-linear-progress__loop {
  position: absolute;
  inset: 0;
  border-radius: inherit;
  animation: miuix-linear-progress-loop 1250ms linear infinite;
}

.miuix-linear-progress__segment {
  width: 45%;
}

.miuix-linear-progress__segment--wrap {
  position: absolute;
  top: 0;
  left: -100%;
}

@keyframes miuix-linear-progress-loop {
  to {
    transform: translateX(100%);
  }
}
</style>
