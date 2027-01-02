<script setup lang="ts">
import { ref } from 'yuri-ui'
const full = ref(false)
function feed(): void { full.value = !full.value }
</script>
<template>
  <Layers width="174" height="54" @click="feed"
          :title="full ? '收起饭碗' : '加一份猫粮'">
    <VBox class="bg-indigo-100 rounded-xl" />
    <Label class="pointer-events-none text-center text-indigo-800">
      {{ full ? '吃饱了' : '空饭碗' }}
    </Label>
  </Layers>
</template>
