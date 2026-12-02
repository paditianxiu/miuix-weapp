<script setup lang="ts">
import type { SliderOptions, SliderRange } from '../slider/model'
import SliderTrack from '../slider/track.vue'

defineOptions({
  options: { virtualHost: true },
})

withDefaults(defineProps<SliderOptions & {
  modelValue?: number
}>(), {
  enabled: true,
  modelValue: 0,
})

const emit = defineEmits<{
  'update:modelValue': [value: number]
  'change': [value: number]
  'change-end': [value: number]
}>()

defineComponentJson({
  component: true,
})

function onChange(value: number | SliderRange) {
  if (typeof value === 'number') {
    emit('update:modelValue', value)
    emit('change', value)
  }
}

function onChangeEnd(value: number | SliderRange) {
  if (typeof value === 'number') {
    emit('change-end', value)
  }
}
</script>

<template>
  <SliderTrack
    :model-value="modelValue"
    :enabled="enabled"
    :value-range="valueRange"
    :reverse-direction="reverseDirection"
    :steps="steps"
    :show-key-points="showKeyPoints"
    :key-points="keyPoints"
    :magnet-threshold="magnetThreshold"
    :thickness="thickness"
    :length="length"
    :colors="colors"
    :content-description="contentDescription"
    vertical
    @change="onChange"
    @change-end="onChangeEnd"
  />
</template>
