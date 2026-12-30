<script setup lang="ts">
import { ref } from 'yuri-ui'
import { copy_text } from '@app/demo.support'
const ok = ref(false)
function call(): void {
  ok.value = copy_text('Yuri UI')
}
</script>

<template>
  <Button @click="call">
    {{ ok ? '命令成功' : '复制应用名' }}
  </Button>
</template>