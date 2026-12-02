<script setup lang="ts">
import type { MiuixIconName } from '../icon/symbols'
import { computed } from 'wevu'
import MiuixIcon from '../icon/index.vue'
import { usePressFeedback } from '../use-press-feedback'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  name?: MiuixIconName
  iconSize?: number | string
  contentDescription?: string
  disabled?: boolean
  containerColor?: string
  contentColor?: string
  cornerRadius?: number
  minWidth?: number
  minHeight?: number
  shadowElevation?: number
  placement?: 'inline' | 'bottom-start' | 'bottom-center' | 'bottom-end'
}>(), {
  iconSize: 24,
  containerColor: '#3482ff',
  contentColor: '#fff',
  cornerRadius: 999,
  minWidth: 60,
  minHeight: 60,
  shadowElevation: 4,
  placement: 'inline',
})

const emit = defineEmits<{
  click: []
}>()

defineComponentJson({
  component: true,
})

const { pressed, tapFeedback, onPress, onRelease, onTap } = usePressFeedback(() => props.disabled, () => emit('click'))
const buttonClasses = computed(() => ({
  'miuix-fab--fixed': props.placement !== 'inline',
  'miuix-fab--fixed-start': props.placement === 'bottom-start',
  'miuix-fab--fixed-center': props.placement === 'bottom-center',
  'miuix-fab--fixed-end': props.placement === 'bottom-end',
  'miuix-fab--pressed': pressed.value && !props.disabled,
}))
const buttonStyle = computed(() => {
  const elevation = props.shadowElevation

  return {
    minWidth: `${props.minWidth}px`,
    minHeight: `${props.minHeight}px`,
    borderRadius: `${props.cornerRadius}px`,
    backgroundColor: props.containerColor,
    color: props.contentColor,
    boxShadow: !props.disabled && elevation > 0 && elevation < Infinity
      ? `0 ${elevation}px ${elevation * 2}px rgba(0, 0, 0, 0.18)`
      : 'none',
  }
})
</script>

<template>
  <button
    class="miuix-fab"
    :class="buttonClasses"
    :style="buttonStyle"
    :aria-label="contentDescription"
    :disabled="disabled"
    hover-class="none"
    @touchstart="onPress"
    @touchend="onRelease"
    @touchcancel="onRelease"
    @tap="onTap"
  >
    <view class="miuix-fab__feedback miuix-fab__feedback--press" :aria-hidden="true" />
    <view v-if="tapFeedback === 1" class="miuix-fab__feedback miuix-fab__feedback--tap" :aria-hidden="true" />
    <view v-else-if="tapFeedback === 2" class="miuix-fab__feedback miuix-fab__feedback--tap" :aria-hidden="true" />
    <view class="miuix-fab__content">
      <MiuixIcon v-if="name" :name="name" :size="iconSize" :tint="contentColor" />
      <slot v-else />
    </view>
  </button>
</template>

<style>
button.miuix-fab {
  position: relative;
  box-sizing: border-box;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: auto;
  padding: 0 16px;
  margin: 0;
  overflow: hidden;
  line-height: 1;
  vertical-align: middle;
  border: 0;
}

button.miuix-fab[disabled] {
  opacity: 0.5;
}

.miuix-fab::after {
  border: 0;
}

button.miuix-fab--fixed {
  position: fixed;
  bottom: 16px;
  bottom: calc(16px + env(safe-area-inset-bottom));
  z-index: 10;
}

.miuix-fab--fixed-start {
  left: 16px;
}

.miuix-fab--fixed-center {
  left: 50%;
  transform: translateX(-50%);
}

.miuix-fab--fixed-end {
  right: 16px;
}

.miuix-fab__feedback {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: #000;
  opacity: 0;
}

.miuix-fab__feedback--press {
  transition: opacity 140ms ease-out;
}

.miuix-fab__feedback--tap {
  animation: miuix-fab-tap 220ms ease-out;
}

.miuix-fab--pressed > .miuix-fab__feedback--press {
  opacity: 0.1;
}

.miuix-fab--pressed > .miuix-fab__feedback--tap {
  visibility: hidden;
}

@keyframes miuix-fab-tap {
  0%,
  30% {
    opacity: 0.1;
  }

  100% {
    opacity: 0;
  }
}

.miuix-fab__content {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
