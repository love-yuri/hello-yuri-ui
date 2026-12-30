<script setup lang="ts">
import { ref } from 'yuri-ui'
import { clipboard_set_text } from '@yuri/platform'
const status = ref('复制问候')
function copy(): void {
  const ok = clipboard_set_text('你好，橘子')
  status.value = ok ? '已复制' : '复制失败'
}
</script>

<template>
  <Button @click="copy">{{ status }}</Button>
</template>