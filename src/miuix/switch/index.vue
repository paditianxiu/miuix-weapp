<script setup lang="ts">
import { computed, ref, watch } from 'wevu'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  modelValue?: boolean
  enabled?: boolean
  colors?: Partial<typeof defaultColors>
  contentDescription?: string
}>(), {
  modelValue: false,
  enabled: true,
})

const emit = defineEmits<{
  'update:modelValue': [checked: boolean]
  'change': [checked: boolean]
}>()

const defaultColors = {
  checkedTrackColor: '#3482ff',
  uncheckedTrackColor: '#e6e6e6',
  disabledCheckedTrackColor: '#c2d9ff',
  disabledUncheckedTrackColor: '#f0f0f0',
  checkedThumbColor: '#fff',
  uncheckedThumbColor: '#fff',
  disabledCheckedThumbColor: '#f3f8ff',
  disabledUncheckedThumbColor: '#fcfcfc',
}

defineComponentJson({
  component: true,
})

const thumbTravel = 21
const dragSlop = 4
const pressed = ref(false)
const dragOffset = ref<number | null>(null)

interface Gesture {
  identifier: number
  startX: number
  startY: number
  startOffset: number
  direction: 'pending' | 'horizontal' | 'vertical'
}

let gesture: Gesture | undefined
let suppressTapUntil = -1

const switchStyle = computed(() => {
  const checked = props.modelValue
  const trackKey = props.enabled
    ? (checked ? 'checkedTrackColor' : 'uncheckedTrackColor')
    : (checked ? 'disabledCheckedTrackColor' : 'disabledUncheckedTrackColor')
  const thumbKey = props.enabled
    ? (checked ? 'checkedThumbColor' : 'uncheckedThumbColor')
    : (checked ? 'disabledCheckedThumbColor' : 'disabledUncheckedThumbColor')

  return {
    '--miuix-switch-track': props.colors?.[trackKey] ?? defaultColors[trackKey],
    '--miuix-switch-thumb': props.colors?.[thumbKey] ?? defaultColors[thumbKey],
    '--miuix-switch-offset': `${dragOffset.value ?? (checked ? thumbTravel : 0)}px`,
  }
})

function setChecked(checked: boolean) {
  if (props.enabled && checked !== props.modelValue) {
    emit('update:modelValue', checked)
    emit('change', checked)
  }
}

function resetGesture() {
  gesture = undefined
  pressed.value = false
  dragOffset.value = null
}

function onTouchStart(event: WechatMiniprogram.TouchEvent) {
  const touch = event.changedTouches[0]
  if (!props.enabled || gesture || !touch) {
    return
  }

  suppressTapUntil = -1
  gesture = {
    identifier: touch.identifier,
    startX: touch.clientX,
    startY: touch.clientY,
    startOffset: props.modelValue ? thumbTravel : 0,
    direction: 'pending',
  }
  pressed.value = true
}

function updateGesture(activeGesture: Gesture, touch: WechatMiniprogram.TouchDetail) {
  const deltaX = touch.clientX - activeGesture.startX
  const deltaY = touch.clientY - activeGesture.startY
  if (activeGesture.direction === 'pending' && Math.max(Math.abs(deltaX), Math.abs(deltaY)) > dragSlop) {
    activeGesture.direction = Math.abs(deltaX) > Math.abs(deltaY) ? 'horizontal' : 'vertical'
  }

  if (activeGesture.direction === 'horizontal') {
    dragOffset.value = Math.max(0, Math.min(thumbTravel, activeGesture.startOffset + deltaX))
  }
  else if (activeGesture.direction === 'vertical') {
    pressed.value = false
  }
}

function onTouchMove(event: WechatMiniprogram.TouchEvent) {
  const activeGesture = gesture
  const touch = event.changedTouches.find(touch => touch.identifier === activeGesture?.identifier)
  if (activeGesture && touch) {
    updateGesture(activeGesture, touch)
  }
}

function onTouchEnd(event: WechatMiniprogram.TouchEvent) {
  const activeGesture = gesture
  const touch = event.changedTouches.find(touch => touch.identifier === activeGesture?.identifier)
  if (!activeGesture || !touch) {
    return
  }

  updateGesture(activeGesture, touch)
  if (activeGesture.direction !== 'pending') {
    // Some hosts also dispatch tap after touchend.
    suppressTapUntil = event.timeStamp + 250
  }
  if (dragOffset.value !== null) {
    setChecked(dragOffset.value >= thumbTravel / 2)
  }
  resetGesture()
}

function onTouchCancel(event: WechatMiniprogram.TouchEvent) {
  if (gesture) {
    suppressTapUntil = event.timeStamp + 250
    resetGesture()
  }
}

function onTap(event: WechatMiniprogram.BaseEvent) {
  if (event.timeStamp <= suppressTapUntil) {
    suppressTapUntil = -1
    return
  }
  setChecked(!props.modelValue)
}

watch(() => props.enabled, (enabled) => {
  if (!enabled) {
    resetGesture()
  }
})
</script>

<template>
  <view
    class="miuix-switch"
    :class="{
      'miuix-switch--pressed': enabled && pressed,
      'miuix-switch--dragging': dragOffset !== null,
    }"
    :style="switchStyle"
    aria-role="switch"
    :aria-checked="modelValue"
    :aria-disabled="!enabled"
    :aria-label="contentDescription"
    @touchstart="onTouchStart"
    @touchmove="onTouchMove"
    @touchend="onTouchEnd"
    @touchcancel="onTouchCancel"
    @tap.stop="onTap"
  >
    <view class="miuix-switch__track" :aria-hidden="true">
      <view class="miuix-switch__slider">
        <view class="miuix-switch__thumb" />
      </view>
    </view>
  </view>
</template>

<style>
.miuix-switch {
  display: inline-flex;
  flex: none;
  align-items: center;
  width: 49px;
  height: 44px;
  vertical-align: middle;
  touch-action: pan-y;
}

.miuix-switch__track {
  position: relative;
  width: 100%;
  height: 28px;
  overflow: hidden;
  background-color: var(--miuix-switch-track);
  border-radius: 14px;
  transition: background-color 210ms ease-out;
}

.miuix-switch__slider {
  position: absolute;
  top: 4px;
  left: 4px;
  width: 20px;
  height: 20px;
  transform: translateX(var(--miuix-switch-offset));
  transition: transform 270ms cubic-bezier(0.24, 0.8, 0.35, 1.18);
}

.miuix-switch--dragging .miuix-switch__slider {
  transition: none;
}

.miuix-switch__thumb {
  width: 100%;
  height: 100%;
  background-color: var(--miuix-switch-thumb);
  border-radius: 50%;
  transition:
    transform 150ms ease-out,
    background-color 210ms ease-out;
}

.miuix-switch--pressed .miuix-switch__thumb {
  transform: scale(1.127);
}
</style>
