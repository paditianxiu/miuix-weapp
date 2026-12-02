<script setup lang="ts">
import { computed } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  externalClasses: ['custom-class'],
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  title: string
  subtitle?: string
  sticky?: boolean
  color?: string
  titleColor?: string
  subtitleColor?: string
}>(), {
  color: '#f7f7f7',
  titleColor: '#000',
  subtitleColor: 'rgba(0, 0, 0, 0.6)',
})

defineComponentJson({
  component: true,
})

const barStyle = computed(() => ({ backgroundColor: props.color }))
</script>

<template>
  <view class="miuix-top-app-bar custom-class" :class="{ 'miuix-top-app-bar--sticky': sticky }" :style="barStyle">
    <view class="miuix-top-app-bar__row">
      <view class="miuix-top-app-bar__navigation">
        <slot name="navigationIcon" />
      </view>
      <view class="miuix-top-app-bar__title" aria-role="heading">
        <MiuixText :text="title" :color="titleColor" variant="title3" :font-weight="500" :line-height="24" :soft-wrap="false" overflow="ellipsis" />
        <MiuixText v-if="subtitle" :text="subtitle" :color="subtitleColor" variant="body2" :line-height="18" :soft-wrap="false" overflow="ellipsis" />
      </view>
      <view class="miuix-top-app-bar__actions">
        <slot name="actions" />
      </view>
    </view>
    <slot name="bottomContent" />
  </view>
</template>

<style>
@import '../top-app-bar/layout.css';
</style>
