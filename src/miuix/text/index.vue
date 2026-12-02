<script setup lang="ts">
import type { TextPreset } from './presets'
import { computed } from 'wevu'
import { presets } from './presets'

defineOptions({
  externalClasses: ['custom-class'],
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  text?: string | number | null
  variant?: keyof typeof presets | 'inherit'
  color?: string
  fontSize?: number | string | null
  fontWeight?: number | 'normal' | 'bold' | 'lighter' | 'bolder' | null
  fontStyle?: 'normal' | 'italic' | 'oblique'
  fontFamily?: string
  lineHeight?: number | string | null
  letterSpacing?: number | string | null
  textAlign?: 'left' | 'center' | 'right' | 'justify' | 'start' | 'end'
  textDecoration?: string
  overflow?: 'clip' | 'ellipsis' | 'visible'
  softWrap?: boolean
  maxLines?: number
  minLines?: number
  block?: boolean
  selectable?: boolean
  ariaHidden?: boolean
}>(), {
  text: null,
  fontSize: null,
  fontWeight: null,
  lineHeight: null,
  letterSpacing: null,
  variant: 'main',
  overflow: 'clip',
  softWrap: true,
})

defineComponentJson({
  component: true,
})

function toLength(value?: number | string | null) {
  return typeof value === 'number' ? `${value}px` : (value ?? undefined)
}

function toLineCount(value?: number) {
  return value !== undefined && value > 0 && value < Infinity ? Math.max(1, Math.floor(value)) : undefined
}

const hasText = computed(() => props.text !== undefined && props.text !== null)
const lineLimit = computed(() => props.overflow === 'visible' ? undefined : toLineCount(props.maxLines))
const reservedLines = computed(() => {
  const lines = toLineCount(props.minLines)
  return lines !== undefined && lineLimit.value !== undefined ? Math.min(lines, lineLimit.value) : lines
})
const useLineClamp = computed(() => props.overflow === 'ellipsis' && props.softWrap && lineLimit.value !== undefined)
const useLineEllipsis = computed(() => props.overflow === 'ellipsis' && !props.softWrap)
const textClasses = computed(() => ({
  'miuix-text--block': props.block || props.textAlign || lineLimit.value !== undefined || reservedLines.value !== undefined || !props.softWrap,
  'miuix-text--nowrap': !props.softWrap,
  'miuix-text--clip': props.overflow !== 'visible' && (lineLimit.value !== undefined || !props.softWrap),
  'miuix-text--line-ellipsis': useLineEllipsis.value,
  'miuix-text--clamp': useLineClamp.value,
}))

const textStyle = computed(() => {
  const preset: TextPreset | undefined = props.variant === 'inherit' ? undefined : (presets[props.variant] ?? presets.main)
  const lineHeight = toLength(props.lineHeight) ?? preset?.lineHeight ?? (preset ? '1.35em' : undefined)
  const lineBox = lineHeight ?? '1.35em'
  const maxLines = lineLimit.value
  const minLines = reservedLines.value

  return {
    'color': props.color,
    'fontSize': toLength(props.fontSize ?? preset?.fontSize),
    'fontWeight': props.fontWeight ?? preset?.fontWeight,
    'fontStyle': props.fontStyle,
    'fontFamily': props.fontFamily,
    'lineHeight': lineHeight,
    'letterSpacing': toLength(props.letterSpacing),
    'textAlign': props.textAlign,
    'textDecoration': props.textDecoration,
    'maxHeight': maxLines === undefined ? undefined : `calc(${lineBox} * ${maxLines})`,
    'minHeight': minLines === undefined ? undefined : `calc(${lineBox} * ${minLines})`,
    '--miuix-text-line-clamp': useLineClamp.value ? maxLines : undefined,
  }
})
</script>

<template>
  <text
    v-if="hasText"
    class="miuix-text custom-class"
    :class="textClasses"
    :style="textStyle"
    :aria-hidden="ariaHidden"
    :user-select="selectable"
  >
    {{ text }}
  </text>
  <view
    v-else
    class="miuix-text miuix-text--slot custom-class"
    :class="textClasses"
    :style="textStyle"
    :aria-hidden="ariaHidden"
  >
    <slot />
  </view>
</template>

<style>
.miuix-text {
  min-width: 0;
  overflow-wrap: break-word;
  white-space: pre-wrap;
}

.miuix-text--slot {
  display: inline;
}

.miuix-text--block {
  display: block;
}

.miuix-text--nowrap {
  white-space: pre;
}

.miuix-text--clip {
  overflow: hidden;
}

.miuix-text--line-ellipsis {
  text-overflow: ellipsis;
}

.miuix-text--clamp {
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: var(--miuix-text-line-clamp);
}
</style>
