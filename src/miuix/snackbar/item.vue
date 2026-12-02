<script setup lang="ts">
import type { SnackbarDismiss, SnackbarEntry } from './use-snackbar'
import { computed, ref } from 'wevu'
import MiuixIcon from '../icon/index.vue'
import MiuixText from '../text/index.vue'
import { snackbarColors } from './use-snackbar'

defineOptions({
  options: { virtualHost: true },
})

const props = defineProps<{
  entry: SnackbarEntry
  canSwipeToDismiss: boolean
  colors?: Partial<typeof snackbarColors>
}>()

const emit = defineEmits<{
  action: [id: number]
  dismiss: [request: SnackbarDismiss]
}>()

defineComponentJson({
  component: true,
})

interface Gesture {
  id: number
  x: number
  y: number
  startTime: number
  horizontal: boolean
}

const dragX = ref(0)
const dragging = ref(false)
let gesture: Gesture | undefined
let suppressTapUntil = -1

const actionContentColor = computed(() => props.colors?.actionContentColor ?? snackbarColors.actionContentColor)
const dismissActionColor = computed(() => props.colors?.dismissActionContentColor ?? snackbarColors.dismissActionContentColor)

const itemStyle = computed(() => {
  const colors = props.colors
  return {
    '--miuix-snackbar-container': colors?.containerColor ?? snackbarColors.containerColor,
    '--miuix-snackbar-content': colors?.contentColor ?? snackbarColors.contentColor,
    '--miuix-snackbar-action-bg': colors?.actionContainerColor ?? snackbarColors.actionContainerColor,
    '--miuix-snackbar-drag': `${dragX.value}px`,
  }
})

function onTouchStart(event: WechatMiniprogram.TouchEvent) {
  if (!props.canSwipeToDismiss || props.entry.exit || gesture) {
    return
  }
  const touch = event.changedTouches[0]
  if (touch) {
    suppressTapUntil = -1
    gesture = { id: touch.identifier, x: touch.clientX, y: touch.clientY, startTime: event.timeStamp, horizontal: false }
  }
}

function resetGesture() {
  gesture = undefined
  dragging.value = false
  dragX.value = 0
}

function updateDrag(current: Gesture, touch: WechatMiniprogram.TouchDetail) {
  const dx = touch.clientX - current.x
  const dy = touch.clientY - current.y
  if (!current.horizontal && Math.max(Math.abs(dx), Math.abs(dy)) > 8) {
    if (Math.abs(dy) >= Math.abs(dx)) {
      resetGesture()
      return
    }
    current.horizontal = true
    dragging.value = true
  }
  if (current.horizontal) {
    dragX.value = dx
  }
}

function onTouchMove(event: WechatMiniprogram.TouchEvent) {
  const current = gesture
  if (!current || props.entry.exit || !props.canSwipeToDismiss) {
    return
  }
  const touch = event.changedTouches.find(touch => touch.identifier === current.id)
  if (touch) {
    updateDrag(current, touch)
  }
}

function onTouchEnd(event: WechatMiniprogram.TouchEvent) {
  const current = gesture
  if (!current) {
    return
  }
  const touch = event.changedTouches.find(touch => touch.identifier === current.id)
  if (!touch) {
    return
  }
  if (!props.entry.exit && props.canSwipeToDismiss) {
    updateDrag(current, touch)
    if (current.horizontal) {
      suppressTapUntil = event.timeStamp + 250
      const distance = Math.abs(dragX.value)
      const elapsed = Math.max(1, event.timeStamp - current.startTime)
      if (distance >= 72 || (distance >= 28 && distance / elapsed >= 0.5)) {
        emit('dismiss', { id: props.entry.id, direction: dragX.value < 0 ? 'left' : 'right' })
      }
    }
  }
  resetGesture()
}

function onTouchCancel(event: WechatMiniprogram.TouchEvent) {
  if (gesture?.horizontal) {
    suppressTapUntil = event.timeStamp + 250
  }
  resetGesture()
}

function onAction(event: WechatMiniprogram.BaseEvent) {
  if (!props.entry.exit && event.timeStamp > suppressTapUntil) {
    emit('action', props.entry.id)
  }
}

function onDismiss(event: WechatMiniprogram.BaseEvent) {
  if (!props.entry.exit && event.timeStamp > suppressTapUntil) {
    emit('dismiss', { id: props.entry.id })
  }
}
</script>

<template>
  <view class="miuix-snackbar-item">
    <view
      class="miuix-snackbar-item__surface"
      :class="{
        'miuix-snackbar-item__surface--dragging': dragging && !entry.exit,
        'miuix-snackbar-item__surface--leaving': entry.exit,
        'miuix-snackbar-item__surface--left': entry.exit === 'left',
        'miuix-snackbar-item__surface--right': entry.exit === 'right',
      }"
      :style="itemStyle"
      @touchstart="onTouchStart"
      @touchmove="onTouchMove"
      @touchend="onTouchEnd"
      @touchcancel="onTouchCancel"
    >
      <view class="miuix-snackbar-item__message" aria-live="polite">
        <MiuixText :text="entry.message" variant="body2" :max-lines="2" overflow="ellipsis" />
      </view>
      <button
        v-if="entry.actionLabel"
        class="miuix-snackbar-item__action"
        hover-class="miuix-snackbar-item__control--pressed"
        :disabled="!!entry.exit"
        @tap.stop="onAction"
      >
        <MiuixText :text="entry.actionLabel" :color="actionContentColor" variant="inherit" :font-size="15" :font-weight="400" :soft-wrap="false" overflow="ellipsis" block />
      </button>
      <button
        v-if="entry.withDismissAction"
        class="miuix-snackbar-item__dismiss"
        hover-class="miuix-snackbar-item__control--pressed"
        :disabled="!!entry.exit"
        aria-label="关闭提示"
        @tap.stop="onDismiss"
      >
        <MiuixIcon name="close-1" :size="20" :tint="dismissActionColor" />
      </button>
    </view>
  </view>
</template>

<style>
.miuix-snackbar-item {
  animation: miuix-snackbar-enter 200ms ease-out;
}

.miuix-snackbar-item__surface {
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  align-items: center;
  min-height: 48px;
  padding: 12px;
  color: var(--miuix-snackbar-content);
  pointer-events: auto;
  background: var(--miuix-snackbar-container);
  border-radius: 16px;
  box-shadow: 0 2px 10px rgb(0 0 0 / 10%);
  transform: translateX(var(--miuix-snackbar-drag));
  transition:
    transform 180ms ease-out,
    opacity 180ms ease-out;
}

.miuix-snackbar-item__surface--dragging {
  transition: none;
}

.miuix-snackbar-item__surface--leaving {
  pointer-events: none;
  opacity: 0;
  transform: translateY(12px);
}

.miuix-snackbar-item__surface--left {
  transform: translateX(-100vw);
}

.miuix-snackbar-item__surface--right {
  transform: translateX(100vw);
}

.miuix-snackbar-item__message {
  flex: 1;
  min-width: 0;
}

button.miuix-snackbar-item__action,
button.miuix-snackbar-item__dismiss {
  box-sizing: border-box;
  display: inline-flex;
  flex: none;
  align-items: center;
  justify-content: center;
  min-height: 26px;
  padding: 0;
  margin: 0;
  line-height: 1.2;
  border: 0;
  border-radius: 999px;
}

button.miuix-snackbar-item__action::after,
button.miuix-snackbar-item__dismiss::after {
  border: 0;
}

button.miuix-snackbar-item__action {
  width: auto;
  min-width: 26px;
  max-width: 45%;
  padding: 0 12px;
  overflow: hidden;
  background: var(--miuix-snackbar-action-bg);
}

button.miuix-snackbar-item__dismiss {
  width: 28px;
  height: 28px;
  background: transparent;
}

.miuix-snackbar-item__control--pressed {
  opacity: 0.7;
}

@keyframes miuix-snackbar-enter {
  from {
    opacity: 0;
    transform: translateY(12px);
  }

  to {
    opacity: 1;
    transform: translateY(0);
  }
}
</style>
