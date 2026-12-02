<script setup lang="ts">
import type { MiuixIconName } from '../miuix-icon/symbols'
import { computed, ref, watch } from 'wevu'
import MiuixIcon from '../miuix-icon/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  name?: MiuixIconName
  iconSize?: number | string
  contentDescription?: string
  disabled?: boolean
  holdDownState?: boolean
  backgroundColor?: string
  minWidth?: number
  minHeight?: number
  cornerRadius?: number
}>(), {
  iconSize: 24,
  minWidth: 40,
  minHeight: 40,
  cornerRadius: 40,
})

const emit = defineEmits<{
  click: []
}>()

defineComponentJson({
  component: true,
})

const pressed = ref(false)
const tapFeedback = ref(0)
const showPress = computed(() => !props.disabled && (pressed.value || props.holdDownState))
const buttonStyle = computed(() => ({
  minWidth: `${props.minWidth}px`,
  minHeight: `${props.minHeight}px`,
  borderRadius: `${props.cornerRadius}px`,
  backgroundColor: props.backgroundColor || 'transparent',
}))

watch(() => props.disabled, (disabled) => {
  if (disabled) {
    pressed.value = false
    tapFeedback.value = 0
  }
})

function onPress() {
  if (!props.disabled) {
    pressed.value = true
  }
}

function onRelease() {
  pressed.value = false
}

function onTap() {
  if (props.disabled) {
    return
  }

  // Remount the feedback node so consecutive taps replay the fade-out.
  tapFeedback.value = tapFeedback.value === 1 ? 2 : 1
  emit('click')
}
</script>

<template>
  <button
    class="miuix-icon-button"
    :class="{ 'miuix-icon-button--pressed': showPress }"
    :style="buttonStyle"
    :disabled="disabled"
    :aria-label="contentDescription"
    hover-class="none"
    @touchstart="onPress"
    @touchend="onRelease"
    @touchcancel="onRelease"
    @tap="onTap"
  >
    <view class="miuix-icon-button__feedback miuix-icon-button__feedback--press" :aria-hidden="true" />
    <view v-if="tapFeedback === 1" class="miuix-icon-button__feedback miuix-icon-button__feedback--tap" :aria-hidden="true" />
    <view v-else-if="tapFeedback === 2" class="miuix-icon-button__feedback miuix-icon-button__feedback--tap" :aria-hidden="true" />
    <view class="miuix-icon-button__content">
      <MiuixIcon v-if="name" :name="name" :size="iconSize" />
      <slot v-else />
    </view>
  </button>
</template>

<style>
button.miuix-icon-button,
button.miuix-icon-button[disabled] {
  position: relative;
  box-sizing: border-box;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: auto;
  padding: 0;
  margin: 0;
  overflow: hidden;
  line-height: 1;
  vertical-align: middle;
  color: inherit;
  border: 0;
}

button.miuix-icon-button[disabled] {
  color: #b2b2b2;
}

.miuix-icon-button::after {
  border: 0;
}

.miuix-icon-button__feedback {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: #000;
  opacity: 0;
}

.miuix-icon-button__feedback--press {
  transition: opacity 140ms ease-out;
}

.miuix-icon-button__feedback--tap {
  animation: miuix-icon-button-tap 220ms ease-out;
}

.miuix-icon-button--pressed > .miuix-icon-button__feedback--press {
  opacity: 0.08;
}

.miuix-icon-button--pressed > .miuix-icon-button__feedback--tap {
  visibility: hidden;
}

@keyframes miuix-icon-button-tap {
  0%,
  30% {
    opacity: 0.08;
  }

  100% {
    opacity: 0;
  }
}

.miuix-icon-button__content {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
}
</style>
