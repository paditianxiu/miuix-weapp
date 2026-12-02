<script setup lang="ts">
import { computed, onUnmounted, ref, useBoundingClientRect, watch } from 'wevu'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  cornerRadius?: number
  insideMargin?: number | string
  backgroundColor?: string
  contentColor?: string
  clickable?: boolean
  contentDescription?: string
  pressFeedbackType?: 'none' | 'sink' | 'tilt'
  showIndication?: boolean
  holdDownState?: boolean
}>(), {
  cornerRadius: 16,
  insideMargin: 0,
  backgroundColor: '#fff',
  contentColor: '#000',
  pressFeedbackType: 'none',
})

const emit = defineEmits<{
  click: []
  longpress: []
}>()

defineComponentJson({
  component: true,
})

interface TouchPoint {
  clientX: number
  clientY: number
}

const getRect = useBoundingClientRect()
const pressed = ref(false)
const tilt = ref({ top: true, left: true })
let startTouch: TouchPoint | undefined
let releaseTimer: ReturnType<typeof setTimeout> | undefined

const showPress = computed(() => props.clickable && (pressed.value || props.holdDownState))
const cardClasses = computed(() => ({
  'miuix-card--indicated': showPress.value && props.showIndication,
  'miuix-card--sink': showPress.value && props.pressFeedbackType === 'sink',
  'miuix-card--tilt': showPress.value && props.pressFeedbackType === 'tilt',
}))
const cardStyle = computed(() => ({
  'backgroundColor': props.backgroundColor,
  'color': props.contentColor,
  'borderRadius': `${props.cornerRadius}px`,
  'padding': typeof props.insideMargin === 'number' ? `${props.insideMargin}px` : props.insideMargin,
  '--miuix-card-tilt-x': tilt.value.top ? '4deg' : '-4deg',
  '--miuix-card-tilt-y': tilt.value.left ? '-4deg' : '4deg',
  '--miuix-card-tilt-origin': `${tilt.value.top ? 'bottom' : 'top'} ${tilt.value.left ? 'right' : 'left'}`,
}))

function clearReleaseTimer() {
  if (releaseTimer !== undefined) {
    clearTimeout(releaseTimer)
    releaseTimer = undefined
  }
}

function cancelPress() {
  clearReleaseTimer()
  startTouch = undefined
  pressed.value = false
}

function onPress(event: WechatMiniprogram.TouchEvent) {
  clearReleaseTimer()
  const touch = event.touches[0]
  startTouch = touch
  pressed.value = true

  if (props.pressFeedbackType === 'tilt' && touch) {
    void getRect('.miuix-card').then((rect) => {
      if (!rect || startTouch !== touch) {
        return
      }

      tilt.value = {
        top: touch.clientY < rect.top + rect.height / 2,
        left: touch.clientX < rect.left + rect.width / 2,
      }
    })
  }
}

function onMove(event: WechatMiniprogram.TouchEvent) {
  const touch = event.touches[0]
  if (startTouch && touch
    && (Math.abs(touch.clientX - startTouch.clientX) > 8 || Math.abs(touch.clientY - startTouch.clientY) > 8)) {
    cancelPress()
  }
}

function onRelease() {
  if (pressed.value) {
    clearReleaseTimer()
    // Hold the feedback briefly so it is visible even on a quick tap.
    releaseTimer = setTimeout(cancelPress, 75)
  }
}

watch(() => props.clickable, (clickable) => {
  if (!clickable) {
    cancelPress()
  }
})
onUnmounted(cancelPress)
</script>

<template>
  <view v-if="!clickable" class="miuix-card miuix-card__column" :style="cardStyle">
    <slot />
  </view>
  <view
    v-else
    class="miuix-card"
    :class="cardClasses"
    :style="cardStyle"
    aria-role="button"
    :aria-label="contentDescription"
    @touchstart="onPress"
    @touchmove="onMove"
    @touchend="onRelease"
    @touchcancel="cancelPress"
    @tap="emit('click')"
    @longpress.stop="emit('longpress')"
  >
    <view v-if="showIndication" class="miuix-card__indication" :aria-hidden="true" />
    <view class="miuix-card__column">
      <slot />
    </view>
  </view>
</template>

<style>
.miuix-card {
  position: relative;
  box-sizing: border-box;
  min-width: 0;
  overflow: hidden;
  transform-origin: var(--miuix-card-tilt-origin, center);
  transition: transform 170ms ease-out;
}

.miuix-card__column {
  position: relative;
  display: flex;
  flex-direction: column;
  min-width: 0;
}

.miuix-card__indication {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: #000;
  opacity: 0;
  transition: opacity 170ms ease-out;
}

.miuix-card--indicated > .miuix-card__indication {
  opacity: 0.08;
}

.miuix-card--sink {
  transform: scale(0.96);
}

.miuix-card--tilt {
  transform: perspective(560px) rotateX(var(--miuix-card-tilt-x)) rotateY(var(--miuix-card-tilt-y));
}
</style>
