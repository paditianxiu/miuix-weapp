<script setup lang="ts">
import { computed, ref, useSlots, watch } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  modelValue?: string
  label?: string
  placeholder?: string
  useLabelAsPlaceholder?: boolean
  enabled?: boolean
  readOnly?: boolean
  multiline?: boolean
  type?: 'text' | 'number' | 'digit' | 'idcard'
  password?: boolean
  maxlength?: number
  confirmType?: 'send' | 'search' | 'next' | 'go' | 'done'
  cornerRadius?: number
  backgroundColor?: string
  borderColor?: string
  labelColor?: string
  textColor?: string
}>(), {
  modelValue: '',
  label: '',
  placeholder: '',
  enabled: true,
  type: 'text',
  maxlength: -1,
  confirmType: 'done',
  cornerRadius: 16,
  backgroundColor: '#f0f0f0',
  borderColor: '#3482ff',
  labelColor: '#a9a9a9',
  textColor: '#000',
})

const emit = defineEmits<{
  'update:modelValue': [value: string]
  'focus': [value: string]
  'blur': [value: string]
  'confirm': [value: string]
}>()

const slots = useSlots()
const hasLeadingIcon = computed(() => Boolean(slots.leadingIcon))
const hasTrailingIcon = computed(() => Boolean(slots.trailingIcon))
const focused = ref(false)
const focusRequested = ref(false)
const editable = computed(() => props.enabled && !props.readOnly)
const isMultiline = computed(() => props.multiline && !props.password)
const showLabel = computed(() => Boolean(props.label) && !props.useLabelAsPlaceholder)
const floating = computed(() => showLabel.value && props.modelValue !== '')
const nativePlaceholder = computed(() => showLabel.value ? '' : (props.placeholder || props.label))
const placeholderStyle = computed(() => `color: ${props.labelColor}; font-weight: 500;`)
const displayColor = computed(() => props.enabled ? props.textColor : props.labelColor)
const readOnlyText = computed(() => {
  if (props.modelValue && props.password) {
    return props.modelValue.replace(/./gsu, '•')
  }
  return props.modelValue || nativePlaceholder.value
})
const fieldStyle = computed(() => ({
  'backgroundColor': props.backgroundColor,
  'borderRadius': `${props.cornerRadius}px`,
  'color': displayColor.value,
  '--miuix-text-field-border': props.borderColor,
}))

watch([editable, isMultiline], () => {
  focused.value = false
  focusRequested.value = false
})

type EditorEvent = WechatMiniprogram.CustomEvent<{ value: string }>

function requestFocus() {
  if (editable.value && !focused.value) {
    focusRequested.value = true
  }
}

function onInput(event: EditorEvent) {
  if (editable.value) {
    emit('update:modelValue', event.detail.value)
  }
}

function onFocus(event: EditorEvent) {
  if (editable.value) {
    focused.value = true
    emit('focus', event.detail.value)
  }
}

function onBlur(event: EditorEvent) {
  focused.value = false
  focusRequested.value = false
  emit('blur', event.detail.value)
}

function onConfirm(event: EditorEvent) {
  if (editable.value) {
    emit('confirm', event.detail.value)
  }
}

defineComponentJson({
  component: true,
})
</script>

<template>
  <view
    class="miuix-text-field"
    :class="{
      'miuix-text-field--floating': floating,
      'miuix-text-field--focused': focused && editable,
    }"
    :style="fieldStyle"
    @tap="requestFocus"
  >
    <view v-if="hasLeadingIcon" class="miuix-text-field__icon">
      <slot name="leadingIcon" />
    </view>
    <view class="miuix-text-field__body">
      <view v-if="showLabel" class="miuix-text-field__label">
        <MiuixText
          :text="label"
          :color="labelColor"
          :font-weight="500"
          :line-height="22"
          :aria-hidden="!readOnly"
          :max-lines="1"
          overflow="ellipsis"
          :soft-wrap="false"
        />
      </view>
      <view class="miuix-text-field__editor">
        <MiuixText
          v-if="readOnly"
          :text="readOnlyText"
          :color="modelValue ? displayColor : labelColor"
          :line-height="22"
          :soft-wrap="isMultiline"
          :max-lines="isMultiline ? undefined : 1"
          overflow="ellipsis"
          :selectable="enabled && !password && !!modelValue"
          block
        />
        <textarea
          v-else-if="isMultiline"
          class="miuix-text-field__control miuix-text-field__control--multiline"
          :value="modelValue"
          :disabled="!enabled"
          :focus="editable && focusRequested"
          :maxlength="maxlength"
          :placeholder="nativePlaceholder"
          :placeholder-style="placeholderStyle"
          :aria-label="label || placeholder"
          :confirm-type="confirmType"
          :show-confirm-bar="false"
          disable-default-padding
          auto-height
          @input="onInput"
          @focus="onFocus"
          @blur="onBlur"
          @confirm="onConfirm"
        />
        <input
          v-else
          class="miuix-text-field__control"
          :value="modelValue"
          :type="type"
          :password="password"
          :disabled="!enabled"
          :focus="editable && focusRequested"
          :maxlength="maxlength"
          :placeholder="nativePlaceholder"
          :placeholder-style="placeholderStyle"
          :aria-label="label || placeholder"
          :cursor-color="borderColor"
          :confirm-type="confirmType"
          @input="onInput"
          @focus="onFocus"
          @blur="onBlur"
          @confirm="onConfirm"
        >
      </view>
    </view>
    <view v-if="hasTrailingIcon" class="miuix-text-field__icon">
      <slot name="trailingIcon" />
    </view>
  </view>
</template>

<style>
.miuix-text-field {
  box-sizing: border-box;
  display: flex;
  gap: 8px;
  align-items: center;
  width: 100%;
  min-width: 0;
  padding: 16px;
  box-shadow: inset 0 0 0 2px transparent;
  transition: box-shadow 180ms ease-out;
}

.miuix-text-field--focused {
  box-shadow: inset 0 0 0 2px var(--miuix-text-field-border);
}

.miuix-text-field__body {
  position: relative;
  flex: 1;
  min-width: 0;
}

.miuix-text-field__icon {
  display: flex;
  flex: none;
  align-items: center;
}

.miuix-text-field__label {
  position: absolute;
  inset-inline: 0;
  top: 0;
  pointer-events: none;
  transform-origin: left top;
  transition: transform 180ms ease-out;
}

.miuix-text-field--floating .miuix-text-field__label {
  transform: translateY(-8px) scale(0.5882);
}

.miuix-text-field__editor {
  min-height: 22px;
}

.miuix-text-field--floating .miuix-text-field__editor {
  margin-top: 8px;
  margin-bottom: -8px;
}

.miuix-text-field__control {
  box-sizing: border-box;
  display: block;
  width: 100%;
  min-width: 0;
  height: 22px;
  min-height: 22px;
  padding: 0;
  margin: 0;
  font-size: 17px;
  line-height: 22px;
  color: inherit;
  background: transparent;
  border: 0;
}

.miuix-text-field__control--multiline {
  height: auto;
  overflow-wrap: break-word;
}
</style>
