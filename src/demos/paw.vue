<script setup lang="ts">
import { ref } from 'yuri-ui'
const n = ref(0)
function tap(): void { n.value++ }
</script>

<template>
  <Button @click="tap">拍爪 {{ n }}</Button>
</template>