<script setup lang="ts">
import MiuixBadge from '../../miuix/badge/index.vue'
import MiuixBadgedBox from '../../miuix/badged-box/index.vue'
import MiuixCard from '../../miuix/card/index.vue'
import MiuixIcon from '../../miuix/icon/index.vue'
import MiuixText from '../../miuix/text/index.vue'

definePageJson({
  navigationBarTitleText: 'Badge',
})
</script>

<template>
  <view class="badge-demo">
    <view class="badge-demo__sections">
      <view class="badge-demo__section">
        <view aria-role="heading">
          <MiuixText text="Badge" variant="title4" />
        </view>
        <MiuixCard :inside-margin="16">
          <view class="badge-demo__row">
            <MiuixBadge content-description="有新消息" />
            <MiuixBadge :text="0" />
            <MiuixBadge text="99+" />
            <MiuixBadge container-color="#3482ff">
              <MiuixText text="新" variant="inherit" />
            </MiuixBadge>
          </view>
        </MiuixCard>
      </view>

      <view class="badge-demo__section">
        <view aria-role="heading">
          <MiuixText text="BadgedBox" variant="title4" />
        </view>
        <MiuixCard :inside-margin="16">
          <view class="badge-demo__row">
            <MiuixBadgedBox>
              <MiuixIcon name="messages" :size="28" content-description="消息" />
              <template #badge>
                <MiuixBadge content-description="有新消息" />
              </template>
            </MiuixBadgedBox>
            <MiuixBadgedBox>
              <MiuixIcon name="email" :size="28" content-description="邮件" />
              <template #badge>
                <MiuixBadge :text="8" content-description="8 封未读邮件" />
              </template>
            </MiuixBadgedBox>
            <MiuixBadgedBox>
              <MiuixIcon name="settings" :size="28" content-description="设置" />
              <template #badge>
                <MiuixBadge text="99+" content-description="超过 99 条设置提醒" />
              </template>
            </MiuixBadgedBox>
            <MiuixBadgedBox>
              <MiuixIcon name="favorites" :size="28" content-description="收藏" />
              <template #badge>
                <MiuixBadge :text="5" content-description="5 条收藏更新" />
              </template>
            </MiuixBadgedBox>
          </view>
        </MiuixCard>
      </view>
    </view>
  </view>
</template>

<style>
.badge-demo {
  box-sizing: border-box;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 24px;
}

.badge-demo__sections {
  display: flex;
  flex-direction: column;
  gap: 24px;
  width: 100%;
  max-width: 600px;
}

.badge-demo__section {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.badge-demo__row {
  display: flex;
  flex-wrap: wrap;
  gap: 16px 24px;
  align-items: center;
  justify-content: space-around;
  min-height: 44px;
}
</style>
