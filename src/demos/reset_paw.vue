<script setup lang="ts">
import { ref } from 'yuri-ui'
import Paw from './paw.vue'
const round = ref(1)
function restart(): void { round.value++ }
</script>

<template>
  <VBox class="gap-2 items-center">
    <Paw :key="round" />
    <Button variant="Ghost" @click="restart">下一轮</Button>
  </VBox>
</template>
