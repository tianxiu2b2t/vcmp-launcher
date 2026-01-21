<script setup lang="ts">
import { ref, watch } from 'vue';
import { progressbar } from '../constant';

const visible = ref(false);
const innerProgress = ref(0);

// 监听进度变化
watch(progressbar, (val) => {
  innerProgress.value = val;

  if (val > 0 && val < 100) {
    visible.value = true;
  }

  if (val === 100) {
    innerProgress.value = 100;
    visible.value = true;

    // 第一步：让进度条收缩
    setTimeout(() => {
      innerProgress.value = 0;
    }, 300); // 动画时间略短于 CSS transition

    // 第二步：隐藏容器
    setTimeout(() => {
      visible.value = false;
      progressbar.value = 0;
    }, 800); // 总时间略长于 CSS transition
  }
});

</script>


<template>
  <div class="progressbar" v-show="visible">
    <div class="inner-progressbar" :style="`width: ${innerProgress}%`"></div>
  </div>
</template>


<style>
.progressbar {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 2px;
    background-color: transparent;
    overflow: hidden;
    z-index: 9999999;
}

.inner-progressbar {
    height: 100%;
    background-color: var(--pg-color);
    transition: width 0.5s cubic-bezier(0.165, 0.84, 0.44, 1);
}
.progressbar {
  opacity: 1;
  transition: opacity 0.3s ease;
}

.progressbar[v-cloak],
.progressbar[style*="display: none"] {
  opacity: 0;
}

</style>