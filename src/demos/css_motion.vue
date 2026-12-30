<template>
  <span class="dream text-2xl">Z z z ...</span>
</template>

<style scoped>
.dream {
  color: #6244db;
  animation: float 2s ease-in-out infinite;
}
@keyframes float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(-12px); }
}
</style>