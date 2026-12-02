<script setup lang="ts">
defineOptions({
  options: { virtualHost: true },
})

defineComponentJson({
  component: true,
})
</script>

<template>
  <view class="miuix-badged-box">
    <slot />
    <view class="miuix-badged-box__badge">
      <slot name="badge" />
    </view>
  </view>
</template>

<style>
.miuix-badged-box {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  vertical-align: middle;
}

.miuix-badged-box__badge {
  position: absolute;
  bottom: 100%;
  left: 100%;
  display: inline-flex;
  width: max-content;
  white-space: nowrap;
  pointer-events: none;

  /* Pull a 6px dot 6px inwards. The offset caps at 12px by 14px for a label. */
  transform: translate(-6px, 6px);
  transform: translate(max(-12px, -100%), min(14px, 100%));
}
</style>
