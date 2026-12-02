<script setup lang="ts">
import { ref } from 'wevu'
import MiuixCard from '../../miuix/card/index.vue'
import MiuixRadioButton from '../../miuix/radio-button/index.vue'

const selected = ref<string | number>('a')

function selectOption(value: string | number) {
  selected.value = value
}

definePageJson({
  navigationBarTitleText: 'RadioButton',
  navigationBarBackgroundColor: '#ffedd5',
  navigationBarTextStyle: 'black',
  backgroundColor: '#ffedd5',
})
</script>

<template>
  <view class="radio-button-demo">
    <view class="radio-button-demo__options" aria-role="radiogroup" aria-label="单选选项">
      <MiuixCard>
        <MiuixRadioButton :model-value="selected" value="a" label="Option A" @change="selectOption" />
      </MiuixCard>
      <MiuixCard>
        <MiuixRadioButton :model-value="selected" value="b" label="Option B" @change="selectOption" />
      </MiuixCard>
      <MiuixCard>
        <MiuixRadioButton :model-value="selected" value="c" label="Option C" @change="selectOption" />
      </MiuixCard>
    </view>
  </view>
</template>

<style>
.radio-button-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 16px;
  background: linear-gradient(to bottom right, #ffedd5, #fee2e2);
}

.radio-button-demo__options {
  display: flex;
  flex-direction: column;
  gap: 16px;
  width: 100%;
  min-width: 0;
  max-width: 600px;
}
</style>
