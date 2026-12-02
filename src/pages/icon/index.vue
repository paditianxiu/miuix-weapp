<script setup lang="ts">
import type { MiuixIconName } from '../../miuix/icon/symbols'
import { computed, ref } from 'wevu'
import { iconAliasNames, iconGlyphs } from '../../miuix/icon/symbols'
import MiuixText from '../../miuix/text/index.vue'

interface GalleryIcon {
  name: MiuixIconName
  glyph: string
}

interface GallerySection {
  letter: string
  icons: GalleryIcon[]
}

const query = ref('')
const searchGlyph = iconGlyphs.search

function normalizeName(name: string) {
  return name.toLowerCase().replace(/[\s_-]+/g, '')
}

const catalog = (Object.keys(iconGlyphs) as MiuixIconName[])
  .filter(name => !iconAliasNames.includes(name))
  .map(name => ({
    entry: { name, glyph: iconGlyphs[name] },
    searchKey: normalizeName(name),
  }))
const totalCount = catalog.length
const filteredIcons = computed(() => {
  const keyword = normalizeName(query.value)
  return keyword ? catalog.filter(icon => icon.searchKey.includes(keyword)) : catalog
})
const matchingCount = computed(() => filteredIcons.value.length)
const countLabel = computed(() => matchingCount.value === totalCount
  ? `${totalCount} 个图标`
  : `${matchingCount.value} / ${totalCount} 个图标`)
const sections = computed(() => {
  const groups: GallerySection[] = []

  for (const { entry } of filteredIcons.value) {
    const letter = entry.name.charAt(0).toUpperCase()
    const lastGroup = groups[groups.length - 1]
    if (lastGroup?.letter === letter) {
      lastGroup.icons.push(entry)
    }
    else {
      groups.push({ letter, icons: [entry] })
    }
  }

  return groups
})

function onSearch(event: { detail: { value: string } }) {
  query.value = event.detail.value
}

function clearSearch() {
  query.value = ''
}

definePageJson({
  navigationBarTitleText: 'Icon',
  navigationBarBackgroundColor: '#f7f7f7',
  navigationBarTextStyle: 'black',
  backgroundColor: '#f7f7f7',
})
</script>

<template>
  <view class="icon-gallery">
    <view class="icon-gallery__title" aria-role="heading">Icon Gallery</view>
    <view class="icon-gallery__toolbar">
      <view class="icon-gallery__search">
        <MiuixText custom-class="icon-gallery__glyph icon-gallery__search-glyph" :aria-hidden="true" variant="inherit" :text="searchGlyph" />
        <input
          class="icon-gallery__input"
          type="text"
          placeholder="搜索图标名称"
          aria-label="搜索图标名称"
          :value="query"
          @input="onSearch"
        >
        <button v-if="query" class="icon-gallery__clear" @tap="clearSearch">清除</button>
      </view>
      <view class="icon-gallery__count">{{ countLabel }}</view>
    </view>

    <view v-for="section in sections" :key="section.letter" class="icon-gallery__section">
      <view class="icon-gallery__letter" aria-role="heading">{{ section.letter }}</view>
      <view class="icon-gallery__grid">
        <view v-for="icon in section.icons" :key="icon.name" class="icon-gallery__tile">
          <MiuixText custom-class="icon-gallery__glyph" :aria-hidden="true" variant="inherit" :text="icon.glyph" />
          <MiuixText custom-class="icon-gallery__name" selectable variant="inherit" :text="icon.name" />
        </view>
      </view>
    </view>
    <view v-if="matchingCount === 0" class="icon-gallery__empty">没有匹配的图标</view>
  </view>
</template>

<style>
@import '../../miuix/icon/symbols.css';

.icon-gallery {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  color: #1a1a1a;
  background: #f7f7f7;
}

.icon-gallery__title {
  margin-bottom: 24rpx;
  font-size: 64rpx;
  font-weight: 700;
  line-height: 1.16;
}

.icon-gallery__toolbar {
  position: sticky;
  top: 0;
  z-index: 1;
  padding: 12rpx 0;
  background: #f7f7f7;
}

.icon-gallery__search {
  display: flex;
  gap: 16rpx;
  align-items: center;
  min-height: 80rpx;
  padding: 0 24rpx;
  color: #595959;
  background: #fff;
  border-radius: 28rpx;
}

.icon-gallery__input {
  flex: 1;
  min-width: 0;
  font-size: 28rpx;
  color: #1a1a1a;
}

.icon-gallery__clear {
  padding: 0 8rpx;
  margin: 0;
  font-size: 26rpx;
  line-height: 64rpx;
  color: #0d65d9;
  background: transparent;
}

.icon-gallery__clear::after {
  border: 0;
}

.icon-gallery__count {
  margin: 14rpx 4rpx 0;
  font-size: 24rpx;
  color: #595959;
}

.icon-gallery__section + .icon-gallery__section {
  margin-top: 28rpx;
}

.icon-gallery__letter {
  margin: 8rpx 4rpx 12rpx;
  font-size: 28rpx;
  font-weight: 700;
}

.icon-gallery__grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 10rpx;
}

.icon-gallery__tile {
  display: flex;
  flex-direction: column;
  gap: 10rpx;
  align-items: center;
  justify-content: center;
  min-width: 0;
  min-height: 136rpx;
  padding: 12rpx 8rpx;
  text-align: center;
  background: #fff;
  border-radius: 24rpx;
}

.icon-gallery__glyph {
  font-family: 'Miuix Weapp Icons', sans-serif;
  font-size: 26px;
  font-style: normal;
  font-weight: normal;
  line-height: 1;
}

.icon-gallery__search-glyph {
  flex: none;
  font-size: 18px;
}

.icon-gallery__name {
  max-width: 100%;
  font-size: 22rpx;
  line-height: 1.25;
  color: #595959;
  word-break: break-all;
}

.icon-gallery__empty {
  padding: 56rpx 24rpx;
  font-size: 28rpx;
  color: #595959;
  text-align: center;
}
</style>
