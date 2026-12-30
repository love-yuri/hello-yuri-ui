<script setup lang="ts">
import { ref } from 'yuri-ui'
const left = ref(3)
function feed(): void { left.value-- }
</script>

<template>
  <Button :enabled="left > 0"
          @click="feed">
    小鱼剩余 {{ left }} 条
  </Button>
</template>