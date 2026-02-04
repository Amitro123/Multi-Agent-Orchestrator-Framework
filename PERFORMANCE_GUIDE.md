# Performance Guide - Multi-Agent Framework

## ⚡ Performance Optimization

### Understanding Async/Await

**Why Async Matters**:
```python
# Synchronous (blocking) - Total: 6 seconds
def slow():
    fetch_data()      # 2 seconds - blocks everything
    process_data()    # 2 seconds - blocks everything  
    save_data()       # 2 seconds - blocks everything

# Asynchronous (non-blocking) - Total: 2 seconds
async def fast():
    data = await fetch_data()      # 2 seconds - others can run
    result = await process_data()  # 2 seconds - others can run
    await save_data()              # 2 seconds - others can run
```

### Execution Mode Performance

| Mode | Best For | Speed | Safety |
|------|----------|-------|--------|
| Parallel | I/O-bound tasks | ⚡⚡⚡ Fastest | ⚠️ Low (no ordering) |
| Sequential | CPU-bound, dependencies | 🐌 Slowest | ✅ High (ordered) |
| Phased | Complex workflows | ⚡⚡ Fast | ✅ High (controlled) |

### Parallel Execution

**When to Use**:
- API calls
- File I/O
- Database queries
- Network requests
- Independent tasks

**Example**:
```python
# 3 API calls in parallel - 2 seconds total (not 6)
await framework.run_all_parallel()
```

**Performance**:
```
Sequential: Task1(2s) -> Task2(2s) -> Task3(2s) = 6s total
Parallel:   Task1(2s) | Task2(2s) | Task3(2s) = 2s total
Speedup:    3x faster
```

### Sequential Execution

**When to Use**:
- Tasks with dependencies
- Database migrations
- Deployment steps
- CPU-intensive work

**Example**:
```python
# Must run in order
await framework.run_all_sequential()
```

**Performance**:
```
Task1: Create database schema (1s)
Task2: Populate tables (2s) - needs Task1
Task3: Create indexes (1s) - needs Task2
Total: 4s (no speedup possible)
```

### Phased Execution (Optimal)

**When to Use**:
- Complex projects
- Mix of dependent and independent tasks
- Need balance of speed and safety

**Example**:
```python
async def smart_execution():
    # Phase 1: Foundation (sequential)
    await framework._execute_agent(db_agent)
    
    # Phase 2: Parallel work (independent)
    await asyncio.gather(
        framework._execute_agent(api_agent),
        framework._execute_agent(ui_agent),
        framework._execute_agent(test_agent)
    )
    
    # Phase 3: Finalization (sequential)
    await framework._execute_agent(deploy_agent)
```

**Performance**:
```
Phase 1: DB setup (2s)
Phase 2: API(3s) | UI(3s) | Tests(2s) = 3s (parallel)
Phase 3: Deploy (1s)
Total: 6s vs 11s sequential = 1.8x faster
```

---

## 🚀 Optimization Patterns

### Pattern 1: Batch I/O Operations

**Bad** (slow):
```python
async def slow_handler(task, agent):
    for item in items:
        await save_to_db(item)  # 100 DB calls
```

**Good** (fast):
```python
async def fast_handler(task, agent):
    await save_batch_to_db(items)  # 1 DB call
```

### Pattern 2: Concurrent Requests

**Bad** (slow):
```python
async def slow_handler(task, agent):
    results = []
    for url in urls:
        data = await fetch(url)  # Sequential
        results.append(data)
```

**Good** (fast):
```python
async def fast_handler(task, agent):
    # All requests in parallel
    results = await asyncio.gather(*[fetch(url) for url in urls])
```

### Pattern 3: Lazy Loading

**Bad** (memory intensive):
```python
async def slow_handler(task, agent):
    all_data = await load_entire_dataset()  # 10GB in memory
    process(all_data)
```

**Good** (memory efficient):
```python
async def fast_handler(task, agent):
    async for chunk in load_chunks():  # Stream data
        process(chunk)
```

### Pattern 4: Caching

**Bad** (repeated work):
```python
async def slow_handler(task, agent):
    config = await load_config()  # Loads every time
    use_config(config)
```

**Good** (cache once):
```python
# At module level
_config_cache = None

async def fast_handler(task, agent):
    global _config_cache
    if _config_cache is None:
        _config_cache = await load_config()
    use_config(_config_cache)
```

---

## 📊 Performance Metrics

### Measuring Performance

```python
import time
from datetime import datetime

async def main():
    start = time.time()
    
    await framework.run_all_parallel()
    
    duration = time.time() - start
    summary = framework.get_summary()
    
    print(f"Duration: {duration:.2f}s")
    print(f"Tasks: {summary['total_tasks']}")
    print(f"Tasks/second: {summary['total_tasks']/duration:.2f}")
```

### Task-Level Timing

```python
# Framework automatically tracks timing
framework.save_log('execution_log.json')

# View in log:
# {
#   "task": "Fetch data",
#   "duration": 1.23,
#   "started_at": "2026-02-04T20:00:00",
#   "completed_at": "2026-02-04T20:00:01.23"
# }
```

---

## 🎯 Real-World Benchmarks

### Web Scraping (100 URLs)

**Sequential**:
```python
await framework.run_all_sequential()
# Time: 200 seconds (2s per URL)
```

**Parallel**:
```python
await framework.run_all_parallel()
# Time: 10 seconds (10 concurrent)
# Speedup: 20x faster
```

### Data Pipeline (1000 records)

**No Batching**:
```python
for record in records:
    await save_to_db(record)
# Time: 100 seconds (0.1s per record)
```

**With Batching**:
```python
await save_batch_to_db(records, batch_size=100)
# Time: 10 seconds (10 batches)
# Speedup: 10x faster
```

### API Integration

**Sequential API Calls**:
```python
users = await fetch_users()      # 2s
posts = await fetch_posts()      # 2s
comments = await fetch_comments() # 2s
# Total: 6s
```

**Parallel API Calls**:
```python
users, posts, comments = await asyncio.gather(
    fetch_users(),
    fetch_posts(),
    fetch_comments()
)
# Total: 2s (3x faster)
```

---

## 🔧 Advanced Optimization

### Rate Limiting

```python
import asyncio
from asyncio import Semaphore

# Limit to 5 concurrent operations
semaphore = Semaphore(5)

async def rate_limited_handler(task, agent):
    async with semaphore:
        # Only 5 of these run at once
        result = await expensive_operation()
    return result
```

### Connection Pooling

```python
import aiohttp

# Reuse HTTP session
session = None

async def pooled_handler(task, agent):
    global session
    if session is None:
        session = aiohttp.ClientSession()
    
    async with session.get(url) as response:
        return await response.json()

# Cleanup
async def cleanup():
    if session:
        await session.close()
```

### Timeout Handling

```python
async def timeout_handler(task, agent):
    try:
        # Timeout after 5 seconds
        result = await asyncio.wait_for(
            slow_operation(),
            timeout=5.0
        )
        return result
    except asyncio.TimeoutError:
        return "Operation timed out"
```

### Retry Logic

```python
async def retry_handler(task, agent):
    max_retries = 3
    
    for attempt in range(max_retries):
        try:
            result = await unreliable_operation()
            return result
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            await asyncio.sleep(2 ** attempt)  # Exponential backoff
```

---

## 💾 Memory Optimization

### Streaming Large Files

**Bad** (loads entire file):
```python
async def memory_hog(task, agent):
    content = await read_entire_file('10GB.csv')
    process(content)
```

**Good** (streams):
```python
async def memory_efficient(task, agent):
    async with aiofiles.open('10GB.csv') as f:
        async for line in f:
            process(line)
```

### Generator Pattern

**Bad**:
```python
async def load_all(task, agent):
    return [await process(item) for item in huge_list]
```

**Good**:
```python
async def load_lazy(task, agent):
    for item in huge_list:
        yield await process(item)
```

---

## 📈 Scaling Strategies

### Horizontal Scaling

```python
# Split work across multiple framework instances
async def scale_out():
    # Instance 1: Process batch 1-1000
    framework1 = MultiAgentFramework()
    framework1.load_from_markdown('batch1.md')
    
    # Instance 2: Process batch 1001-2000
    framework2 = MultiAgentFramework()
    framework2.load_from_markdown('batch2.md')
    
    # Run in parallel
    await asyncio.gather(
        framework1.run_all_parallel(),
        framework2.run_all_parallel()
    )
```

### Work Queue Pattern

```python
import asyncio

queue = asyncio.Queue()

async def worker(worker_id):
    while True:
        task = await queue.get()
        if task is None:
            break
        await process_task(task)
        queue.task_done()

async def main():
    # Start workers
    workers = [asyncio.create_task(worker(i)) for i in range(10)]
    
    # Add tasks
    for task in tasks:
        await queue.put(task)
    
    # Wait for completion
    await queue.join()
    
    # Stop workers
    for _ in workers:
        await queue.put(None)
```

---

## 🎯 Performance Checklist

### Before Optimization
- [ ] Profile to find bottlenecks
- [ ] Measure current performance
- [ ] Identify I/O vs CPU-bound tasks

### During Optimization
- [ ] Use parallel for I/O-bound
- [ ] Batch database operations
- [ ] Add connection pooling
- [ ] Implement caching
- [ ] Add rate limiting if needed

### After Optimization
- [ ] Measure improvement
- [ ] Verify correctness
- [ ] Monitor memory usage
- [ ] Document changes

---

## 📊 Performance Comparison Table

| Optimization | Before | After | Speedup |
|--------------|--------|-------|---------|
| Parallel execution | 60s | 10s | 6x |
| Batch DB operations | 100s | 5s | 20x |
| Connection pooling | 30s | 15s | 2x |
| Caching | 45s | 5s | 9x |
| Concurrent requests | 120s | 20s | 6x |

---

## 🚀 Quick Wins

1. **Use parallel for I/O**: Instant 3-10x speedup
2. **Batch database ops**: 10-20x speedup
3. **Connection pooling**: 2-3x speedup
4. **Cache config/static data**: 5-10x speedup
5. **Concurrent API calls**: 5-10x speedup

---

## 💡 Remember

- **Async doesn't make CPU faster** - Only helps with I/O
- **Measure before optimizing** - Profile first
- **Parallel isn't always faster** - Dependencies matter
- **Memory vs Speed tradeoff** - Balance both
- **Diminishing returns** - 10 workers ≠ 10x faster

---

**Start with parallel execution for I/O tasks - it's the easiest 5-10x speedup!**
