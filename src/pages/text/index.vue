<script setup lang="ts">
import MiuixCard from '../../miuix/card/index.vue'
import MiuixText from '../../miuix/text/index.vue'

const excerpt = '在卡片里展示长文本时，可以限制显示行数。超过可用空间的内容会在最后一行用省略号收尾。同一段文字在不同宽度的容器里重新排版时，阅读顺序保持一致。'

const samples = [
  { variant: 'title1', label: '大标题' },
  { variant: 'title2', label: '标题' },
  { variant: 'subtitle', label: '副标题' },
  { variant: 'main', label: '正文' },
  { variant: 'body2', label: '摘要' },
  { variant: 'footnote1', label: '脚注' },
] as const

definePageJson({
  navigationBarTitleText: 'Text',
  navigationBarBackgroundColor: '#f7f7f7',
  navigationBarTextStyle: 'black',
  backgroundColor: '#f7f7f7',
})
</script>

<template>
  <view class="text-demo">
    <view class="text-demo__title" aria-role="heading">Text</view>
    <view class="text-demo__examples">
      <MiuixCard :inside-margin="16">
        <view class="text-demo__scale">
          <view v-for="sample in samples" :key="sample.variant" class="text-demo__sample">
            <MiuixText :variant="sample.variant" :text="sample.label" />
            <MiuixText variant="footnote1" color="#595959" :text="sample.variant" />
          </view>
        </view>
      </MiuixCard>
      <MiuixCard :inside-margin="16" background-color="#eaf2ff" content-color="#1a428a">
        <view class="text-demo__group">
          <MiuixText variant="title4" :font-weight="600">颜色与字形</MiuixText>
          <MiuixText color="#1d58a8" font-style="italic" text-decoration="underline">MIUIX 主题色</MiuixText>
        </view>
      </MiuixCard>
      <MiuixCard :inside-margin="16">
        <view class="text-demo__group">
          <MiuixText variant="title4" :font-weight="600">换行与省略</MiuixText>
          <view class="text-demo__case">
            <MiuixText variant="footnote1" color="#595959">单行</MiuixText>
            <MiuixText :text="excerpt" :soft-wrap="false" :max-lines="1" overflow="ellipsis" />
          </view>
          <view class="text-demo__case">
            <MiuixText variant="footnote1" color="#595959">最多两行</MiuixText>
            <MiuixText :text="excerpt" :max-lines="2" overflow="ellipsis" />
          </view>
          <MiuixText variant="body2" selectable text="长按这段文字可选中复制。" />
        </view>
      </MiuixCard>
    </view>
  </view>
</template>

<style>
.text-demo {
  box-sizing: border-box;
  min-height: 100vh;
  padding: 24rpx 32rpx 56rpx;
  color: #1a1a1a;
  background: #f7f7f7;
}

.text-demo__title {
  margin-bottom: 24rpx;
  font-size: 64rpx;
  font-weight: 700;
  line-height: 1.16;
}

.text-demo__examples,
.text-demo__group,
.text-demo__case {
  display: flex;
  flex-direction: column;
}

.text-demo__examples {
  gap: 24rpx;
  max-width: 600px;
}

.text-demo__sample {
  display: flex;
  gap: 16rpx;
  align-items: baseline;
  justify-content: space-between;
  padding: 12rpx 0;
}

.text-demo__sample + .text-demo__sample {
  border-top: 1rpx solid #eee;
}

.text-demo__group {
  gap: 20rpx;
}

.text-demo__case {
  gap: 6rpx;
  min-width: 0;
}
</style>
