<script setup lang="ts">
import { computed, ref, useNativeRouter } from 'wevu'
import MiuixCard from '../../miuix/card/index.vue'
import MiuixIconButton from '../../miuix/icon-button/index.vue'
import MiuixSmallTopAppBar from '../../miuix/small-top-app-bar/index.vue'
import MiuixText from '../../miuix/text/index.vue'

definePageJson({
  navigationBarTitleText: 'SmallTopAppBar',
})

const router = useNativeRouter()
const reversed = ref(false)
const items = Array.from({ length: 16 }, (_, index) => index + 1)
const displayedItems = computed(() => reversed.value ? [...items].reverse() : items)

function goBack() {
  void router.navigateBack({ delta: 1 })
}

function toggleOrder() {
  reversed.value = !reversed.value
}
</script>

<template>
  <view class="app-bar-demo">
    <view class="app-bar-demo__preview">
      <MiuixSmallTopAppBar title="文件" subtitle="本地存储">
        <template #navigationIcon>
          <MiuixIconButton name="back" content-description="返回" @click="goBack" />
        </template>
        <template #actions>
          <MiuixIconButton
            :name="reversed ? 'sort-2' : 'sort-1'"
            :content-description="reversed ? '切换为升序' : '切换为降序'"
            @click="toggleOrder"
          />
        </template>
      </MiuixSmallTopAppBar>
      <scroll-view class="app-bar-demo__list" scroll-y>
        <view class="app-bar-demo__rows">
          <MiuixCard v-for="item in displayedItems" :key="item" :inside-margin="16">
            <MiuixText :text="`文件 ${item}`" variant="body1" />
          </MiuixCard>
        </view>
      </scroll-view>
    </view>
  </view>
</template>

<style>
@import '../top-app-bar/preview.css';
</style>
