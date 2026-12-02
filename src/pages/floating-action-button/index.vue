<script setup lang="ts">
import { reactive, ref } from 'wevu'
import MiuixFloatingActionButton from '../../miuix/floating-action-button/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'
import MiuixText from '../../miuix/text/index.vue'

definePageJson({
  navigationBarTitleText: 'FloatingActionButton',
})

const items = [1, 2, 3, 4, 5, 6, 7, 8]
const previews = [
  { placement: 'end', title: '右下角' },
  { placement: 'center', title: '底部居中' },
] as const

type PreviewPlacement = typeof previews[number]['placement']

const selectedItems = reactive<Record<PreviewPlacement, number[]>>({ end: [], center: [] })
const clickCount = ref(0)

function toggleItem(placement: PreviewPlacement, item: number) {
  const selection = selectedItems[placement]
  selectedItems[placement] = selection.includes(item)
    ? selection.filter(selected => selected !== item)
    : [...selection, item]
}

function toggleAll(placement: PreviewPlacement) {
  selectedItems[placement] = selectedItems[placement].length === items.length ? [] : [...items]
}

function increaseCount() {
  clickCount.value += 1
}
</script>

<template>
  <view class="fab-demo">
    <view class="fab-demo__sections">
      <view class="fab-demo__previews">
        <view v-for="preview in previews" :key="preview.placement" class="fab-demo__section">
          <view aria-role="heading">
            <MiuixText :text="preview.title" variant="title4" />
          </view>
          <view class="fab-demo__preview">
            <scroll-view class="fab-demo__list" scroll-y>
              <view
                v-for="item in items"
                :key="item"
                class="fab-demo__row"
                aria-role="checkbox"
                :aria-checked="selectedItems[preview.placement].includes(item)"
                @tap="toggleItem(preview.placement, item)"
              >
                <MiuixText :text="`项目 ${item}`" variant="body1" />
                <MiuixText
                  v-if="selectedItems[preview.placement].includes(item)"
                  text="✓"
                  color="#3482ff"
                  :font-weight="600"
                  aria-hidden
                />
                <MiuixIcon v-else name="chevron-forward" :size="16" tint="#999" />
              </view>
            </scroll-view>
            <view
              class="fab-demo__action"
              :class="{ 'fab-demo__action--center': preview.placement === 'center' }"
            >
              <MiuixFloatingActionButton
                name="select-all"
                :content-description="selectedItems[preview.placement].length === items.length ? '取消全选' : '全选'"
                @click="toggleAll(preview.placement)"
              />
            </view>
          </view>
        </view>
      </view>

      <view class="fab-demo__section">
        <view aria-role="heading">
          <MiuixText text="按钮样式" variant="title4" />
        </view>
        <view class="fab-demo__card">
          <MiuixFloatingActionButton
            :min-height="48"
            :corner-radius="16"
            :shadow-elevation="2"
            container-color="#1559b8"
            content-description="编辑"
            @click="increaseCount"
          >
            <view class="fab-demo__label">
              <MiuixIcon name="edit" :size="20" tint="#fff" />
              <MiuixText text="编辑" color="#fff" :font-size="15" :soft-wrap="false" />
            </view>
          </MiuixFloatingActionButton>
          <MiuixFloatingActionButton name="add" content-description="添加，已禁用" disabled />
          <MiuixText :text="`已点击 ${clickCount} 次`" variant="body2" />
        </view>
      </view>
    </view>
  </view>
</template>

<style>
.fab-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24px 16px;
  color: #1a1a1a;
}

.fab-demo__sections,
.fab-demo__section {
  display: flex;
  flex-direction: column;
}

.fab-demo__sections {
  gap: 24px;
  max-width: 600px;
  margin: 0 auto;
}

.fab-demo__section {
  gap: 8px;
  min-width: 0;
}

.fab-demo__previews {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}

.fab-demo__preview {
  position: relative;
  overflow: hidden;
  background: #fff;
  border-radius: 16px;
}

.fab-demo__list {
  height: 264px;
}

.fab-demo__row {
  box-sizing: border-box;
  display: flex;
  gap: 4px;
  align-items: center;
  justify-content: space-between;
  min-height: 56px;
  padding: 0 12px;
}

.fab-demo__action {
  position: absolute;
  right: 12px;
  bottom: 12px;
  z-index: 1;
  display: flex;
}

.fab-demo__action--center {
  right: auto;
  left: 50%;
  transform: translateX(-50%);
}

.fab-demo__card {
  display: flex;
  flex-wrap: wrap;
  gap: 16px;
  align-items: center;
  padding: 16px;
  background: #fff;
  border-radius: 16px;
}

.fab-demo__label {
  display: flex;
  gap: 8px;
  align-items: center;
}
</style>
