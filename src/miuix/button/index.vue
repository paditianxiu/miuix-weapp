<script setup lang="ts">
import { computed, ref, watch } from 'wevu'
import MiuixInfiniteProgressIndicator from '../infinite-progress-indicator/index.vue'
import MiuixText from '../text/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  variant?: 'secondary' | 'primary' | 'text'
  text?: string
  disabled?: boolean
  loading?: boolean
  block?: boolean
  contentDescription?: string
}>(), {
  variant: 'secondary',
})

const emit = defineEmits<{
  click: []
}>()

defineComponentJson({
  component: true,
})

const inactive = computed(() => props.disabled || props.loading)
const pressed = ref(false)
const tapFeedback = ref(0)
const buttonClasses = computed(() => ({
  'miuix-button--primary': props.variant === 'primary',
  'miuix-button--text': props.variant === 'text',
  'miuix-button--disabled': props.disabled,
  'miuix-button--block': props.block,
  'miuix-button--pressed': pressed.value && !inactive.value,
}))

watch(inactive, (blocked) => {
  if (blocked) {
    pressed.value = false
    tapFeedback.value = 0
  }
})

function onPress() {
  if (!inactive.value) {
    pressed.value = true
  }
}

function onRelease() {
  pressed.value = false
}

function onTap() {
  if (!inactive.value) {
    // Alternate overlay nodes so quick consecutive taps restart the CSS animation.
    tapFeedback.value = tapFeedback.value === 1 ? 2 : 1
    emit('click')
  }
}
</script>

<template>
  <button
    class="miuix-button"
    :class="buttonClasses"
    :disabled="inactive"
    :aria-label="contentDescription"
    hover-class="none"
    @touchstart="onPress"
    @touchend="onRelease"
    @touchcancel="onRelease"
    @tap="onTap"
  >
    <view class="miuix-button__feedback" :aria-hidden="true" />
    <view :aria-hidden="true">
      <view v-if="tapFeedback === 1" class="miuix-button__feedback miuix-button__feedback--tap" />
      <view v-else-if="tapFeedback === 2" class="miuix-button__feedback miuix-button__feedback--tap" />
    </view>
    <view class="miuix-button__content">
      <view v-if="loading" aria-hidden="true">
        <MiuixInfiniteProgressIndicator color="currentColor" :size="16" :orbiting-dot-size="1.5" />
      </view>
      <MiuixText v-if="text" variant="inherit" :text="text" />
      <slot v-else />
    </view>
  </button>
</template>

<style>
button.miuix-button,
button.miuix-button[disabled] {
  position: relative;
  box-sizing: border-box;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 58px;
  min-height: 40px;
  padding: 13px 16px;
  margin: 0;
  overflow: hidden;
  font-size: 17px;
  font-weight: 400;
  line-height: 1.2;
  vertical-align: middle;
  color: var(--miuix-button-color, #303030);
  background: var(--miuix-button-background, #f0f0f0);
  border: 0;
  border-radius: 16px;
  transition: transform 140ms ease-out;
}

.miuix-button::after {
  border: 0;
}

.miuix-button__feedback {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: #000;
  opacity: 0;
  transition: opacity 140ms ease-out;
}

.miuix-button--pressed {
  transform: scale(0.97);
}

.miuix-button--pressed > .miuix-button__feedback {
  opacity: 0.1;
}

.miuix-button__feedback--tap {
  animation: miuix-button-tap 220ms ease-out;
}

@keyframes miuix-button-tap {
  from {
    opacity: 0.12;
  }

  to {
    opacity: 0;
  }
}

.miuix-button--primary {
  --miuix-button-background: #3482ff;
  --miuix-button-color: #fff;
}

.miuix-button--text {
  --miuix-button-background: transparent;
  --miuix-button-color: #3482ff;
}

.miuix-button--disabled {
  --miuix-button-background: #f2f2f2;
  --miuix-button-color: #b2b2b2;
}

.miuix-button--primary.miuix-button--disabled {
  --miuix-button-background: #c2d9ff;
  --miuix-button-color: #fff;
}

.miuix-button--text.miuix-button--disabled {
  --miuix-button-background: transparent;
}

.miuix-button--block {
  width: 100%;
}

.miuix-button__content {
  display: flex;
  gap: 8px;
  align-items: center;
  justify-content: center;
  min-width: 0;
}
</style>
