<script setup lang="ts">
import { computed } from 'wevu'

defineOptions({
  externalClasses: ['custom-class'],
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  orientation?: 'horizontal' | 'vertical'
  color?: string
  cornerRadius?: number
  outsidePadding?: number | string
  shadowElevation?: number
  showDivider?: boolean
  contentDescription?: string
}>(), {
  orientation: 'horizontal',
  color: '#fff',
  cornerRadius: 50,
  outsidePadding: '8px 12px',
  shadowElevation: 4,
})

defineComponentJson({
  component: true,
})

const wrapperStyle = computed(() => ({
  padding: typeof props.outsidePadding === 'number' ? `${props.outsidePadding}px` : props.outsidePadding,
}))

const surfaceStyle = computed(() => ({
  backgroundColor: props.color,
  borderRadius: `${props.cornerRadius}px`,
  border: props.showDivider ? '0.75px solid #e5e5e5' : undefined,
  boxShadow: props.shadowElevation > 0 && props.shadowElevation < Infinity
    ? `0 0 ${props.shadowElevation * 2.5}px rgba(0, 0, 0, 0.1)`
    : 'none',
}))

function consumeTap() {
  // A tap on the surface should not activate the parent underneath it.
}
</script>

<template>
  <view class="miuix-floating-toolbar custom-class" :style="wrapperStyle">
    <view
      class="miuix-floating-toolbar__surface"
      :class="{ 'miuix-floating-toolbar__surface--vertical': orientation === 'vertical' }"
      :style="surfaceStyle"
      aria-role="toolbar"
      :aria-label="contentDescription"
      @tap.stop="consumeTap"
    >
      <slot />
    </view>
  </view>
</template>

<style>
.miuix-floating-toolbar {
  box-sizing: border-box;
  display: inline-flex;
  max-width: 100%;
  vertical-align: middle;
  pointer-events: none;
}

.miuix-floating-toolbar__surface {
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  align-items: center;
  padding: 8px;
  pointer-events: auto;
}

.miuix-floating-toolbar__surface--vertical {
  flex-direction: column;
}
</style>
