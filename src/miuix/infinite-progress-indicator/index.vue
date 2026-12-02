<script setup lang="ts">
import { computed } from 'wevu'
import { positiveSize } from '../progress-indicator/defaults'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  color?: string
  size?: number
  strokeWidth?: number
  orbitingDotSize?: number
  contentDescription?: string
}>(), {
  color: '#808080',
  size: 20,
  strokeWidth: 2,
  orbitingDotSize: 2,
  contentDescription: '加载中',
})

defineComponentJson({
  component: true,
})

const indicatorStyle = computed(() => {
  const size = positiveSize(props.size, 20)
  const stroke = Math.min(positiveSize(props.strokeWidth, 2), size / 2)
  const radius = (size - stroke) / 2
  const dotRadius = Math.min(positiveSize(props.orbitingDotSize, 2), radius)
  return {
    '--miuix-infinite-size': `${size}px`,
    '--miuix-infinite-stroke': `${stroke}px`,
    '--miuix-infinite-color': props.color,
    '--miuix-infinite-dot': `${dotRadius * 2}px`,
    '--miuix-infinite-orbit': `${Math.max(0, radius - dotRadius * 2)}px`,
  }
})
</script>

<template>
  <view class="miuix-infinite-progress" :style="indicatorStyle" aria-role="progressbar" :aria-label="contentDescription">
    <view class="miuix-infinite-progress__orbit">
      <view class="miuix-infinite-progress__dot" />
    </view>
  </view>
</template>

<style>
.miuix-infinite-progress {
  position: relative;
  box-sizing: border-box;
  flex: none;
  width: var(--miuix-infinite-size);
  height: var(--miuix-infinite-size);
  border: var(--miuix-infinite-stroke) solid var(--miuix-infinite-color);
  border-radius: 50%;
}

.miuix-infinite-progress__orbit {
  position: absolute;
  inset: 0;
  animation: miuix-infinite-progress-orbit 800ms linear infinite;
}

.miuix-infinite-progress__dot {
  position: absolute;
  top: 50%;
  left: 50%;
  width: var(--miuix-infinite-dot);
  height: var(--miuix-infinite-dot);
  margin-left: var(--miuix-infinite-orbit);
  background-color: var(--miuix-infinite-color);
  border-radius: 50%;
  transform: translate(-50%, -50%);
}

@keyframes miuix-infinite-progress-orbit {
  to {
    transform: rotate(360deg);
  }
}
</style>
