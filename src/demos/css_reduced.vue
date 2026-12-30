<template>
  <span class="pulse">呼吸</span>
</template>
<style scoped>
.pulse {
  animation: pulse 2s ease-in-out infinite;
}
.pulse:hover { animation-play-state: paused; }
@keyframes pulse {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.3); }
}
@media (prefers-reduced-motion: reduce) {
  .pulse { animation: none; }
}
</style>