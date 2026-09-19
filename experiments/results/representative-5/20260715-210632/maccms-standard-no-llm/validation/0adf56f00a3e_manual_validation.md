# Manual Validation Template

Finding: `0adf56f00a3e`
Location: `thinkphp/library/think/Hook.php:95`
Category: `Unsafe Evaluation`

Code context:

```text
92:         $results = [];
93: 
94:         foreach (static::get($tag) as $key => $name) {
95:             $results[$key] = self::exec($name, $tag, $params, $extra);
96: 
97:             // 如果返回 false，或者仅获取一个有效返回则中断行为执行
98:             if (false === $results[$key] || (!is_null($results[$key]) && $once)) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.