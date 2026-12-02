<script setup lang="ts">
import { computed, useSlots } from 'wevu'
import MiuixText from '../text/index.vue'

defineOptions({
  options: { virtualHost: true },
})

const props = withDefaults(defineProps<{
  title?: string | null
  summary?: string | null
  titleColor?: string
  summaryColor?: string
  disabledTitleColor?: string
  disabledSummaryColor?: string
  insideMargin?: number | string
  clickable?: boolean
  enabled?: boolean
  holdDownState?: boolean
  onClickLabel?: string
  role?: string
}>(), {
  titleColor: '#000',
  summaryColor: 'rgba(0, 0, 0, 0.6)',
  disabledTitleColor: '#b2b2b2',
  disabledSummaryColor: '#b2b2b2',
  insideMargin: 16,
  enabled: true,
})

const emit = defineEmits<{
  click: []
}>()

const slots = useSlots()
const hasStartAction = computed(() => Boolean(slots.startAction))
const hasEndActions = computed(() => Boolean(slots.endActions))
const hasBottomAction = computed(() => Boolean(slots.bottomAction))
const hasContent = computed(() => Boolean(slots.default))
const canClick = computed(() => props.enabled && props.clickable)
const rowStyle = computed(() => ({
  padding: typeof props.insideMargin === 'number' ? `${props.insideMargin}px` : props.insideMargin,
}))

function onTap() {
  if (canClick.value) {
    emit('click')
  }
}

defineComponentJson({
  component: true,
})
</script>

<template>
  <view
    class="miuix-basic-component"
    :class="{ 'miuix-basic-component--held': enabled && holdDownState }"
    :style="rowStyle"
    :hover-class="canClick ? 'miuix-basic-component--pressed' : 'none'"
    :hover-start-time="0"
    :hover-stay-time="75"
    :aria-role="role ?? (clickable ? 'button' : null)"
    :aria-label="onClickLabel"
    :aria-disabled="clickable ? !enabled : null"
    @tap="onTap"
  >
    <view class="miuix-basic-component__row">
      <view v-if="hasStartAction" class="miuix-basic-component__start">
        <slot name="startAction" />
      </view>
      <view class="miuix-basic-component__body">
        <view class="miuix-basic-component__content">
          <slot v-if="hasContent" />
          <block v-else>
            <MiuixText
              v-if="title != null"
              variant="headline1"
              :text="title"
              :color="enabled ? titleColor : disabledTitleColor"
              :font-weight="500"
              :line-height="20"
              block
            />
            <MiuixText
              v-if="summary != null"
              variant="body2"
              :text="summary"
              :color="enabled ? summaryColor : disabledSummaryColor"
              :line-height="17"
              block
            />
          </block>
        </view>
        <view v-if="hasEndActions" class="miuix-basic-component__end">
          <slot name="endActions" />
        </view>
      </view>
    </view>
    <view v-if="hasBottomAction" class="miuix-basic-component__bottom">
      <slot name="bottomAction" />
    </view>
  </view>
</template>

<style>
.miuix-basic-component {
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  justify-content: center;
  width: 100%;
  min-width: 0;
  min-height: 56px;
  color: #000;
  transition: background-color 170ms ease-out;
}

.miuix-basic-component--held,
.miuix-basic-component--pressed {
  background-color: rgb(0 0 0 / 8%);
  transition-duration: 70ms;
}

.miuix-basic-component__row,
.miuix-basic-component__body {
  display: flex;
  align-items: center;
  min-width: 0;
}

.miuix-basic-component__body,
.miuix-basic-component__content {
  flex: 1;
  min-width: 0;
}

.miuix-basic-component__start {
  display: flex;
  flex: none;
  flex-direction: column;
  align-items: flex-start;
  max-width: 100%;
  margin-inline-end: 8px;
}

.miuix-basic-component__end {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  max-width: calc(60% - 4.8px);
  margin-inline-start: 8px;
}

.miuix-basic-component__bottom {
  margin-top: 8px;
}
</style>
