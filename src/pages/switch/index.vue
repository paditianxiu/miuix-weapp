<script setup lang="ts">
import { ref } from 'wevu'
import MiuixSwitch from '../../miuix/switch/index.vue'

const first = ref(false)
const second = ref(true)

definePageJson({
  navigationBarTitleText: 'Switch',
  navigationBarBackgroundColor: '#ffedd5',
  navigationBarTextStyle: 'black',
  backgroundColor: '#ffedd5',
})
</script>

<template>
  <view class="switch-demo">
    <view class="switch-demo__row">
      <MiuixSwitch v-model="first" content-description="开关一" />
      <MiuixSwitch v-model="second" content-description="开关二" />
      <MiuixSwitch :enabled="false" content-description="关闭的禁用开关" />
      <MiuixSwitch :model-value="true" :enabled="false" content-description="开启的禁用开关" />
    </view>
  </view>
</template>

<style>
.switch-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 16px;
  background: linear-gradient(to bottom right, #ffedd5, #fee2e2);
}

.switch-demo__row {
  display: flex;
  flex-wrap: wrap;
  gap: 16px 32px;
  align-items: center;
  justify-content: center;
  width: 100%;
  max-width: 600px;
}
</style>
