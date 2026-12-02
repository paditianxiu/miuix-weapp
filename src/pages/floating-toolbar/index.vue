<script setup lang="ts">
import { reactive } from 'wevu'
import MiuixFloatingToolbar from '../../miuix/floating-toolbar/index.vue'
import MiuixIconButton from '../../miuix/icon-button/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'
import MiuixText from '../../miuix/text/index.vue'

definePageJson({
  navigationBarTitleText: 'FloatingToolbar',
})

const previews = [
  { position: 'center', title: '底部居中' },
  { position: 'end', title: '右下角' },
] as const

type Position = typeof previews[number]['position']

function createList() {
  return {
    items: Array.from({ length: 8 }, (_, index) => ({ id: index + 1, edited: false })),
    selectedId: 1,
  }
}

const lists = reactive({ center: createList(), end: createList() })

function selectItem(position: Position, id: number) {
  lists[position].selectedId = id
}

function editItem(position: Position) {
  const list = lists[position]
  const item = list.items.find(item => item.id === list.selectedId)
  if (item) {
    item.edited = !item.edited
  }
}

function deleteItem(position: Position) {
  const list = lists[position]
  const index = list.items.findIndex(item => item.id === list.selectedId)
  if (index >= 0) {
    list.items.splice(index, 1)
    list.selectedId = (list.items[index] ?? list.items[index - 1])?.id ?? 0
  }
}
</script>

<template>
  <view class="toolbar-demo">
    <view class="toolbar-demo__previews">
      <view v-for="preview in previews" :key="preview.position" class="toolbar-demo__section">
        <view aria-role="heading">
          <MiuixText :text="preview.title" variant="title4" />
        </view>
        <view class="toolbar-demo__preview">
          <scroll-view class="toolbar-demo__list" scroll-y>
            <view class="toolbar-demo__rows">
              <view
                v-for="item in lists[preview.position].items"
                :key="item.id"
                class="toolbar-demo__row"
                aria-role="button"
                :aria-pressed="item.id === lists[preview.position].selectedId"
                @tap="selectItem(preview.position, item.id)"
              >
                <MiuixText
                  :text="item.edited ? `已编辑 ${item.id}` : `项目 ${item.id}`"
                  :color="item.id === lists[preview.position].selectedId ? '#2563c4' : undefined"
                  variant="body1"
                />
                <MiuixIcon name="chevron-forward" :size="16" tint="#999" />
              </view>
              <MiuixText v-if="!lists[preview.position].items.length" text="暂无项目" variant="body2" color="#595959" block />
            </view>
          </scroll-view>
          <view
            class="toolbar-demo__actions"
            :class="{ 'toolbar-demo__actions--center': preview.position === 'center' }"
          >
            <MiuixFloatingToolbar :content-description="preview.title">
              <MiuixIconButton
                name="edit"
                content-description="编辑选中的项目"
                :disabled="!lists[preview.position].items.length"
                @click="editItem(preview.position)"
              />
              <MiuixIconButton
                name="delete"
                content-description="删除选中的项目"
                :disabled="!lists[preview.position].items.length"
                @click="deleteItem(preview.position)"
              />
            </MiuixFloatingToolbar>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<style>
.toolbar-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 24px 16px;
}

.toolbar-demo__previews {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  width: 100%;
  max-width: 600px;
}

.toolbar-demo__section {
  display: flex;
  flex-direction: column;
  gap: 8px;
  min-width: 0;
}

.toolbar-demo__preview {
  position: relative;
  overflow: hidden;
  background: #fff;
  border-radius: 16px;
}

.toolbar-demo__list {
  height: 268px;
}

.toolbar-demo__rows {
  padding: 0 12px 72px;
}

.toolbar-demo__row {
  display: flex;
  gap: 4px;
  align-items: center;
  justify-content: space-between;
  min-height: 56px;
}

.toolbar-demo__actions {
  position: absolute;
  right: 0;
  bottom: 4px;
  z-index: 1;
  display: flex;
  pointer-events: none;
}

.toolbar-demo__actions--center {
  right: auto;
  left: 50%;
  transform: translateX(-50%);
}
</style>
