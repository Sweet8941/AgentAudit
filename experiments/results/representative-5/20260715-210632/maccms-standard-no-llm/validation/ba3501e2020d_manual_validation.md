# Manual Validation Template

Finding: `ba3501e2020d`
Location: `application/admin/controller/Make.php:320`
Category: `Authentication Bypass`

Code context:

```text
317:         if ($num>=count($ids)){
318:             if(empty($this->_param['jump'])){
319:                 $this->echoLink(lang('admin/make/typepage_make_complete'));
320:                 if(ENTRANCE=='admin') {
321:                     mac_jump(url('make/opt'), 3);
322:                 }
323:                 exit;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.