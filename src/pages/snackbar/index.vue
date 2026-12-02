<script setup lang="ts">
import { ref } from 'wevu'
import MiuixButton from '../../miuix/button/index.vue'
import MiuixSnackbar from '../../miuix/snackbar/index.vue'
import { useSnackbar } from '../../miuix/snackbar/use-snackbar'
import MiuixText from '../../miuix/text/index.vue'

const { snackbars, showSnackbar, performAction, dismissSnackbar } = useSnackbar()
const actionStatus = ref('')

function showDefault() {
  void showSnackbar('设置已保存')
}

async function showUndo() {
  actionStatus.value = '项目已移除'
  const result = await showSnackbar('项目已移除', { actionLabel: '撤销', duration: 'long', withDismissAction: true })
  if (result === 'action') {
    actionStatus.value = '项目已恢复'
    void showSnackbar('已撤销移除')
  }
}

function showIndefinite() {
  void showSnackbar('可点关闭按钮或左右滑动来收起这条消息。', { duration: 'indefinite', withDismissAction: true })
}

definePageJson({
  navigationBarTitleText: 'Snackbar',
})
</script>

<template>
  <view class="snackbar-demo">
    <view class="snackbar-demo__controls">
      <MiuixButton variant="primary" text="显示提示" @click="showDefault" />
      <MiuixButton text="显示撤销操作" @click="showUndo" />
      <MiuixButton text="显示常驻提示" @click="showIndefinite" />
      <MiuixText v-if="actionStatus" :text="actionStatus" variant="body2" color="#595959" />
    </view>
    <MiuixSnackbar :snackbars="snackbars" @action="performAction" @dismiss="dismissSnackbar" />
  </view>
</template>

<style>
.snackbar-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 24px 24px 128px;
}

.snackbar-demo__controls {
  display: flex;
  flex-direction: column;
  gap: 12px;
  align-items: stretch;
  width: 100%;
  max-width: 320px;
  text-align: center;
}
</style>
