# Manual Validation Template

Finding: `cd99449310fb`
Location: `src/Illuminate/Bus/Queueable.php:193`
Category: `Insecure Deserialization`

Code context:

```text
190:     public function dispatchNextJobInChain()
191:     {
192:         if (! empty($this->chained)) {
193:             dispatch(tap(unserialize(array_shift($this->chained)), function ($next) {
194:                 $next->chained = $this->chained;
195: 
196:                 $next->onConnection($next->connection ?: $this->chainConnection);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.