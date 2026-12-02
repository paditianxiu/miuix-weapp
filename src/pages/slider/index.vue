<script setup lang="ts">
import type { SliderRange } from '../../miuix/slider/model'
import { computed, ref } from 'wevu'
import MiuixRangeSlider from '../../miuix/range-slider/index.vue'
import MiuixSlider from '../../miuix/slider/index.vue'
import MiuixText from '../../miuix/text/index.vue'
import MiuixVerticalSlider from '../../miuix/vertical-slider/index.vue'

const horizontalValue = ref(50)
const horizontalStep = ref(50)
const verticalValue = ref(50)
const verticalReversed = ref(50)
const rangeValue = ref<SliderRange>([20, 80])
const rangeStep = ref<SliderRange>([25, 75])
const continuousRangeLabel = computed(() => `连续 · ${Math.round(rangeValue.value[0])}% – ${Math.round(rangeValue.value[1])}%`)
const steppedRangeLabel = computed(() => `步进 · ${rangeStep.value[0]}% – ${rangeStep.value[1]}%`)

definePageJson({
  navigationBarTitleText: 'Slider',
  navigationBarBackgroundColor: '#ffedd5',
  navigationBarTextStyle: 'black',
  backgroundColor: '#ffedd5',
})
</script>

<template>
  <view class="slider-demo">
    <view class="slider-demo__sections">
      <view class="slider-demo__section">
        <view aria-role="heading">
          <MiuixText variant="title4" text="Slider" />
        </view>
        <view>
          <MiuixText :text="`连续 · ${Math.round(horizontalValue)}%`" />
          <MiuixSlider v-model="horizontalValue" :value-range="[0, 100]" content-description="连续滑块" />
        </view>
        <view>
          <MiuixText :text="`步进 · ${horizontalStep}%`" />
          <MiuixSlider v-model="horizontalStep" :value-range="[0, 100]" :steps="3" show-key-points content-description="步进滑块" />
        </view>
        <view>
          <MiuixText text="禁用" />
          <MiuixSlider :model-value="0.7" :enabled="false" content-description="禁用滑块" />
        </view>
      </view>

      <view class="slider-demo__section">
        <view aria-role="heading">
          <MiuixText variant="title4" text="VerticalSlider" />
        </view>
        <view class="slider-demo__vertical-row">
          <view class="slider-demo__vertical-example">
            <MiuixVerticalSlider v-model="verticalValue" :value-range="[0, 100]" content-description="垂直滑块" />
            <MiuixText variant="body2" :text="`默认 · ${Math.round(verticalValue)}%`" />
          </view>
          <view class="slider-demo__vertical-example">
            <MiuixVerticalSlider v-model="verticalReversed" :value-range="[0, 100]" :key-points="[25, 50, 75]" show-key-points reverse-direction content-description="反向滑块" />
            <MiuixText variant="body2" :text="`反向 · ${Math.round(verticalReversed)}%`" />
          </view>
          <view class="slider-demo__vertical-example">
            <MiuixVerticalSlider :model-value="0.7" :enabled="false" content-description="禁用垂直滑块" />
            <MiuixText variant="body2" text="禁用" />
          </view>
        </view>
      </view>

      <view class="slider-demo__section">
        <view aria-role="heading">
          <MiuixText variant="title4" text="RangeSlider" />
        </view>
        <view>
          <MiuixText :text="continuousRangeLabel" />
          <MiuixRangeSlider v-model="rangeValue" :value-range="[0, 100]" content-description="连续区间" />
        </view>
        <view>
          <MiuixText :text="steppedRangeLabel" />
          <MiuixRangeSlider v-model="rangeStep" :value-range="[0, 100]" :steps="3" show-key-points content-description="步进区间" />
        </view>
        <view>
          <MiuixText text="禁用" />
          <MiuixRangeSlider :model-value="[0.2, 0.8]" :enabled="false" content-description="禁用区间" />
        </view>
      </view>
    </view>
  </view>
</template>

<style>
.slider-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24px;
  background: linear-gradient(to bottom right, #ffedd5, #fee2e2);
}

.slider-demo__sections {
  display: flex;
  flex-direction: column;
  gap: 24px;
  max-width: 600px;
  margin: 0 auto;
}

.slider-demo__section {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.slider-demo__section + .slider-demo__section {
  padding-top: 24px;
  border-top: 1px solid rgb(0 0 0 / 8%);
}

.slider-demo__vertical-row {
  display: flex;
  gap: 12px;
  justify-content: center;
}

.slider-demo__vertical-example {
  display: flex;
  flex: 1;
  flex-direction: column;
  gap: 12px;
  align-items: center;
  max-width: 120px;
}
</style>
