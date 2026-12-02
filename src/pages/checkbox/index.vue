<script setup lang="ts">
import { ref } from 'wevu'
import MiuixCheckbox from '../../miuix/checkbox/index.vue'

const unchecked = ref(false)
const checked = ref(true)
const mixed = ref<boolean | 'indeterminate'>('indeterminate')

definePageJson({
  navigationBarTitleText: 'Checkbox',
  navigationBarBackgroundColor: '#ffedd5',
  navigationBarTextStyle: 'black',
  backgroundColor: '#ffedd5',
})
</script>

<template>
  <view class="checkbox-demo">
    <view class="checkbox-demo__controls">
      <view class="checkbox-demo__group">
        <MiuixCheckbox v-model="unchecked" content-description="复选框一" />
        <MiuixCheckbox v-model="checked" content-description="复选框二" />
        <MiuixCheckbox v-model="mixed" cycle-indeterminate content-description="三态复选框" />
      </view>
      <view class="checkbox-demo__group">
        <MiuixCheckbox :enabled="false" content-description="未选中的禁用复选框" />
        <MiuixCheckbox :model-value="true" :enabled="false" content-description="选中的禁用复选框" />
        <MiuixCheckbox model-value="indeterminate" :enabled="false" content-description="半选的禁用复选框" />
      </view>
    </view>
  </view>
</template>

<style>
.checkbox-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 16px;
  background: linear-gradient(to bottom right, #ffedd5, #fee2e2);
}

.checkbox-demo__controls,
.checkbox-demo__group {
  display: flex;
  gap: 14px;
  align-items: center;
  justify-content: center;
}

.checkbox-demo__controls {
  flex-wrap: wrap;
}
</style>
