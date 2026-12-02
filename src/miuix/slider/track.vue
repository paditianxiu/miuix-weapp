<script setup lang="ts">
import type { SliderOptions, SliderRange } from './model'
import { computed, onUnmounted, ref, useBoundingClientRect, watch } from 'wevu'
import { clamp, getBounds, normalizeValue, resolveValue, sliderColors, toFraction } from './model'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<SliderOptions & {
  modelValue: number | SliderRange
  vertical?: boolean
}>(), {
  enabled: true,
  magnetThreshold: 0.02,
  thickness: 28,
})

const emit = defineEmits<{
  'change': [value: number | SliderRange]
  'change-end': [value: number | SliderRange]
}>()

defineComponentJson({
  component: true,
})

type Thumb = 0 | 1

interface Gesture {
  identifier: number
  start: WechatMiniprogram.TouchDetail
  latest: WechatMiniprogram.TouchDetail
  values: SliderRange
  thumb: Thumb | null
  axis?: { start: number, travel: number }
  anchor?: number
  dragging: boolean
  ended: boolean
}

const getRect = useBoundingClientRect()
const draft = ref<SliderRange>()
const activeThumb = ref<Thumb | null>(null)
let gesture: Gesture | undefined

const bounds = computed(() => getBounds(props.valueRange))
const range = computed(() => Array.isArray(props.modelValue))
const values = computed<SliderRange>(() => {
  const value = props.modelValue
  if (!Array.isArray(value)) {
    return [bounds.value[0], normalizeValue(value, bounds.value)]
  }
  const low = normalizeValue(value[0], bounds.value)
  const high = normalizeValue(value[1], bounds.value)
  return [Math.min(low, high), Math.max(low, high)]
})
const shownValues = computed(() => draft.value ?? values.value)
const flipped = computed(() => Boolean(props.vertical) !== Boolean(props.reverseDirection))
const intervals = computed(() => {
  const steps = props.steps ?? 0
  return steps >= 1 && steps < Infinity ? Math.floor(steps) + 1 : 0
})
const points = computed(() => (props.keyPoints ?? []).filter(point => point >= bounds.value[0] && point <= bounds.value[1]))
const thickness = computed(() => props.thickness > 0 && props.thickness < Infinity ? props.thickness : 28)
const trackStyle = computed(() => {
  const colors = { ...sliderColors, ...props.colors }
  const size = thickness.value
  const length = props.length ?? 0
  const longSize = length > 0 && length < Infinity ? `${length}px` : undefined
  return {
    'width': props.vertical ? undefined : longSize,
    'height': props.vertical ? (longSize ?? '200px') : undefined,
    '--miuix-slider-size': `${size}px`,
    '--miuix-slider-radius': `${size / 2}px`,
    '--miuix-slider-cross-size': `${Math.max(size, 44)}px`,
    '--miuix-slider-thumb-size': `${size * 0.72}px`,
    '--miuix-slider-dot-size': `${size / 3.75}px`,
    '--miuix-slider-track': props.enabled ? colors.backgroundColor : colors.disabledBackgroundColor,
    '--miuix-slider-fill': props.enabled ? colors.foregroundColor : colors.disabledForegroundColor,
    '--miuix-slider-thumb': props.enabled ? colors.thumbColor : colors.disabledThumbColor,
    '--miuix-slider-dot': colors.keyPointColor,
    '--miuix-slider-dot-selected': colors.keyPointForegroundColor,
  }
})

function orient(fraction: number) {
  return flipped.value ? 1 - fraction : fraction
}

function position(value: number) {
  return orient(toFraction(value, bounds.value))
}

function positionStyle(fraction: number) {
  const percent = `${fraction * 100}%`
  return props.vertical ? { top: percent } : { left: percent }
}

const fillStyle = computed(() => {
  const [low, high] = shownValues.value
  const lowPosition = position(low)
  const highPosition = position(high)
  const start = `${Math.min(lowPosition, highPosition) * 100}%`
  const length = `${Math.abs(highPosition - lowPosition) * 100}%`
  return props.vertical ? { top: start, height: length } : { left: start, width: length }
})
const dots = computed(() => {
  if (!props.showKeyPoints) {
    return []
  }

  const tickFractions = points.value.map(point => toFraction(point, bounds.value))
  if (!tickFractions.length && intervals.value) {
    // Dense tracks retain every step for input while limiting the number of rendered dots.
    const stride = Math.ceil(intervals.value / 100)
    for (let index = 0; index < intervals.value; index += stride) {
      tickFractions.push(index / intervals.value)
    }
    tickFractions.push(1)
  }
  const start = toFraction(shownValues.value[0], bounds.value)
  const end = toFraction(shownValues.value[1], bounds.value)
  return tickFractions.map(fraction => ({
    selected: fraction >= start && fraction <= end,
    style: positionStyle(orient(fraction)),
  }))
})

const thumbs = computed(() => {
  const ids: Thumb[] = range.value ? [0, 1] : [1]
  const [low, high] = shownValues.value
  const [min, max] = bounds.value
  return ids.map(id => ({
    id,
    min: range.value && id === 1 ? low : min,
    max: range.value && id === 0 ? high : max,
    value: shownValues.value[id],
    style: positionStyle(position(shownValues.value[id])),
    label: range.value
      ? `${props.contentDescription ? `${props.contentDescription} ` : ''}${id === 0 ? '下限' : '上限'}`
      : props.contentDescription,
  }))
})

function coordinate(touch: WechatMiniprogram.TouchDetail) {
  return props.vertical ? touch.clientY : touch.clientX
}

function resetGesture() {
  gesture = undefined
  draft.value = undefined
  activeThumb.value = null
}

function modelValue([low, high]: SliderRange): number | SliderRange {
  return range.value ? [low, high] : high
}

function applyTouch(current: Gesture) {
  const axis = current.axis
  if (!axis) {
    return
  }

  const delta = coordinate(current.latest) - coordinate(current.start)
  if (!current.dragging) {
    const crossDelta = props.vertical
      ? current.latest.clientX - current.start.clientX
      : current.latest.clientY - current.start.clientY
    if (Math.abs(crossDelta) > 4 && Math.abs(crossDelta) > Math.abs(delta)) {
      resetGesture()
      return
    }
    current.dragging = Math.abs(delta) > 4
    if (!current.dragging && !current.ended) {
      return
    }
  }

  const [low, high] = current.values
  const pointer = current.dragging ? coordinate(current.latest) : coordinate(current.start)
  const fraction = current.anchor === undefined
    ? orient(clamp((pointer - axis.start) / axis.travel, 0, 1))
    : clamp(current.anchor + (flipped.value ? -delta : delta) / axis.travel, 0, 1)
  const lowerFraction = toFraction(low, bounds.value)
  if (current.thumb === null && fraction !== lowerFraction) {
    // Coincident thumbs separate in the direction of the first movement.
    current.thumb = fraction < lowerFraction ? 0 : 1
    activeThumb.value = current.thumb
  }
  if (current.thumb !== null && (current.dragging || current.anchor === undefined)) {
    const magnet = props.magnetThreshold ?? 0.02
    const threshold = magnet >= 0 && magnet <= 1 ? magnet : 0.02
    const value = resolveValue(fraction, bounds.value, intervals.value, points.value, threshold)
    const next: SliderRange = current.thumb === 0 ? [Math.min(value, high), high] : [low, Math.max(value, low)]
    if (next[0] !== low || next[1] !== high) {
      current.values = next
      draft.value = next
      emit('change', modelValue(next))
    }
  }

  if (current.ended) {
    const value = modelValue(current.values)
    resetGesture()
    emit('change-end', value)
  }
}

function onTouchStart(event: WechatMiniprogram.TouchEvent) {
  const touch = event.changedTouches[0]
  if (!props.enabled || gesture || !touch) {
    return
  }

  const current: Gesture = {
    identifier: touch.identifier,
    start: touch,
    latest: touch,
    values: values.value,
    thumb: range.value ? null : 1,
    dragging: false,
    ended: false,
  }
  gesture = current
  activeThumb.value = current.thumb
  void getRect('.miuix-slider__track').then((rect) => {
    if (gesture !== current) {
      return
    }
    if (!rect || !props.enabled) {
      resetGesture()
      return
    }

    const size = props.vertical ? rect.width : rect.height
    const travel = (props.vertical ? rect.height : rect.width) - size
    if (travel <= 0) {
      resetGesture()
      return
    }

    const start = (props.vertical ? rect.top : rect.left) + size / 2
    const pointer = coordinate(current.start)
    const lowCenter = start + position(current.values[0]) * travel
    const highCenter = start + position(current.values[1]) * travel
    if (range.value && lowCenter !== highCenter) {
      current.thumb = Math.abs(pointer - lowCenter) < Math.abs(pointer - highCenter) ? 0 : 1
    }
    const center = current.thumb === 0 ? lowCenter : highCenter
    if (Math.abs(pointer - center) <= size * 0.36) {
      current.anchor = toFraction(current.values[current.thumb ?? 1], bounds.value)
    }
    current.axis = { start, travel }
    activeThumb.value = current.thumb
    applyTouch(current)
  }, () => {
    if (gesture === current) {
      resetGesture()
    }
  })
}

function updateTouch(event: WechatMiniprogram.TouchEvent, ended: boolean) {
  const current = gesture
  if (!current || current.ended || !props.enabled) {
    return
  }
  const touch = event.changedTouches.find(touch => touch.identifier === current.identifier)
  if (touch) {
    current.latest = touch
    current.ended = ended
    applyTouch(current)
  }
}

function onTouchMove(event: WechatMiniprogram.TouchEvent) {
  updateTouch(event, false)
}

function onTouchEnd(event: WechatMiniprogram.TouchEvent) {
  updateTouch(event, true)
}

function onTouchCancel(event: WechatMiniprogram.TouchEvent) {
  if (gesture && (!event.changedTouches.length || event.changedTouches.some(touch => touch.identifier === gesture?.identifier))) {
    resetGesture()
  }
}

watch(() => props.enabled, (enabled) => {
  if (!enabled) {
    resetGesture()
  }
})
onUnmounted(resetGesture)
</script>

<template>
  <view
    class="miuix-slider"
    :class="{ 'miuix-slider--vertical': vertical, 'miuix-slider--active': activeThumb !== null }"
    :style="trackStyle"
  >
    <view class="miuix-slider__track">
      <view class="miuix-slider__rail">
        <view class="miuix-slider__fill" :style="fillStyle" />
        <view
          v-for="(dot, index) in dots"
          :key="index"
          aria-hidden="true"
          class="miuix-slider__dot"
          :class="{ 'miuix-slider__dot--selected': dot.selected }"
          :style="dot.style"
        />
        <view
          v-for="thumb in thumbs"
          :key="thumb.id"
          class="miuix-slider__thumb"
          :class="{ 'miuix-slider__thumb--active': activeThumb === thumb.id }"
          :style="thumb.style"
          aria-role="slider"
          :aria-label="thumb.label"
          :aria-disabled="!enabled"
          :aria-valuemin="thumb.min"
          :aria-valuemax="thumb.max"
          :aria-valuenow="thumb.value"
        />
      </view>
    </view>
    <view
      v-if="enabled && vertical"
      class="miuix-slider__hit-area"
      @touchstart="onTouchStart"
      @touchmove.stop="onTouchMove"
      @touchend="onTouchEnd"
      @touchcancel="onTouchCancel"
    />
    <view
      v-else-if="enabled"
      class="miuix-slider__hit-area"
      @touchstart="onTouchStart"
      @touchmove="onTouchMove"
      @touchend="onTouchEnd"
      @touchcancel="onTouchCancel"
    />
  </view>
</template>

<style>
.miuix-slider {
  position: relative;
  display: flex;
  flex: none;
  align-items: center;
  justify-content: center;
  width: 100%;
  min-width: var(--miuix-slider-size);
  height: var(--miuix-slider-cross-size);
}

.miuix-slider--vertical {
  width: var(--miuix-slider-cross-size);
  min-height: var(--miuix-slider-size);
}

.miuix-slider__track {
  position: relative;
  width: 100%;
  height: var(--miuix-slider-size);
  background-color: var(--miuix-slider-track);
  border-radius: var(--miuix-slider-radius);
}

.miuix-slider--vertical .miuix-slider__track {
  width: var(--miuix-slider-size);
  height: 100%;
}

.miuix-slider--active .miuix-slider__track {
  box-shadow: inset 0 0 0 var(--miuix-slider-size) rgb(0 0 0 / 4.4%);
}

.miuix-slider__rail {
  position: absolute;
  inset: 0 var(--miuix-slider-radius);
}

.miuix-slider--vertical .miuix-slider__rail {
  inset: var(--miuix-slider-radius) 0;
}

.miuix-slider__fill {
  position: absolute;
  top: 0;
  box-sizing: content-box;
  height: 100%;
  padding: 0 var(--miuix-slider-radius);
  margin-left: calc(0px - var(--miuix-slider-radius));
  background-color: var(--miuix-slider-fill);
  border-radius: var(--miuix-slider-radius);
}

.miuix-slider--vertical .miuix-slider__fill {
  left: 0;
  width: 100%;
  padding: var(--miuix-slider-radius) 0;
  margin-top: calc(0px - var(--miuix-slider-radius));
  margin-left: 0;
}

.miuix-slider__thumb,
.miuix-slider__dot {
  position: absolute;
  top: 50%;
  border-radius: 50%;
  transform: translate(-50%, -50%);
}

.miuix-slider--vertical .miuix-slider__thumb,
.miuix-slider--vertical .miuix-slider__dot {
  left: 50%;
}

.miuix-slider__dot {
  width: var(--miuix-slider-dot-size);
  height: var(--miuix-slider-dot-size);
  background-color: var(--miuix-slider-dot);
}

.miuix-slider__dot--selected {
  background-color: var(--miuix-slider-dot-selected);
}

.miuix-slider__thumb {
  width: var(--miuix-slider-thumb-size);
  height: var(--miuix-slider-thumb-size);
  background-color: var(--miuix-slider-thumb);
  transition: transform 150ms ease-out;
}

.miuix-slider__thumb--active {
  z-index: 1;
  transform: translate(-50%, -50%) scale(1.127);
}

.miuix-slider__hit-area {
  position: absolute;
  inset: 0;
  z-index: 2;
}
</style>
