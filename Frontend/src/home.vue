<script setup>
import { ref, onMounted } from 'vue'

const message = ref('載入中...')

onMounted(async () => {
  try {
    const res = await fetch('http://127.0.0.1:8000/api/hello/')
    const data = await res.json()
    message.value = data.message  // 假設你的 Django 回傳 {"message": "Hello from Django!"}
  } catch (err) {
    message.value = '呼叫 Django 失敗：' + err
  }
})
</script>

<template>
  <div>
    <h2>前後端連線測試</h2>
    <p>{{ message }}</p>
  </div>
</template>
