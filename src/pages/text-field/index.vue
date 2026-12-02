<script setup lang="ts">
import { ref } from 'wevu'
import MiuixTextField from '../../miuix/text-field/index.vue'

const username = ref('')
const content = ref('')

definePageJson({
  navigationBarTitleText: 'TextField',
  navigationBarBackgroundColor: '#ffedd5',
  navigationBarTextStyle: 'black',
  backgroundColor: '#ffedd5',
})
</script>

<template>
  <view class="text-field-demo">
    <view class="text-field-demo__fields">
      <MiuixTextField v-model="username" label="Username" />
      <MiuixTextField v-model="content" label="Please enter content" use-label-as-placeholder multiline />
      <MiuixTextField label="Disabled Input Field" :enabled="false" />
      <MiuixTextField model-value="This is read-only content" label="Read-Only Input Field" read-only />
    </view>
  </view>
</template>

<style>
.text-field-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 16px;
  background: linear-gradient(to bottom right, #ffedd5, #fee2e2);
}

.text-field-demo__fields {
  display: flex;
  flex-direction: column;
  gap: 16px;
  width: 100%;
  min-width: 0;
  max-width: 600px;
}
</style>
