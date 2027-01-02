<script setup lang="ts">
import { ref } from 'yuri-ui'
const meals = ref(['鲈鱼', '虾仁', '鸡肉', '三文鱼', '鳕鱼', '金枪鱼'])
const near = ref(false)
function remind(): void { near.value = true }
</script>
<template>
  <VBox class="gap-1">
    <LazyColumn height="78" width="162" item-height="26"
                overscan="1" prefetch="1" @reach-end="remind">
      <Label v-for="meal in meals" :key="meal">{{ meal }}</Label>
    </LazyColumn>
    <Label>{{ near ? '该补货啦' : '还有存粮' }}</Label>
  </VBox>
</template>
