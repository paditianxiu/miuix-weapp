<script setup lang="ts">
import { computed, useSlots } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  text?: string | number | null
  containerColor?: string
  contentColor?: string
  contentDescription?: string
}>(), {
  containerColor: '#e94634',
  contentColor: '#fff',
})

defineComponentJson({
  component: true,
})

const slots = useSlots()
const hasLabel = computed(() => props.text != null && props.text !== '')
const hasContent = computed(() => hasLabel.value || Boolean(slots.default))
const description = computed(() => props.contentDescription?.trim())
const badgeStyle = computed(() => ({
  backgroundColor: props.containerColor,
  color: props.contentColor,
}))
</script>

<template>
  <view
    class="miuix-badge"
    :class="{ 'miuix-badge--with-content': hasContent }"
    :style="badgeStyle"
    :aria-role="description ? 'img' : null"
    :aria-label="description"
    :aria-hidden="!hasContent && !description"
  >
    <MiuixText v-if="hasLabel" :text="text" variant="footnote2" :line-height="16" :soft-wrap="false" />
    <slot v-else />
  </view>
</template>

<style>
.miuix-badge {
  box-sizing: border-box;
  display: inline-flex;
  flex: none;
  align-items: center;
  justify-content: center;
  min-width: 6px;
  min-height: 6px;
  font-size: 11px;
  line-height: 16px;
  vertical-align: middle;
  white-space: nowrap;
  border-radius: 999px;
}

.miuix-badge--with-content {
  min-width: 16px;
  min-height: 16px;
  padding: 0 4px;
}
</style>
