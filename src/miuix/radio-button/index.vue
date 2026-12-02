<script setup lang="ts">
import { computed } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  modelValue?: string | number | null
  value: string | number
  label?: string
  enabled?: boolean
  contentDescription?: string
  colors?: Partial<typeof defaultColors>
}>(), {
  modelValue: null,
  enabled: true,
})

const emit = defineEmits<{
  'update:modelValue': [value: string | number]
  'change': [value: string | number]
}>()

defineComponentJson({
  component: true,
})

const defaultColors = {
  selectedColor: '#3482ff',
  disabledSelectedColor: '#c2d9ff',
}

const selected = computed(() => props.modelValue === props.value)
const markColor = computed(() => {
  const key = props.enabled ? 'selectedColor' : 'disabledSelectedColor'
  return { color: props.colors?.[key] ?? defaultColors[key] }
})
const labelColor = computed(() => {
  if (!props.enabled) {
    return '#b2b2b2'
  }
  return selected.value ? markColor.value.color : '#000'
})

function onTap() {
  if (props.enabled && !selected.value) {
    emit('update:modelValue', props.value)
    emit('change', props.value)
  }
}
</script>

<template>
  <view
    class="miuix-radio-button"
    :class="{ 'miuix-radio-button--labelled': label }"
    :hover-class="enabled ? 'miuix-radio-button--pressed' : 'none'"
    :hover-start-time="0"
    :hover-stay-time="75"
    hover-stop-propagation
    aria-role="radio"
    :aria-checked="selected"
    :aria-disabled="!enabled"
    :aria-label="contentDescription || label"
    @tap.stop="onTap"
  >
    <view class="miuix-radio-button__indicator" :style="markColor" :aria-hidden="true">
      <view
        class="miuix-selection-mark miuix-radio-button__mark"
        :class="{ 'miuix-selection-mark--visible': selected }"
      />
    </view>
    <view v-if="label" class="miuix-radio-button__label">
      <MiuixText :text="label" :color="labelColor" :font-weight="500" :line-height="20" :aria-hidden="true" block />
    </view>
  </view>
</template>

<style>
@import '../selection-mark.css';

.miuix-radio-button {
  display: inline-flex;
  flex: none;
  align-items: center;
  justify-content: center;
  width: 44px;
  min-height: 44px;
  vertical-align: middle;
}

.miuix-radio-button--labelled {
  box-sizing: border-box;
  display: flex;
  gap: 13px;
  justify-content: flex-start;
  width: 100%;
  min-height: 56px;
  padding: 12px 16px;
  transition: background-color 150ms ease-out;
}

.miuix-radio-button--labelled.miuix-radio-button--pressed {
  background-color: rgb(0 0 0 / 8%);
}

.miuix-radio-button__indicator {
  position: relative;
  flex: none;
  width: 26px;
  height: 26px;
  transition: transform 150ms ease-out;
}

.miuix-radio-button--pressed .miuix-radio-button__indicator {
  transform: scale(0.85);
}

.miuix-radio-button__label {
  flex: 1;
  min-width: 0;
}

.miuix-radio-button__mark {
  --miuix-mark-stroke: 3.25px;
  --miuix-mark-start-x: 5.1px;
  --miuix-mark-start-y: 13.5px;
  --miuix-mark-short: 7.9px;
  --miuix-mark-corner-x: 10.7px;
  --miuix-mark-corner-y: 18.9px;
  --miuix-mark-long: 15px;
}
</style>
