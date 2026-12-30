<script setup lang="ts">
import { ref } from 'yuri-ui'
const quiet = ref(false)
function flip(): void { quiet.value = !quiet.value }
</script>
<template>
  <VBox class="items-center gap-2">
    <h3 :class="{ hidden: quiet }">喵喵喵</h3>
    <Button @click="flip">
      {{ quiet ? '取消静音' : '静音' }}
    </Button>
  </VBox>
</template>