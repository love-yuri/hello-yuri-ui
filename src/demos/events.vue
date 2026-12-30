<script setup lang="ts">
import { ref } from 'yuri-ui'
const score = ref(0)
function add(n: number): void { score.value += n }
</script>

<template>
  <VBox class="gap-3 items-center">
    <h3>亲密度 {{ score }}</h3>
    <HBox class="gap-2">
      <Button @click="add(1)">摸摸 +1</Button>
      <Button @click="add(3)">喂鱼 +3</Button>
    </HBox>
  </VBox>
</template>