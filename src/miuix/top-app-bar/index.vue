<script setup lang="ts">
import { computed } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  externalClasses: ['custom-class'],
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  title: string
  largeTitle?: string
  subtitle?: string
  expandable?: boolean
  scrollTop?: number
  collapseState?: 'auto' | 'expanded' | 'collapsed'
  sticky?: boolean
  color?: string
  titleColor?: string
  largeTitleColor?: string
  subtitleColor?: string
}>(), {
  expandable: true,
  scrollTop: 0,
  collapseState: 'auto',
  color: '#f7f7f7',
  titleColor: '#000',
  subtitleColor: 'rgba(0, 0, 0, 0.6)',
})

defineComponentJson({
  component: true,
})

// 40px title, plus a 20px subtitle and 8px of bottom space if present.
const expansionHeight = computed(() => props.subtitle ? 68 : 44)
const collapsedDistance = computed(() => {
  if (props.collapseState === 'collapsed') {
    return expansionHeight.value
  }
  if (props.collapseState === 'expanded') {
    return 0
  }
  return props.scrollTop > 0 ? Math.min(props.scrollTop, expansionHeight.value) : 0
})

const titleFade = computed(() => Math.min(collapsedDistance.value * 3 / expansionHeight.value, 1))
const showCompactTitle = computed(() => !props.expandable || titleFade.value >= 1)
const barClasses = computed(() => ({
  'miuix-top-app-bar--sticky': props.sticky,
  'miuix-top-app-bar--animated': props.collapseState !== 'auto',
}))
const barStyle = computed(() => ({ backgroundColor: props.color }))
const expansionStyle = computed(() => ({ height: `${expansionHeight.value - collapsedDistance.value}px` }))
const largeTitleStyle = computed(() => ({
  opacity: 1 - titleFade.value,
  transform: `translateY(${-collapsedDistance.value}px)`,
}))
</script>

<template>
  <view class="miuix-top-app-bar custom-class" :class="barClasses" :style="barStyle">
    <view class="miuix-top-app-bar__row">
      <view class="miuix-top-app-bar__navigation">
        <slot name="navigationIcon" />
      </view>
      <view
        class="miuix-top-app-bar__title miuix-top-app-bar__compact-title"
        :class="{ 'miuix-top-app-bar__compact-title--visible': showCompactTitle }"
        aria-role="heading"
        :aria-hidden="!showCompactTitle"
      >
        <MiuixText :text="title" :color="titleColor" variant="title3" :font-weight="500" :line-height="24" :soft-wrap="false" overflow="ellipsis" />
        <MiuixText v-if="subtitle" :text="subtitle" :color="subtitleColor" variant="body2" :line-height="18" :soft-wrap="false" overflow="ellipsis" />
      </view>
      <view class="miuix-top-app-bar__actions">
        <slot name="actions" />
      </view>
    </view>
    <view v-if="expandable" class="miuix-top-app-bar__expansion" :style="expansionStyle">
      <view class="miuix-top-app-bar__large-title" :style="largeTitleStyle" aria-role="heading" :aria-hidden="showCompactTitle">
        <MiuixText :text="largeTitle ?? title" :color="largeTitleColor ?? titleColor" variant="title1" :line-height="40" :soft-wrap="false" overflow="ellipsis" />
        <MiuixText v-if="subtitle" :text="subtitle" :color="subtitleColor" variant="body2" :line-height="20" :soft-wrap="false" overflow="ellipsis" />
      </view>
    </view>
    <slot name="bottomContent" />
  </view>
</template>

<style>
@import './layout.css';

.miuix-top-app-bar__expansion {
  overflow: hidden;
}

.miuix-top-app-bar__large-title {
  padding: 0 26px;
}

.miuix-top-app-bar__compact-title {
  opacity: 0;
  transform: translateY(12px);
  transition:
    opacity 150ms ease-out,
    transform 150ms cubic-bezier(0.2, 0.8, 0.2, 1);
}

.miuix-top-app-bar__compact-title--visible {
  opacity: 1;
  transform: translateY(0);
  transition-duration: 260ms;
}

.miuix-top-app-bar--animated .miuix-top-app-bar__expansion {
  transition: height 260ms cubic-bezier(0.2, 0.8, 0.2, 1);
}

.miuix-top-app-bar--animated .miuix-top-app-bar__large-title {
  transition:
    opacity 150ms ease-out,
    transform 260ms cubic-bezier(0.2, 0.8, 0.2, 1);
}

@media (prefers-reduced-motion: reduce) {
  .miuix-top-app-bar__compact-title,
  .miuix-top-app-bar--animated .miuix-top-app-bar__expansion,
  .miuix-top-app-bar--animated .miuix-top-app-bar__large-title {
    transition: none;
  }
}
</style>
