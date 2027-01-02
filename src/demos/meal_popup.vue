<script setup lang="ts">
import { ref } from 'yuri-ui'
const open = ref(false)
function toggle(): void { open.value = !open.value }
</script>
<template>
  <VBox width="148" height="40">
    <Button @click="toggle">查看加餐</Button>
    <Popup v-model="open" placement="top" gap="8">
      <VBox class="bg-white rounded-xl p-3">
        <Label>下午三点 · 一条鱼</Label>
      </VBox>
    </Popup>
  </VBox>
</template>
