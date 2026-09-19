# Manual Validation Template

Finding: `a54f154d39d2`
Location: `src/Illuminate/Bus/DatabaseBatchRepository.php:262`
Category: `Insecure Deserialization`

Code context:

```text
259:             (int) $batch->pending_jobs,
260:             (int) $batch->failed_jobs,
261:             json_decode($batch->failed_job_ids, true),
262:             unserialize($batch->options),
263:             CarbonImmutable::createFromTimestamp($batch->created_at),
264:             $batch->cancelled_at ? CarbonImmutable::createFromTimestamp($batch->cancelled_at) : $batch->cancelled_at,
265:             $batch->finished_at ? CarbonImmutable::createFromTimestamp($batch->finished_at) : $batch->finished_at
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.