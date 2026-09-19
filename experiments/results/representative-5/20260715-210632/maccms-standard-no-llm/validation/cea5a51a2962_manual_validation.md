# Manual Validation Template

Finding: `cea5a51a2962`
Location: `extend/upyun/src/Upyun/Uploader.php:23`
Category: `File Upload`

Code context:

```text
20:         $this->config = $config;
21:     }
22: 
23:     public function upload($path, $file, $params, $withAsyncProcess)
24:     {
25:         $stream = Psr7\stream_for($file);
26:         $size = $stream->getSize();
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.