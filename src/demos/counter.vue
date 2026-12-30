<script setup lang="ts">
import { ref } from 'yuri-ui'

const fish = ref(0)
function feed(): void { fish.value++ }
</script>

<template>
  <VBox class="items-center gap-4">
    <h2>吃了 {{ fish }} 条小鱼</h2>
    <Button class="bg-indigo-600 text-white"
            @click="feed">投喂 +1</Button>
  </VBox>
</template>