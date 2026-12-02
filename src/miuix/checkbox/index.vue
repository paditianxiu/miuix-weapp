<script setup lang="ts">
import { computed } from 'wevu'

type CheckboxValue = boolean | 'indeterminate'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  modelValue?: CheckboxValue
  enabled?: boolean
  cycleIndeterminate?: boolean
  contentDescription?: string
  colors?: Partial<typeof defaultColors>
}>(), {
  modelValue: false,
  enabled: true,
})

const emit = defineEmits<{
  'update:modelValue': [value: CheckboxValue]
  'change': [value: CheckboxValue]
}>()

defineComponentJson({
  component: true,
})

const defaultColors = {
  checkedBackgroundColor: '#3482ff',
  uncheckedBackgroundColor: '#e6e6e6',
  disabledCheckedBackgroundColor: '#c2d9ff',
  disabledUncheckedBackgroundColor: '#f0f0f0',
  checkedForegroundColor: '#fff',
  disabledCheckedForegroundColor: '#f3f8ff',
}

const checked = computed(() => props.modelValue === true)
const indeterminate = computed(() => props.modelValue === 'indeterminate')
const filled = computed(() => checked.value || indeterminate.value)
const checkboxStyle = computed(() => {
  const backgroundKey = props.enabled
    ? (filled.value ? 'checkedBackgroundColor' : 'uncheckedBackgroundColor')
    : (filled.value ? 'disabledCheckedBackgroundColor' : 'disabledUncheckedBackgroundColor')
  const foregroundKey = props.enabled ? 'checkedForegroundColor' : 'disabledCheckedForegroundColor'
  return {
    backgroundColor: props.colors?.[backgroundKey] ?? defaultColors[backgroundKey],
    color: props.colors?.[foregroundKey] ?? defaultColors[foregroundKey],
  }
})

function onTap() {
  if (!props.enabled) {
    return
  }

  let next: CheckboxValue = !checked.value
  if (props.cycleIndeterminate && props.modelValue === false) {
    next = 'indeterminate'
  }
  emit('update:modelValue', next)
  emit('change', next)
}
</script>

<template>
  <view
    class="miuix-checkbox"
    :hover-class="enabled ? 'miuix-checkbox--pressed' : 'none'"
    :hover-start-time="0"
    :hover-stay-time="75"
    hover-stop-propagation
    aria-role="checkbox"
    :aria-checked="indeterminate ? 'mixed' : checked"
    :aria-disabled="!enabled"
    :aria-label="contentDescription"
    @tap.stop="onTap"
  >
    <view class="miuix-checkbox__indicator" :style="checkboxStyle" :aria-hidden="true">
      <view
        class="miuix-selection-mark miuix-checkbox__mark"
        :class="{ 'miuix-selection-mark--visible': checked }"
      />
      <view class="miuix-checkbox__dash" :class="{ 'miuix-checkbox__dash--visible': indeterminate }" />
    </view>
  </view>
</template>

<style>
@import '../selection-mark.css';

.miuix-checkbox {
  display: inline-flex;
  flex: none;
  align-items: center;
  justify-content: center;
  width: 44px;
  height: 44px;
  vertical-align: middle;
}

.miuix-checkbox__indicator {
  position: relative;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  transition:
    background-color 260ms ease-out,
    color 260ms ease-out,
    transform 150ms ease-out;
}

.miuix-checkbox--pressed .miuix-checkbox__indicator {
  transform: scale(0.85);
}

.miuix-checkbox__mark {
  --miuix-mark-stroke: 2.34px;
  --miuix-mark-start-x: 8.6px;
  --miuix-mark-start-y: 13.7px;
  --miuix-mark-short: 4.3px;
  --miuix-mark-corner-x: 11.6px;
  --miuix-mark-corner-y: 16.8px;
  --miuix-mark-long: 9.6px;
}

.miuix-checkbox__dash {
  position: absolute;
  top: 50%;
  left: 50%;
  width: 11.3px;
  height: 2.34px;
  background-color: currentcolor;
  border-radius: 999px;
  opacity: 0;
  transform: translate(-50%, -50%) scaleX(0.25);
  transition:
    opacity 150ms ease-out,
    transform 180ms ease-out;
}

.miuix-checkbox__dash--visible {
  opacity: 1;
  transform: translate(-50%, -50%) scaleX(1);
}
</style>
