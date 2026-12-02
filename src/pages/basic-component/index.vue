<script setup lang="ts">
import { ref } from 'wevu'
import MiuixBasicComponent from '../../miuix/basic-component/index.vue'
import MiuixCard from '../../miuix/card/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'

const connected = ref(true)

function toggleConnection() {
  connected.value = !connected.value
}

definePageJson({
  navigationBarTitleText: 'BasicComponent',
  navigationBarBackgroundColor: '#ffedd5',
  navigationBarTextStyle: 'black',
  backgroundColor: '#ffedd5',
})
</script>

<template>
  <view class="basic-component-demo">
    <view class="basic-component-demo__card">
      <MiuixCard>
        <MiuixBasicComponent title="BasicComponent" summary="Without onClick" />
        <MiuixBasicComponent
          title="Wi-Fi"
          :summary="connected ? 'Connected to MIUI-WiFi' : 'Not connected'"
          clickable
          @click="toggleConnection"
        />
        <MiuixBasicComponent title="Nickname" summary="A brief introduction" clickable>
          <template #startAction>
            <view class="basic-component-demo__avatar">
              <MiuixIcon name="contacts" />
            </view>
          </template>
        </MiuixBasicComponent>
        <MiuixBasicComponent title="Mobile Network" summary="SIM card not inserted" :enabled="false" clickable />
      </MiuixCard>
    </view>
  </view>
</template>

<style>
.basic-component-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 16px;
  background: linear-gradient(to bottom right, #ffedd5, #fee2e2);
}

.basic-component-demo__card {
  width: 100%;
  min-width: 0;
  max-width: 600px;
}

.basic-component-demo__avatar {
  display: flex;
  align-items: center;
  padding-inline-end: 16px;
}
</style>
