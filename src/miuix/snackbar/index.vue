<script setup lang="ts">
import type { snackbarColors, SnackbarDismiss, SnackbarEntry } from './use-snackbar'
import { computed } from 'wevu'
import SnackbarItem from './item.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  snackbars: SnackbarEntry[]
  canSwipeToDismiss?: boolean
  bottomOffset?: number
  colors?: Partial<typeof snackbarColors>
}>(), {
  canSwipeToDismiss: true,
  bottomOffset: 0,
})

const emit = defineEmits<{
  action: [id: number]
  dismiss: [request: SnackbarDismiss]
}>()

defineComponentJson({
  component: true,
})

const hostStyle = computed(() => {
  const offset = props.bottomOffset > 0 && props.bottomOffset < Infinity ? props.bottomOffset : 0
  return { '--miuix-snackbar-bottom': `${12 + offset}px` }
})
</script>

<template>
  <view v-if="snackbars.length" class="miuix-snackbar-host" :style="hostStyle">
    <SnackbarItem
      v-for="item in snackbars"
      :key="item.id"
      :entry="item"
      :can-swipe-to-dismiss="canSwipeToDismiss"
      :colors="colors"
      @action="emit('action', $event)"
      @dismiss="emit('dismiss', $event)"
    />
  </view>
</template>

<style>
.miuix-snackbar-host {
  position: fixed;
  right: 12px;
  bottom: var(--miuix-snackbar-bottom);
  bottom: calc(var(--miuix-snackbar-bottom) + env(safe-area-inset-bottom));
  left: 12px;
  z-index: 1000;
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-width: 600px;
  margin: 0 auto;
  pointer-events: none;
}
</style>
