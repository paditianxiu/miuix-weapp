<script setup lang="ts">
import type { MiuixIconName } from './symbols'
import { computed } from 'wevu'
import MiuixText from '../text/index.vue'
import { iconGlyphs, iconNativeColors } from './symbols'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  name?: MiuixIconName
  src?: string
  size?: number | string
  tint?: string | null
  contentDescription?: string | null
}>(), {
  size: 24,
})

defineComponentJson({
  component: true,
})

const iconName = computed(() => {
  const name = props.name
  // eslint-disable-next-line e18e/prefer-object-has-own -- Keep the ES2018 AppService-compatible check.
  return name && Object.prototype.hasOwnProperty.call(iconGlyphs, name) ? name : undefined
})
const glyph = computed(() => iconName.value ? iconGlyphs[iconName.value] : '')
const description = computed(() => props.contentDescription?.trim() ?? '')
const iconStyle = computed(() => {
  const size = typeof props.size === 'number' ? `${props.size}px` : props.size
  const nativeColor = iconName.value ? iconNativeColors[iconName.value] : undefined
  const color = props.tint === null ? (nativeColor ?? '#000') : (props.tint || 'inherit')
  return { width: size, height: size, fontSize: size, color }
})
</script>

<template>
  <view
    v-if="src || glyph"
    class="miuix-icon"
    :style="iconStyle"
    :aria-role="description ? 'img' : null"
    :aria-label="description || null"
    :aria-hidden="!description"
  >
    <image v-if="src" class="miuix-icon__image" :src="src" mode="aspectFit" :aria-hidden="true" />
    <MiuixText v-else custom-class="miuix-icon__glyph" :aria-hidden="true" variant="inherit" :text="glyph" :color="iconStyle.color" />
  </view>
</template>

<style>
@import './symbols.css';

.miuix-icon {
  display: inline-flex;
  flex: none;
  align-items: center;
  justify-content: center;
  vertical-align: middle;
}

.miuix-icon__glyph {
  display: block;
  font-family: 'Miuix Weapp Icons', sans-serif;
  font-style: normal;
  font-weight: normal;
  line-height: 1;
}

.miuix-icon__image {
  display: block;
  width: 100%;
  height: 100%;
}
</style>
