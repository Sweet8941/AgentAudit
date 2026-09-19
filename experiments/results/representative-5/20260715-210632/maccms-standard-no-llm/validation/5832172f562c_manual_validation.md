# Manual Validation Template

Finding: `5832172f562c`
Location: `thinkphp/library/think/Hook.php:115`
Category: `Unsafe Evaluation`

Code context:

```text
112:      * @param  mixed  $extra  额外参数
113:      * @return mixed
114:      */
115:     public static function exec($class, $tag = '', &$params = null, $extra = null)
116:     {
117:         App::$debug && Debug::remark('behavior_start', 'time');
118: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.