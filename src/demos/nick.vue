<script setup lang="ts">
import { toRefs } from 'yuri-ui'
const props = defineProps<{ title: string }>()
const { title: nick } = toRefs(props)
</script>

<template>
  <h3>你好，{{ nick }}</h3>
</template>