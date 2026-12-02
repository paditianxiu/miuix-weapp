<script setup lang="ts">
import type { ProgressIndicatorColors } from '../progress-indicator/defaults'
import { computed } from 'wevu'
import { normalizeProgress, positiveSize, progressIndicatorColors } from '../progress-indicator/defaults'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  progress?: number | null
  size?: number
  strokeWidth?: number
  colors?: ProgressIndicatorColors
  contentDescription?: string
}>(), {
  progress: null,
  size: 30,
  strokeWidth: 4,
})

defineComponentJson({
  component: true,
})

const indeterminate = computed(() => props.progress == null)
const value = computed(() => normalizeProgress(props.progress ?? 0))
const angle = computed(() => value.value * 360)
const ringStyle = computed(() => {
  const size = positiveSize(props.size, 30)
  const stroke = Math.min(positiveSize(props.strokeWidth, 4), size / 2)
  const foreground = props.colors?.foregroundColor ?? progressIndicatorColors.foregroundColor
  const background = props.colors?.backgroundColor ?? progressIndicatorColors.backgroundColor
  return {
    '--miuix-circular-size': `${size}px`,
    '--miuix-circular-radius': `${size / 2}px`,
    '--miuix-circular-stroke': `${stroke}px`,
    '--miuix-circular-fill': foreground,
    '--miuix-circular-track': value.value === 1 ? foreground : background,
  }
})

const firstHalfStyle = computed(() => indeterminate.value
  ? undefined
  : { transform: `rotate(${Math.min(angle.value, 180) - 180}deg)` })
const secondHalfStyle = computed(() => ({
  transform: `rotate(${angle.value - 180}deg)`,
}))
const endCapStyle = computed(() => indeterminate.value
  ? undefined
  : { transform: `rotate(${angle.value}deg)` })
</script>

<template>
  <view
    class="miuix-circular-progress"
    :class="{ 'miuix-circular-progress--indeterminate': indeterminate }"
    :style="ringStyle"
    aria-role="progressbar"
    :aria-label="contentDescription ?? (indeterminate ? '加载中' : '进度')"
    :aria-valuemin="0"
    :aria-valuemax="100"
    :aria-valuenow="indeterminate ? null : Math.round(value * 100)"
  >
    <view class="miuix-circular-progress__track" />
    <view v-if="value < 1" class="miuix-circular-progress__arc">
      <view v-if="indeterminate || value > 0" class="miuix-circular-progress__clip miuix-circular-progress__clip--first">
        <view class="miuix-circular-progress__semicircle" :style="firstHalfStyle" />
      </view>
      <view v-if="angle > 180" class="miuix-circular-progress__clip miuix-circular-progress__clip--second">
        <view class="miuix-circular-progress__semicircle" :style="secondHalfStyle" />
      </view>
      <view class="miuix-circular-progress__cap" />
      <view v-if="indeterminate || value > 0" class="miuix-circular-progress__end" :style="endCapStyle">
        <view class="miuix-circular-progress__cap" />
      </view>
    </view>
  </view>
</template>

<style>
.miuix-circular-progress {
  position: relative;
  flex: none;
  width: var(--miuix-circular-size);
  height: var(--miuix-circular-size);
}

.miuix-circular-progress__track,
.miuix-circular-progress__arc,
.miuix-circular-progress__end {
  position: absolute;
  inset: 0;
}

.miuix-circular-progress__track {
  box-sizing: border-box;
  border: var(--miuix-circular-stroke) solid var(--miuix-circular-track);
  border-radius: 50%;
}

/* Each window reveals the portion of a rotating semicircle inside that half of the ring. */
.miuix-circular-progress__clip {
  position: absolute;
  top: 0;
  width: 50%;
  height: 100%;
  overflow: hidden;
}

.miuix-circular-progress__clip--first {
  left: 50%;
}

.miuix-circular-progress__clip--second {
  left: 0;
}

.miuix-circular-progress__semicircle {
  position: absolute;
  top: 0;
  left: 0;
  box-sizing: border-box;
  width: 100%;
  height: 100%;
  border: var(--miuix-circular-stroke) solid var(--miuix-circular-fill);
  border-left: 0;
  border-radius: 0 var(--miuix-circular-radius) var(--miuix-circular-radius) 0;
  transform-origin: 0 50%;
}

.miuix-circular-progress__clip--second .miuix-circular-progress__semicircle {
  left: 100%;
}

.miuix-circular-progress__cap {
  position: absolute;
  top: 0;
  left: 50%;
  width: var(--miuix-circular-stroke);
  height: var(--miuix-circular-stroke);
  background-color: var(--miuix-circular-fill);
  border-radius: 50%;
  transform: translateX(-50%);
}

.miuix-circular-progress--indeterminate .miuix-circular-progress__arc {
  animation: miuix-circular-progress-spin 1000ms linear infinite;
}

.miuix-circular-progress--indeterminate .miuix-circular-progress__semicircle {
  animation: miuix-circular-progress-sweep 1600ms linear infinite;
}

.miuix-circular-progress--indeterminate .miuix-circular-progress__end {
  animation: miuix-circular-progress-end 1600ms linear infinite;
}

@keyframes miuix-circular-progress-spin {
  from {
    transform: rotate(90deg);
  }

  to {
    transform: rotate(450deg);
  }
}

@keyframes miuix-circular-progress-sweep {
  0%,
  100% {
    transform: rotate(-150deg);
  }

  50% {
    transform: rotate(-60deg);
  }
}

@keyframes miuix-circular-progress-end {
  0%,
  100% {
    transform: rotate(30deg);
  }

  50% {
    transform: rotate(120deg);
  }
}
</style>
