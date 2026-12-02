<script setup lang="ts">
import { computed } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  text: string
  textColor?: string
  insideMargin?: number | string
}>(), {
  textColor: '#8c93b0',
  insideMargin: '8px 28px',
})

defineComponentJson({
  component: true,
})

const titleStyle = computed(() => ({
  padding: typeof props.insideMargin === 'number' ? `${props.insideMargin}px` : props.insideMargin,
}))
</script>

<template>
  <view :style="titleStyle" aria-role="heading">
    <MiuixText variant="subtitle" :text="text" :color="textColor" block />
  </view>
</template>
