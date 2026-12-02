<script setup lang="ts">
import { computed, ref, useNativeRouter } from 'wevu'
import MiuixButton from '../../miuix/button/index.vue'
import MiuixCard from '../../miuix/card/index.vue'
import MiuixIconButton from '../../miuix/icon-button/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'
import MiuixText from '../../miuix/text/index.vue'
import MiuixTopAppBar from '../../miuix/top-app-bar/index.vue'

definePageJson({
  navigationBarTitleText: 'TopAppBar',
})

const router = useNativeRouter()
const previews = ['scroll', 'manual'] as const
type Preview = typeof previews[number]

const scrollTop = ref(0)
const manualState = ref<'expanded' | 'collapsed'>('collapsed')
const reversed = ref(false)
const items = Array.from({ length: 16 }, (_, index) => index + 1)
const displayedItems = computed(() => reversed.value ? [...items].reverse() : items)

function onScroll(preview: Preview, event: WechatMiniprogram.ScrollViewScroll) {
  if (preview === 'scroll') {
    scrollTop.value = Math.max(0, Math.min(event.detail.scrollTop, 44))
  }
}

function goBack() {
  void router.navigateBack({ delta: 1 })
}

function toggleOrder() {
  reversed.value = !reversed.value
}

function toggleTitle() {
  manualState.value = manualState.value === 'collapsed' ? 'expanded' : 'collapsed'
}
</script>

<template>
  <view class="app-bar-demo">
    <view class="app-bar-demo__comparison">
      <view
        v-for="preview in previews"
        :key="preview"
        class="app-bar-demo__preview app-bar-demo__preview--comparison"
      >
        <MiuixTopAppBar
          title="文件"
          :scroll-top="preview === 'scroll' ? scrollTop : 0"
          :collapse-state="preview === 'scroll' ? 'auto' : manualState"
          color="#f0f0f0"
        >
          <template #navigationIcon>
            <MiuixIconButton :min-width="36" name="back" content-description="返回" @click="goBack" />
          </template>
          <template #actions>
            <MiuixIconButton
              :min-width="36"
              name="more"
              :content-description="reversed ? '切换为升序' : '切换为降序'"
              @click="toggleOrder"
            />
          </template>
        </MiuixTopAppBar>
        <scroll-view class="app-bar-demo__list" scroll-y @scroll="onScroll(preview, $event)">
          <view class="app-bar-demo__rows app-bar-demo__rows--comparison">
            <MiuixCard v-for="item in displayedItems" :key="item" :inside-margin="12">
              <view class="app-bar-demo__row">
                <MiuixText :text="`文件 ${item}`" variant="body1" />
                <MiuixIcon name="chevron-forward" :size="16" tint="#999" />
              </view>
            </MiuixCard>
          </view>
        </scroll-view>
      </view>
    </view>

    <view class="app-bar-demo__controls">
      <MiuixButton
        variant="secondary"
        :text="manualState === 'collapsed' ? '展开大标题' : '收起大标题'"
        @click="toggleTitle"
      />
      <MiuixText text="上滑第一个列表也可收起大标题" variant="body2" color="#595959" />
    </view>
  </view>
</template>

<style>
@import './preview.css';

.app-bar-demo__comparison {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  max-width: 600px;
  margin: 0 auto;
}

.app-bar-demo__preview--comparison {
  --miuix-top-app-bar-side-padding: 8px;
  --miuix-top-app-bar-title-gap: 4px;

  width: 100%;
  min-width: 0;
  height: 320px;
  background: #f0f0f0;
}

.app-bar-demo__rows--comparison {
  padding: 8px 10px 12px;
}

.app-bar-demo__row {
  display: flex;
  gap: 4px;
  align-items: center;
  justify-content: space-between;
  min-height: 32px;
}

.app-bar-demo__controls {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
  justify-content: center;
  margin-top: 16px;
}

@media (max-width: 319px) {
  .app-bar-demo__comparison {
    grid-template-columns: minmax(0, 1fr);
  }
}
</style>
